import unittest

from experiment_16_prediction_counterfactual import _classify


class PredictionCounterfactualTests(unittest.TestCase):
    def test_backfill_classification(self):
        self.assertEqual(
            _classify(["FRONTIER_ADVANCE", "CURRENT_PAIR"], 2),
            "PREVENTED_BACKFILL",
        )

    def test_current_pair_classification(self):
        self.assertEqual(
            _classify(["CURRENT_PAIR"], 0),
            "REPLACED_CURRENT_PAIR",
        )

    def test_local_repair_classification(self):
        self.assertEqual(
            _classify(["LOCAL_REPAIR"], 0),
            "REPLACED_LOCAL_REPAIR",
        )


if __name__ == "__main__":
    unittest.main()
