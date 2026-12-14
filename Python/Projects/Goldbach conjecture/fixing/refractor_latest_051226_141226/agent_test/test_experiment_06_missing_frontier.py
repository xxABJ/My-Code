import unittest

from experiment_06_missing_frontier import (
    MissingFrontierExperiment,
    operation_candidates,
)


class MissingFrontierTests(unittest.TestCase):
    def test_ien_eight_is_captured(self):
        experiment = MissingFrontierExperiment(20)
        records = experiment.run()
        record = next(record for record in records if record.ien == 8)
        self.assertEqual(record.missing_value, 5)
        self.assertEqual(record.nearest_valid_pair, "(3, 5)")

    def test_candidate_operations_include_original_forms(self):
        values = operation_candidates(8, 3, 6, 2, 4, 4)
        self.assertEqual(values["np1"], 4)
        self.assertEqual(values["np2_minus_2"], 2)
        self.assertEqual(values["f_minus_odd"], 4)


if __name__ == "__main__":
    unittest.main()
