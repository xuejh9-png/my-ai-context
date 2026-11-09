"""Held-out four-policy pilot under an explicitly assumed 50/50 assignment.

No customer-level data are written to the repository. See PILOT_PROTOCOL.md.
"""
import argparse
import hashlib
import itertools
import json
import platform
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import sklearn
from scipy.stats import norm
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.model_selection import train_test_split
from threadpoolctl import threadpool_limits

SEEDS = (20261029, 20261030, 20261031)
QUOTAS = (0.1, 0.2, 0.3, 0.5)
POLICIES = ("random", "purchase_probability", "history_spend", "uplift")
MODEL_PARAMS = dict(max_iter=150, learning_rate=0.05, max_leaf_nodes=7,
                    min_samples_leaf=200, l2_regularization=10,
                    early_stopping=False)
SOURCE_HASHES = {
    "uplift_train.csv.gz": "0a218e864a1ec1dfe26e980a082b81d5f46d199c4a6ae32abbaa95265af1c2c7",
    "clients.csv.gz": "bfca1719b862735ae9816ed9bbba6924931c6a4dff761c481efe9addff458429",
    "purchases.csv.gz": "3d57519fa92b553fd1e947c120add475cc42e0c64c323a52cef5aebe8645c8e2",
}


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        while block := f.read(1024 * 1024):
            h.update(block)
    return h.hexdigest()


def require(condition, name):
    if not condition:
        raise ValueError(name)


def tie_order(ids, seed):
    return np.array([int.from_bytes(hashlib.blake2b(
        f"{seed}:{client}".encode(), digest_size=8).digest(), "big")
        for client in ids], dtype=np.uint64)


def feature_frame(data):
    """Whitelist historical variables; target/treatment and archive dates ignored."""
    age = data.age.where(data.age.between(0, 100))
    return pd.DataFrame({
        "log_transactions": np.log1p(data.n_transactions),
        "log_history_spend": np.log1p(data.history_spend_min),
        "log_mean_ticket": np.log1p(data.history_spend_min / data.n_transactions),
        "recency_to_history_end_days": data.recency_to_history_end_days,
        "history_span_days": (pd.to_datetime(data.last_purchase) -
                              pd.to_datetime(data.first_purchase)).dt.total_seconds() / 86400,
        "age": age,
        "age_invalid": age.isna().astype(int),
        "gender_F": data.gender.eq("F").astype(int),
        "gender_M": data.gender.eq("M").astype(int),
        "gender_U": data.gender.eq("U").astype(int),
    }, index=data.index)


def select_top(score, tie, quota):
    score = np.asarray(score, dtype=float)
    require(len(score) == len(tie), "ranking_lengths")
    require(np.isfinite(score).all(), "finite_ranking_scores")
    require(0 <= quota <= 1, "quota_range")
    mask = np.zeros(len(score), dtype=bool)
    mask[np.lexsort((tie, -score))[:round(len(score) * quota)]] = True
    return mask


def policy_masks(mu0, mu1, history, tie, quota):
    # Hashes determine the random policy and break ties only, never fit a model.
    random_score = tie.astype(float) / np.iinfo(np.uint64).max
    return {
        "random": select_top(random_score, tie, quota),
        "purchase_probability": select_top(mu0, tie, quota),
        "history_spend": select_top(history, tie, quota),
        "uplift": select_top(np.asarray(mu1) - mu0, tie, quota),
    }


def dr_score(y, treatment, mu0, mu1, propensity=0.5):
    require(0 < propensity < 1, "propensity_overlap")
    return (mu1 - mu0 + treatment * (y - mu1) / propensity
            - (1 - treatment) * (y - mu0) / (1 - propensity))


def estimate(values):
    values = np.asarray(values, dtype=float)
    require(len(values) > 1 and np.isfinite(values).all(), "valid_evaluation_score")
    effect = float(values.mean())
    se = float(values.std(ddof=1) / np.sqrt(len(values)))
    return {"estimate": effect, "se": se, "ci_low": effect - 1.96 * se,
            "ci_high": effect + 1.96 * se,
            "pvalue": float(2 * norm.sf(abs(effect / se))) if se else (1. if effect == 0 else 0.)}


def holm(pvalues):
    pvalues = np.asarray(pvalues)
    order = np.argsort(pvalues)
    result = np.empty(len(pvalues))
    result[order] = np.minimum(1., np.maximum.accumulate(
        pvalues[order] * np.arange(len(pvalues), 0, -1)))
    return result


