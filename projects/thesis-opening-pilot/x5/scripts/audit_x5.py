"""Audit full X5 labels/clients; no policy or outcome model is fitted.
Raw files remain outside Git. Dates are candidate covariates, NOT verified baseline.
"""
import argparse
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
from scipy.stats import binomtest, chi2_contingency, norm, ks_2samp
import sklearn
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

EXPECTED = {'uplift_train.csv.gz': '2720bbb659daa9e0989b2777b6a42d19',
            'clients.csv.gz': 'b9cdeb2806b732771de03e819b3354c5'}


def run(raw, out):
    out.mkdir(parents=True, exist_ok=True)
    checks = []
    def check(name, condition):
        checks.append({'id': name, 'pass': bool(condition)})
        if not condition:
            raise AssertionError(name)
    provenance = []
    frames = {}
    for name, md5 in EXPECTED.items():
        data = (raw / name).read_bytes()
        check('md5_' + name, hashlib.md5(data).hexdigest() == md5)
        df = pd.read_csv(raw / name, dtype={'client_id': 'str'})
        frames[name] = df
        mirror = raw / ('hf_' + name)
        # gzip headers may differ: compare ALL parsed cells, preserving row order.
        matched = None
        if mirror.exists():
            matched = df.equals(pd.read_csv(mirror, dtype={'client_id': 'str'}))
            check('full_parsed_mirror_' + name, matched)
        provenance.append({'file': name, 'source': 'https://sklift.s3.eu-west-2.amazonaws.com/' + name,
                           'bytes': len(data), 'md5': hashlib.md5(data).hexdigest(),
                           'sha256': hashlib.sha256(data).hexdigest(), 'shape': list(df.shape),
                           'columns': list(df.columns), 'dtypes': {c: str(t) for c,t in df.dtypes.items()},
                           'nulls': df.isna().sum().to_dict(),
                           'duplicate_ids': int(df.client_id.duplicated().sum()),
                           'mirror': None if not mirror.exists() else {
                               'source': 'https://huggingface.co/datasets/pytorch-lifestream/retailhero-uplift/resolve/main/data/' + name,
                               'sha256': hashlib.sha256(mirror.read_bytes()).hexdigest(),
                               'all_parsed_cells_equal': matched}})
        check('unique_nonnull_id_' + name, df.client_id.notna().all() and df.client_id.is_unique)
    train, clients = frames.values()
    check('label_schema', list(train) == ['client_id','treatment_flg','target'])
    check('labels_valid', train[['treatment_flg','target']].notna().all().all() and
          set(train.treatment_flg) == {0,1} and set(train.target) == {0,1})
    check('train_count', len(train) == 200039)
    check('client_count', len(clients) == 400162)
    df = train.merge(clients, on='client_id', how='left', validate='one_to_one', indicator=True)
    check('complete_join', df._merge.eq('both').all() and len(df) == len(train))
    t = df.treatment_flg
    groups = df.groupby('treatment_flg').target.agg(n='size', purchases='sum', rate='mean')
    groups.to_csv(out/'groups.csv')
    p0, p1 = groups.loc[0,'rate'], groups.loc[1,'rate']
    se = float(np.sqrt(p0*(1-p0)/groups.loc[0,'n'] + p1*(1-p1)/groups.loc[1,'n']))
    diff = float(p1-p0)
    # Invalid ages are flagged, never silently clipped to plausible values.
    def quality(d):
        invalid = ~d.age.between(0,100)
        q = {'n': len(d), 'age_min': int(d.age.min()), 'age_max': int(d.age.max()),
             'age_outside_0_100': int(invalid.sum()), 'age_outside_0_100_rate': float(invalid.mean()),
             'gender_counts': d.gender.value_counts().to_dict(),
             'gender_U_rate': float(d.gender.eq('U').mean()), 'dates': {}}
        dates = {}
        for c in ['first_issue_date','first_redeem_date']:
            dates[c] = pd.to_datetime(d[c], errors='coerce')
            q['dates'][c] = {'missing': int(d[c].isna().sum()),
                            'parse_fail_nonnull': int((d[c].notna() & dates[c].isna()).sum()),
                            'min': str(dates[c].min()), 'max': str(dates[c].max())}
        q['redeem_before_issue'] = int((dates['first_redeem_date'] < dates['first_issue_date']).sum())
        return q
    x = pd.DataFrame(index=df.index)
    x['age_valid'] = df.age.where(df.age.between(0,100)).astype(float)
    x['age_invalid'] = (~df.age.between(0,100)).astype(float)
    for g in sorted(df.gender.unique()):
        x['gender_'+g] = df.gender.eq(g).astype(float)
    epoch = pd.Timestamp('2017-01-01')
    for c in ['first_issue_date', 'first_redeem_date']:
        dt = pd.to_datetime(df[c], errors='coerce')
        x[c+'_days'] = (dt-epoch).dt.total_seconds()/86400
        x[c+'_missing'] = dt.isna().astype(float)
    balance = []
    for c in x:
        a,b = x.loc[t.eq(0),c].dropna(), x.loc[t.eq(1),c].dropna()
        scale = np.sqrt((a.var(ddof=1)+b.var(ddof=1))/2)
        smd = float((b.mean()-a.mean())/scale) if scale else 0.
        balance.append({'feature': c,'mean_control': a.mean(),'mean_treated': b.mean(),
                        'smd': smd,'missing_control': float(x.loc[t.eq(0),c].isna().mean()),
                        'missing_treated': float(x.loc[t.eq(1),c].isna().mean()),
                        'ks_statistic': float(ks_2samp(a,b).statistic),
                        'baseline_status': 'UNVERIFIED_TIMING' if c.startswith('first_') else 'SNAPSHOT_NOT_VERIFIED_BASELINE'})
    pd.DataFrame(balance).to_csv(out/'candidate_balance.csv',index=False)
    # Fixed single holdout, simple assignment diagnostic; NOT an uplift model.
    a,b = train_test_split(np.arange(len(df)), test_size=.3, random_state=20261029, stratify=t)
    assignment = {}
    for label, cols in [('demographics', [c for c in x if not c.startswith('first_')]),
                        ('with_unverified_dates',list(x))]:
        model = make_pipeline(SimpleImputer(strategy='median',add_indicator=True),
                              StandardScaler(),LogisticRegression(max_iter=1000,random_state=20261029))
        model.fit(x.iloc[a][cols], t.iloc[a])
        scores = model.predict_proba(x.iloc[b][cols])[:,1]
        auc = float(roc_auc_score(t.iloc[b],scores))
        rng = np.random.default_rng(20261029)
        yt = t.iloc[b].to_numpy()
        samples = [roc_auc_score(yt[idx],scores[idx]) for idx in
                   (rng.integers(0,len(b),len(b)) for _ in range(200))]
        assignment[label] = {'auc': auc, 'bootstrap_95_ci': np.quantile(samples,[.025,.975]).tolist(),
                             'n_train':len(a),'n_test':len(b), 'iterations': model[-1].n_iter_.tolist(),
                             'note':'Weak predictive performance does not prove randomization or exclude unmeasured confounding.'}
    # Planning precision only: not post-hoc power, not an actual strategy experiment.
    power = []
    for retained in [1., .5, .5*.2]:
        approx_se = se/np.sqrt(retained)
        power.append({'fraction_of_full_labeled_sample': retained,
                      'approx_n': round(len(df)*retained), 'ci_halfwidth_pp': 100*norm.ppf(.975)*approx_se,
                      'mde_80pct_two_sided_alpha_05_pp':100*(norm.ppf(.975)+norm.ppf(.8))*approx_se,
                      'assumptions':'Independent balanced binary outcomes at observed rates; random subset; not paired policy-difference power.'})
    result = {'status':'CONDITIONAL; causal identification BLOCKED',
              'generated_utc':datetime.now(timezone.utc).isoformat(),
              'environment': {'python':sys.version,'platform':platform.platform(),'pandas':pd.__version__,
                              'numpy':np.__version__,'scipy':scipy.__version__,'sklearn':sklearn.__version__},
              'seed':20261029,'provenance':provenance,'join_rate':float(df._merge.eq('both').mean()),
              'quality_all_clients':quality(clients),'quality_labeled':quality(df),
              'srm_hypothetical_50_50_p':float(binomtest(int(t.sum()),len(t),.5).pvalue),
              'descriptive_purchase_difference': {'difference':diff,'se':se,
                  'ci95':[diff-norm.ppf(.975)*se,diff+norm.ppf(.975)*se],
                  'interpretation':'DESCRIPTIVE ONLY; independent-user normal approximation; random assignment not verified'},
              'gender_balance_chi2_p':float(chi2_contingency(pd.crosstab(t,df.gender)).pvalue),
              'max_abs_candidate_smd':max(abs(r['smd']) for r in balance),
              'assignment_logistic':assignment,'precision_planning':power,
              'not_audited':['purchases.csv full transactions','official randomization protocol',
                             'SMS date and outcome window','delivery/noncompliance','license grant'],
              'checks':checks}
    (out/'audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    print(f'PASS {len(checks)} deterministic checks; labeled={len(df)}, clients={len(clients)}, join=100%')
    print(groups.to_string())
    print(f'DESCRIPTIVE difference={100*diff:.6f} pp; SE={100*se:.6f} pp; CI=[{100*(diff-1.95996398454*se):.6f},{100*(diff+1.95996398454*se):.6f}] pp')
    print('quality_labeled:',json.dumps(result['quality_labeled'],ensure_ascii=False))
    print('assignment:',json.dumps(assignment))
    print('max_abs_candidate_smd:',result['max_abs_candidate_smd'])
    print('STATUS: CONDITIONAL; causal identification BLOCKED')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--raw-dir', type=Path, required=True)
    parser.add_argument('--out-dir', type=Path, required=True)
    args = parser.parse_args()
    run(args.raw_dir,args.out_dir)
