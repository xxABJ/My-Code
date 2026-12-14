import unittest

from experiment_17_million_scale import CHECKPOINTS, MillionScaleSelector


class MillionScaleTests(unittest.TestCase):
    def test_checkpoint_order(self):
        self.assertEqual(tuple(sorted(CHECKPOINTS)), CHECKPOINTS)
        self.assertEqual(CHECKPOINTS[-1], 1_000_000)

    def test_scaled_run_completes_small_limit(self):
        selector = MillionScaleSelector(200, True).run((100, 200))
        self.assertEqual(selector.blocked_ien, 0)
        self.assertEqual(selector.completed_pairs, 99)
        self.assertEqual(selector.checkpoints[-1].ien_limit, 200)


if __name__ == "__main__":
    unittest.main()
