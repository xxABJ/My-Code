import unittest

from experiment_22_relational_selector import _evaluate_rules


class RelationalSelectorTests(unittest.TestCase):
    def test_rule_evaluation_requires_dominant_targets(self):
        rows = [
            {
                "source": "np1",
                "dominant_class": "CAUSAL_DOMINANT",
                "density_gap": 0,
                "prediction_hole_index": 0,
                "prediction_below_peak": False,
                "prediction": 7,
                "dense_frontier": 5,
                "partner": 5,
                "active_pair": 5,
                "f": 10,
                "source_ien": 12,
                "np1": 7,
                "np2": 5,
                "prediction_mod_6": 1,
                "partner_mod_6": 5,
            },
            {
                "source": "np2",
                "dominant_class": "EQUIVALENT",
                "density_gap": 1,
                "prediction_hole_index": 1,
                "prediction_below_peak": True,
                "prediction": 11,
                "dense_frontier": 12,
                "partner": 3,
                "active_pair": 3,
                "f": 6,
                "source_ien": 14,
                "np1": 3,
                "np2": 11,
                "prediction_mod_6": 5,
                "partner_mod_6": 3,
            },
        ]
        rules = _evaluate_rules(rows)
        self.assertGreater(len(rules), 0)
        self.assertTrue(any(rule.true_positives > 0 for rule in rules))


if __name__ == "__main__":
    unittest.main()
