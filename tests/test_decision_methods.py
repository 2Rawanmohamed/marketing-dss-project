"""اختبارات الأرقام: بنقارن نتايج الدوال بحسابات يدويّة واضحة."""

import unittest

import numpy as np

from decision_methods import best_indices, decision_analysis_results, decision_matrix_results
from scenario_data import (
    CRITERION_WEIGHTS_PERCENT,
    DECISION_SCORES,
    PAYOFFS_EGP_THOUSANDS,
    STATE_PROBABILITIES_PERCENT,
)


class DecisionMethodTests(unittest.TestCase):
    def test_decision_matrix_matches_hand_calculation(self):
        result = decision_matrix_results(DECISION_SCORES, CRITERION_WEIGHTS_PERCENT)

        # مثال أول: 3×35% + 4×25% + 4×25% + 3×15% = 3.50.
        np.testing.assert_allclose(result["scores"], [3.50, 3.20, 3.45], atol=1e-12)
        np.testing.assert_allclose(result["normalized_weights"].sum(), 1.0, atol=1e-12)
        np.testing.assert_array_equal(result["ranks"], [1, 3, 2])

    def test_decision_analysis_emv_matches_hand_calculation(self):
        probabilities = np.asarray(STATE_PROBABILITIES_PERCENT, dtype=float) / 100
        result = decision_analysis_results(PAYOFFS_EGP_THOUSANDS, probabilities)

        # EMV للحملة الأولى = (-8×.25) + (18×.50) + (44×.25) = 18 ألف جنيه.
        np.testing.assert_allclose(result["expected_values"], [18.00, 13.50, 22.25], atol=1e-12)
        np.testing.assert_array_equal(result["emv_ranks"], [2, 3, 1])

    def test_decision_rules_match_hand_calculation(self):
        probabilities = np.asarray(STATE_PROBABILITIES_PERCENT, dtype=float) / 100
        result = decision_analysis_results(PAYOFFS_EGP_THOUSANDS, probabilities)

        self.assertEqual(best_indices(result["worst_payoffs"]), [1])
        self.assertEqual(best_indices(result["best_payoffs"]), [2])
        self.assertEqual(best_indices(result["maximum_regrets"], higher_is_better=False), [2])
        np.testing.assert_allclose(result["maximum_regrets"], [16, 30, 11], atol=1e-12)
        np.testing.assert_allclose(result["regret"], [[4, 4, 16], [0, 8, 30], [11, 0, 0]], atol=1e-12)

    def test_probabilities_must_total_one(self):
        with self.assertRaisesRegex(ValueError, "100%"):
            decision_analysis_results(PAYOFFS_EGP_THOUSANDS, [0.25, 0.50, 0.20])

    def test_negative_probability_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            decision_analysis_results(PAYOFFS_EGP_THOUSANDS, [0.25, 0.80, -0.05])

    def test_zero_weights_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "positive weight"):
            decision_matrix_results(DECISION_SCORES, [0, 0, 0, 0])

    def test_scores_outside_scale_are_rejected(self):
        invalid_scores = [
            [6, 4, 4, 3],
            [4, 3, 3, 2],
            [2, 5, 3, 5],
        ]
        with self.assertRaisesRegex(ValueError, "between 1 and 5"):
            decision_matrix_results(invalid_scores, CRITERION_WEIGHTS_PERCENT)

    def test_tied_winners_are_preserved(self):
        self.assertEqual(best_indices([12.0, 12.0, 8.0]), [0, 1])


if __name__ == "__main__":
    unittest.main()
