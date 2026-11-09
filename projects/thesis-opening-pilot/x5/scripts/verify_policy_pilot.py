"""Recompute held-out results via separate potential-outcome contributions.

Does not import the implementation being checked or fit another model. Individual
records stay in external cache; output contains aggregate checks and diagnostics.
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm


def require(value, name):
    if not value:
        raise AssertionError(name)


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        while block := f.read(1024 * 1024):
            h.update(block)
    return h.hexdigest()


def verify(raw, cache, out):
    s = json.loads((out / 'summary.json').read_text())
    labels = pd.read_csv(raw / 'uplift_train.csv.gz', dtype={'client_id': str})
    values = pd.read_csv(out / 'policy_values.csv')
    contrasts = pd.read_csv(out / 'paired_contrasts.csv')
    require(len(values) == 48 and len(contrasts) == 72, 'complete_result_grid')
    for name in ['uplift_train.csv.gz', 'clients.csv.gz', 'purchases.csv.gz']:
        require(sha(raw / name) == s['fingerprints'][name]['sha256'], 'fingerprint_' + name)
    checks = ['complete_result_grid', 'raw_source_fingerprints']
    primary_ipw = None
    selected_diagnostics = []
    for seed in s['seeds']:
        z = np.load(cache / f'scores_{seed}.npz', allow_pickle=False)
        tr, te = z['train_idx'], z['test_idx']
        require(len(set(tr) & set(te)) == 0, f'disjoint_{seed}')
        require(sorted(np.concatenate([tr, te]).tolist()) == list(range(len(labels))), f'partition_{seed}')
        require(np.array_equal(z['client_id'], labels.iloc[te].client_id), f'client_alignment_{seed}')
        require(np.array_equal(z['y'], labels.iloc[te].target), f'outcome_alignment_{seed}')
        require(np.array_equal(z['treatment'], labels.iloc[te].treatment_flg), f'arm_alignment_{seed}')
        for arm in (0, 1):
            require(((z[f'mu{arm}'] >= 0) & (z[f'mu{arm}'] <= 1)).all(), f'prediction_bounds_{seed}_{arm}')
        # AIPW potential-outcome values, algebraically independent of dr_score.
        phi1 = np.where(z['treatment'] == 1, 2 * z['y'] - z['mu1'], z['mu1'])
        phi0 = np.where(z['treatment'] == 0, 2 * z['y'] - z['mu0'], z['mu0'])
        gamma = phi1 - phi0
        n = len(te)
        for quota in s['quotas']:
            ranks = {'random': z['tie'].astype(float) / np.iinfo(np.uint64).max,
                     'purchase_probability': z['mu0'], 'history_spend': z['history'],
                     'uplift': z['mu1'] - z['mu0']}
            masks = {}
            for name, score in ranks.items():
                table = pd.DataFrame({'score': score, 'tie': z['tie']})
                chosen = table.sort_values(['score', 'tie'], ascending=[False, True]).index[:round(n * quota)]
                d = np.zeros(n, dtype=int); d[chosen] = 1
                masks[name] = d
                v = values.loc[(values.seed == seed) & (values.quota == quota) & (values.policy == name)]
                require(len(v) == 1, 'unique_policy_row')
                row = v.iloc[0]
                require(int(row.n_selected) == d.sum(), 'exact_quota_' + name)
                require(int(row.selected_treated) == np.dot(d, z['treatment']), 'selected_arm_counts_' + name)
                contribution = d * gamma
                effect = float(np.sum(contribution) / n)
                se = float(np.sqrt(np.sum((contribution - effect) ** 2) / (n * (n - 1))))
                for field, expected in [('estimate', effect), ('se', se),
                                        ('ci_low', effect - 1.96 * se), ('ci_high', effect + 1.96 * se)]:
                    require(abs(row[field] - expected) < 1e-12, f'recomputed_{field}_{seed}_{quota}_{name}')
                if seed == s['seeds'][0] and quota == .2:
                    selected_diagnostics.append({'policy': name, 'mean_mu0_selected': float(z['mu0'][d == 1].mean()),
                                                 'selected_purchase_control': float(z['y'][(d == 1) & (z['treatment'] == 0)].mean()),
                                                 'selected_purchase_treated': float(z['y'][(d == 1) & (z['treatment'] == 1)].mean())})
            pairs = contrasts.loc[(contrasts.seed == seed) & (contrasts.quota == quota)]
            require(len(pairs) == 6, 'all_policy_pairs')
            for row in pairs.itertuples():
                delta = (masks[row.left] - masks[row.right]) * gamma
                mean = delta.sum() / n
                se = np.sqrt(np.sum((delta - mean) ** 2) / (n * (n - 1)))
                p = 2 * norm.sf(abs(mean / se))
                require(abs(row.estimate - mean) < 1e-12, 'paired_mean')
                require(abs(row.se - se) < 1e-12, 'paired_standard_error')
                require(abs(row.pvalue - p) < 1e-12, 'paired_pvalue')
            if seed == s['seeds'][0] and quota == .2:
                ipw = np.where(z['treatment'] == 1, 2 * z['y'], -2 * z['y'])
                delta = (masks['uplift'] - masks['history_spend']) * ipw
                mean = float(delta.mean()); se = float(delta.std(ddof=1) / np.sqrt(n))
                primary_ipw = {'estimate': mean, 'se': se, 'ci_low': mean - 1.96 * se,
                               'ci_high': mean + 1.96 * se, 'pvalue': float(2 * norm.sf(abs(mean / se)))}
        family = contrasts.loc[contrasts.seed == seed].sort_values('pvalue')
        previous = 0.
        for rank, row in enumerate(family.itertuples()):
            expected = min(1., max(previous, (24 - rank) * row.pvalue))
            require(abs(row.pvalue_holm_24 - expected) < 1e-12, 'holm_24_family')
            previous = expected
        checks += [f'partition_and_alignment_{seed}', f'all_quotas_values_and_paired_variances_{seed}', f'holm_family_{seed}']
    result = {'status': 'PASS', 'evaluated_source_commit': s['source_commit'],
              'verification_source_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
              'verification_script_sha256': sha(Path(__file__)), 'checks_passed': checks,
              'primary_ipw_contrast': primary_ipw, 'selected_group_diagnostics_primary_q20': selected_diagnostics,
              'limitation': 'Independent numerical implementation, not independent data collection or causal-identification proof.'}
    (out / 'verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    print('PASS independent potential-outcome recomputation: 48 policy rows, 72 paired contrasts, all quotas and Holm corrections')
    print('PRIMARY_IPW', json.dumps(primary_ipw))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--raw-dir', type=Path, required=True)
    p.add_argument('--cache-dir', type=Path, required=True)
    p.add_argument('--out-dir', type=Path, required=True)
    a = p.parse_args()
    verify(a.raw_dir, a.cache_dir, a.out_dir)
