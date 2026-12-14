import unittest

from experiment_12_block_selector import BlockSelector


class BlockSelectorTests(unittest.TestCase):
    def test_completes_small_range_without_blocking(self):
        selector = BlockSelector(100)
        selector.run()
        self.assertIsNone(selector.blocked_ien)
        self.assertEqual(len(selector.completed_pairs), 49)

    def test_actions_advance_measurably(self):
        selector = BlockSelector(50)
        actions = selector.run()
        self.assertTrue(all(action.progress for action in actions))
        self.assertTrue(
            all(action.pair_completed or action.frontier_after > action.frontier_before
                or action.selected_block == "FUTURE_PREDICTION"
                for action in actions)
        )

    def test_each_completed_pair_sums_to_ien(self):
        selector = BlockSelector(200)
        selector.run()
        for even, pair in selector.completed_pairs.items():
            self.assertEqual(sum(pair), even)


if __name__ == "__main__":
    unittest.main()
