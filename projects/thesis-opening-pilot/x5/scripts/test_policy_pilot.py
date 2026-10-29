"""Deterministic checks for policy-evaluation failure modes, no external writes."""
import unittest

import numpy as np
import pandas as pd

from run_policy_pilot import (dr_score, estimate, feature_frame, holm,
                              policy_masks, select_top, tie_order)


class PolicyEvaluationTests(unittest.TestCase):
    def test_randomized_complete_potential_outcomes(self):
        # Every covariate stratum appears in both arms: exact finite-population truth.
        y0 = np.repeat([0., 0., 1., 1.], 2)
        y1 = np.repeat([1., 0., 1., 0.], 2)
        t = np.tile([0, 1], 4)
        y = np.where(t, y1, y0)
        # Arbitrary, deliberately wrong outcome regressions; known propensity suffices.
        # Binary fractions keep this algebraic oracle exact in IEEE floating point.
        m0 = np.repeat([.875, .5, .25, .75], 2)
        m1 = np.repeat([.25, .75, .125, .5], 2)
        score = dr_score(y, t, m0, m1)
        np.testing.assert_allclose(score.reshape(4, 2).mean(axis=1), (y1 - y0)[::2])
        d = np.repeat([1, 0, 1, 0], 2)
        self.assertAlmostEqual(np.mean(d * score), np.mean(d * (y1 - y0)))

    def test_paired_cancellation_and_scale(self):
        gamma = np.array([1., -2., .5, 0.])
        d1 = np.array([1, 1, 0, 0])
        d2 = np.array([0, 1, 1, 0])
        result = estimate((d1 - d2) * gamma)
        self.assertAlmostEqual(result['estimate'], (1 - .5) / 4)
        self.assertAlmostEqual(result['se'], np.std([1, 0, -.5, 0], ddof=1) / 2)
        self.assertEqual(estimate((d1 - d1) * gamma)['se'], 0)
        self.assertEqual(estimate((d1 - d1) * gamma)['pvalue'], 1)

    def test_exact_quota_ties_nesting_and_order_invariance(self):
        ids = [f'client{i}' for i in range(101)]
        tie = tie_order(ids, 71)
        score = np.ones(101)
        small = select_top(score, tie, .1)
        big = select_top(score, tie, .5)
        self.assertEqual(small.sum(), 10)
        self.assertEqual(big.sum(), 50)
        self.assertTrue((~small | big).all())
        perm = np.random.default_rng(9).permutation(101)
        reordered = select_top(score[perm], tie[perm], .1)
        np.testing.assert_array_equal(small[perm], reordered)

    def test_four_policy_rankings(self):
        mu0 = np.array([.9, .1, .6, .2])
        mu1 = np.array([.91, .8, .65, .3])
        history = np.array([100, 2, 700, 40])
        d = policy_masks(mu0, mu1, history, tie_order(['a', 'b', 'c', 'd'], 2), .25)
        self.assertEqual(np.flatnonzero(d['purchase_probability']).tolist(), [0])
        self.assertEqual(np.flatnonzero(d['history_spend']).tolist(), [2])
        self.assertEqual(np.flatnonzero(d['uplift']).tolist(), [1])
        self.assertTrue(all(mask.sum() == 1 for mask in d.values()))

    def test_outcome_and_dates_cannot_enter_features(self):
        d = pd.DataFrame({'n_transactions': [2, 5], 'history_spend_min': [100., 500.],
                          'recency_to_history_end_days': [1., 8.], 'age': [-100, 45],
                          'gender': ['U', 'F'], 'first_purchase': ['2019-01-01'] * 2,
                          'last_purchase': ['2019-03-01'] * 2, 'target': [0, 1],
                          'treatment_flg': [1, 0], 'first_redeem_date': ['2099-01-01'] * 2})
        expected = feature_frame(d)
        d[['target', 'treatment_flg']] = 111
        d['first_redeem_date'] = '1900-01-01'
        pd.testing.assert_frame_equal(expected, feature_frame(d), check_exact=True)
        self.assertTrue(np.isnan(expected.age.iloc[0]))
        self.assertEqual(expected.age_invalid.tolist(), [1, 0])

    def test_holm_family_known_values(self):
        np.testing.assert_allclose(holm([.04, .01, .03, .9]), [.09, .04, .09, .9])

    def test_invalid_rank_and_overlap_rejected(self):
        with self.assertRaises(ValueError):
            select_top([1., np.nan], [1, 2], .5)
        with self.assertRaises(ValueError):
            dr_score(np.ones(2), np.ones(2), np.zeros(2), np.ones(2), 1.)


if __name__ == '__main__':
    unittest.main(verbosity=2)