def read_data(raw, history):
    fingerprints = {}
    for name, expected in SOURCE_HASHES.items():
        path = raw / name
        actual = digest(path)
        require(actual == expected, f"source_sha256_{name}")
        fingerprints[name] = {"sha256": actual, "bytes": path.stat().st_size}
    fingerprints["history_profiles"] = {"sha256": digest(history),
                                         "bytes": history.stat().st_size}
    labels = pd.read_csv(raw / "uplift_train.csv.gz", dtype={"client_id": str})
    clients = pd.read_csv(raw / "clients.csv.gz", dtype={"client_id": str})
    profiles = pd.read_csv(history, dtype={"client_id": str})
    for name, table in [("labels", labels), ("clients", clients), ("history", profiles)]:
        require(table.client_id.notna().all() and table.client_id.is_unique, f"{name}_unique_id")
    require(len(labels) == 200039 and len(clients) == 400162 and len(profiles) == 400162,
            "complete_table_counts")
    require(profiles.n_product_rows.sum() == 45786568, "history_product_rows")
    require(profiles.n_transactions.sum() == 8045229, "history_transactions")
    require(profiles.amount_conflicts.eq(0).all(), "history_amount_conflicts")
    require(np.allclose(profiles.history_spend_min, profiles.history_spend_max, rtol=0, atol=1e-8),
            "transaction_spend_bounds")
    require(profiles.n_transactions.ge(1).all() and profiles.history_spend_min.ge(0).all(),
            "history_nonnegative_values")
    require(set(labels.treatment_flg.unique()) == {0, 1} and set(labels.target.unique()) == {0, 1},
            "binary_labels")
    data = labels.merge(clients, on="client_id", how="left", validate="one_to_one", indicator=True)
    require(data._merge.eq("both").all(), "clients_join_coverage")
    data = data.drop(columns="_merge").merge(profiles, on="client_id", how="left",
                                              validate="one_to_one", indicator=True)
    require(data._merge.eq("both").all(), "history_join_coverage")
    require(set(data.gender.unique()) <= {"F", "M", "U"}, "gender_categories")
    X = feature_frame(data)
    require(X.drop(columns="age").notna().all().all(), "complete_historical_features")
    require(np.isfinite(X.drop(columns="age").to_numpy()).all(), "finite_features")
    require(X.history_span_days.ge(0).all(), "nonnegative_history_span")
    return data.drop(columns="_merge"), X, fingerprints


