import unittest

from experiment_03_expression_prediction import ExpressionPredictionExperiment


class ExpressionPredictionExperimentTests(unittest.TestCase):
    def test_prediction_records_are_nonempty(self):
        experiment = ExpressionPredictionExperiment(200)
        records = experiment.run()
        self.assertGreater(len(records), 0)

    def test_predictions_preserve_requested_range(self):
        experiment = ExpressionPredictionExperiment(100)
        experiment.run()
        self.assertTrue(all(record.ien <= 100 for record in experiment.predictions))

    def test_distance_ahead_matches_frontier(self):
        experiment = ExpressionPredictionExperiment(200)
        records = experiment.run()
        for record in records:
            self.assertEqual(
                record.distance_ahead,
                record.predicted_value - record.frontier_before_prediction,
            )


if __name__ == "__main__":
    unittest.main()
