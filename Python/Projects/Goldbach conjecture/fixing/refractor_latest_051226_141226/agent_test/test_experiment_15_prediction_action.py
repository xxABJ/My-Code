import unittest

from experiment_15_prediction_action import CausalPredictionSelector


class PredictionActionTests(unittest.TestCase):
    def test_control_and_action_complete_small_range(self):
        causal = CausalPredictionSelector(200, True)
        control = CausalPredictionSelector(200, False)
        causal.run()
        control.run()
        self.assertEqual(len(causal.completed_pairs), 99)
        self.assertEqual(len(control.completed_pairs), 99)

    def test_action_never_uses_without_partner(self):
        selector = CausalPredictionSelector(200, True)
        selector.run()
        used = [
            record
            for record in selector.prediction_action_records
            if record.prediction_used
        ]
        self.assertTrue(
            all(
                record.candidate_survives_pd
                and record.partner_in_pd
                and record.completes_pair
                for record in used
            )
        )


if __name__ == "__main__":
    unittest.main()