def split_experiment(data, X, seed, cache):
    train_idx, test_idx = train_test_split(np.arange(len(data)), test_size=0.5,
                                         stratify=data.treatment_flg, random_state=seed)
    require(not np.intersect1d(train_idx, test_idx).size, "train_test_disjoint")
    require(len(train_idx) + len(test_idx) == len(data), "split_conservation")
    train, test = data.iloc[train_idx], data.iloc[test_idx]
    t = test.treatment_flg.to_numpy(int)
    y = test.target.to_numpy(float)
    mus = []
    for arm in (0, 1):
        arm_idx = train_idx[data.iloc[train_idx].treatment_flg.to_numpy() == arm]
        model = HistGradientBoostingClassifier(**MODEL_PARAMS, random_state=seed)
        model.fit(X.iloc[arm_idx], data.iloc[arm_idx].target)
        mus.append(model.predict_proba(X.iloc[test_idx])[:, 1])
    mu0, mu1 = mus
    score = dr_score(y, t, mu0, mu1)
    ipw = 2 * t * y - 2 * (1 - t) * y
    empirical_e = float(train.treatment_flg.mean())
    empirical = dr_score(y, t, mu0, mu1, empirical_e)
    tie = tie_order(test.client_id, seed)
    history = test.history_spend_min.to_numpy()
    rows, contrasts, overlaps, diagnostics = [], [], [], []
    for q in QUOTAS:
        masks = policy_masks(mu0, mu1, history, tie, q)
        for name, d in masks.items():
            require(d.sum() == round(len(test) * q), "exact_policy_quota")
            result = estimate(d * score)
            row = {"seed": seed, "quota": q, "policy": name, "n_test": len(test),
                   "n_selected": int(d.sum()), "selected_treated": int((d & (t == 1)).sum()),
                   "selected_control": int((d & (t == 0)).sum()), **result,
                   "additional_buyers_per_10000_eligible": 10000 * result["estimate"],
                   "increment_per_contacted": result["estimate"] / d.mean()}
            rows.append(row)
            for method, alt in [("IPW", ipw), ("AIPW_empirical_train_propensity", empirical)]:
                diagnostics.append({"seed": seed, "quota": q, "policy": name,
                                    "method": method, **estimate(d * alt)})
        diagnostics.append({"seed": seed, "quota": q, "policy": "random_expected",
                            "method": "AIPW", **estimate(q * score)})
        for left, right in itertools.combinations(POLICIES, 2):
            # Orient uplift contrasts as uplift minus the benchmark for readability.
            if right == "uplift":
                left, right = right, left
            difference = masks[left].astype(int) - masks[right].astype(int)
            contrasts.append({"seed": seed, "quota": q, "left": left, "right": right,
                              **estimate(difference * score),
                              "share_different": float(np.mean(difference != 0))})
            overlaps.append({"seed": seed, "quota": q, "left": left, "right": right,
                             "overlap_count": int((masks[left] & masks[right]).sum()),
                             "overlap_fraction_of_selected": float((masks[left] & masks[right]).sum()
                                                                          / masks[left].sum())})
    # These files contain individual records and must remain outside Git.
    cache.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(cache / f"scores_{seed}.npz", client_id=test.client_id.to_numpy(dtype=str),
                        y=y, treatment=t, mu0=mu0, mu1=mu1, history=history, tie=tie,
                        train_idx=train_idx, test_idx=test_idx)
    metrics = {"seed": seed, "n_train": len(train), "n_test": len(test),
               "train_treated": int(train.treatment_flg.sum()), "test_treated": int(t.sum()),
               "train_purchase_events": int(train.target.sum()), "test_purchase_events": int(y.sum()),
               "train_propensity": empirical_e, "holdout_all_treated_increment": estimate(score),
               "uplift_score_quantiles": {str(q): float(np.quantile(mu1 - mu0, q))
                                           for q in (0, .1, .5, .9, 1)},
               "arm_prediction_metrics": {
                   str(arm): {"auc": float(roc_auc_score(y[t == arm], mus[arm][t == arm])),
                              "brier": float(brier_score_loss(y[t == arm], mus[arm][t == arm]))}
                   for arm in (0, 1)}}
    return rows, contrasts, overlaps, diagnostics, metrics


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", type=Path, required=True)
    parser.add_argument("--history", type=Path, required=True)
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    project = Path(__file__).resolve().parents[1]
    repo = project.parents[2]
    require(not args.cache_dir.resolve().is_relative_to(repo), "customer_cache_must_be_outside_git")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    data, X, fingerprints = read_data(args.raw_dir, args.history)
    groups = data.groupby("treatment_flg").target.agg(["size", "sum", "mean"])
    groups.to_csv(args.out_dir / "group_rates.csv")
    balance = []
    for col in X:
        for kind, values in [("value", X[col]), ("missing", X[col].isna().astype(int))]:
            a, b = [values.loc[data.treatment_flg.eq(t)].dropna() for t in (0, 1)]
            sd = np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
            balance.append({"feature": col, "kind": kind, "control_mean": float(a.mean()),
                            "treated_mean": float(b.mean()),
                            "smd": float((b.mean() - a.mean()) / sd) if sd > 0 else 0.})
    pd.DataFrame(balance).to_csv(args.out_dir / "feature_balance.csv", index=False)
    all_rows, all_contrasts, all_overlap, all_diagnostics, metrics = [], [], [], [], []
    with threadpool_limits(limits=2):
        for seed in SEEDS:
            print(f"fitting/evaluating seed={seed}", flush=True)
            rows, contrasts, overlap, diagnostics, metric = split_experiment(data, X, seed, args.cache_dir)
            all_rows.extend(rows); all_contrasts.extend(contrasts); all_overlap.extend(overlap)
            all_diagnostics.extend(diagnostics); metrics.append(metric)
    values = pd.DataFrame(all_rows)
    contrasts = pd.DataFrame(all_contrasts)
    # One family per exploratory split; main split has exactly 6*4=24 contrasts.
    contrasts["pvalue_holm_24"] = contrasts.groupby("seed").pvalue.transform(lambda s: holm(s.to_numpy()))
    values.to_csv(args.out_dir / "policy_values.csv", index=False)
    contrasts.to_csv(args.out_dir / "paired_contrasts.csv", index=False)
    pd.DataFrame(all_overlap).to_csv(args.out_dir / "policy_overlap.csv", index=False)
    pd.DataFrame(all_diagnostics).to_csv(args.out_dir / "estimator_sensitivity.csv", index=False)
    primary = contrasts.loc[(contrasts.seed == SEEDS[0]) & (contrasts.quota == .2)
                            & (contrasts.left == "uplift") & (contrasts.right == "history_spend")]
    require(len(primary) == 1, "unique_primary_contrast")
    summary = {"status": "VERIFIED_COMPUTATION_CONDITIONAL_IDENTIFICATION",
               "source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip(),
               "script_sha256": digest(__file__), "protocol_sha256": digest(project / "PILOT_PROTOCOL.md"),
               "environment": {"python": platform.python_version(), "numpy": np.__version__,
                               "pandas": pd.__version__, "scipy": scipy.__version__, "sklearn": sklearn.__version__},
               "fingerprints": fingerprints, "feature_names": list(X), "rows": len(data),
               "seeds": list(SEEDS), "quotas": list(QUOTAS), "model_parameters": MODEL_PARAMS,
               "propensity_assumed": .5, "max_abs_feature_smd": max(abs(r["smd"]) for r in balance),
               "primary_contrast": primary.iloc[0].to_dict(), "split_diagnostics": metrics,
               "interval_scope": "Conditional on trained models and sample quota cutoffs; no retraining or population cutoff uncertainty.",
               "identification": "Near-random assignment and official pre-SMS history are working assumptions, not newly verified facts.",
               "checks_passed": ["source_checksums", "full_counts", "history_count_conservation",
                                 "unique_keys", "one_to_one_full_joins", "valid_features",
                                 "train_test_disjoint", "exact_quotas", "finite_estimates"]}
    (args.out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print("PRIMARY", json.dumps(summary["primary_contrast"]), flush=True)
    print("PASS full X5 pilot: 200039 clients, three fixed splits, 4 policies x 4 quotas per split", flush=True)


if __name__ == "__main__":
    main()
