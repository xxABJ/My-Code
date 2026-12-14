import unittest

from experiment_13_frontier_bound import FrontierBoundSelector


class FrontierBoundTests(unittest.TestCase):
    def test_records_every_completed_ien(self):
        selector = FrontierBoundSelector(200)
        selector.run()
        self.assertEqual(len(selector.frontier_sequences), 99)
        self.assertIsNone(selector.blocked_ien)

    def test_sequence_pair_sums_to_ien(self):
        selector = FrontierBoundSelector(200)
        selector.run()
        for sequence in selector.frontier_sequences:
            self.assertEqual(
                sequence.resulting_pair_left
                + sequence.resulting_pair_right,
                sequence.ien,
            )

    def test_frontier_distances_are_nonnegative(self):
        selector = FrontierBoundSelector(200)
        selector.run()
        self.assertTrue(
            all(
                sequence.frontier_distance >= 0
                for sequence in selector.frontier_sequences
            )
        )


if __name__ == "__main__":
    unittest.main()
