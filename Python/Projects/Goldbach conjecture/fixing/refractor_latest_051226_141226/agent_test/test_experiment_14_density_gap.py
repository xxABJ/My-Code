import unittest

from experiment_14_density_gap import DensityGapSelector


class DensityGapTests(unittest.TestCase):
    def test_prediction_modes_complete_same_small_range(self):
        enabled = DensityGapSelector(200, True)
        disabled = DensityGapSelector(200, False)
        enabled.run()
        disabled.run()
        self.assertEqual(len(enabled.density_sequences), 99)
        self.assertEqual(len(disabled.density_sequences), 99)
        self.assertEqual(
            [record.pair_prime for record in enabled.density_sequences],
            [record.pair_prime for record in disabled.density_sequences],
        )

    def test_density_gap_is_peak_minus_dense_frontier(self):
        selector = DensityGapSelector(200, True)
        selector.run()
        for record in selector.density_sequences:
            self.assertEqual(
                record.density_gap_before,
                record.peak_before - record.dense_frontier_before,
            )

    def test_pair_prime_was_backfill_is_classified(self):
        selector = DensityGapSelector(100, True)
        selector.run()
        for record in selector.density_sequences:
            if record.pair_prime_was_backfill:
                self.assertGreater(
                    record.pair_prime, record.dense_frontier_before
                )
                self.assertLess(
                    record.pair_prime, record.peak_before
                )


if __name__ == "__main__":
    unittest.main()
