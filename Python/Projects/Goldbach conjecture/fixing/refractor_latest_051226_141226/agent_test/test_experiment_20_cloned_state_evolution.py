import unittest

from experiment_20_cloned_state_evolution import _restore_selector
from experiment_20_cloned_state_evolution import SnapshotPredictionSelector


class ClonedStateTests(unittest.TestCase):
    def test_restore_preserves_snapshot_state(self):
        selector = SnapshotPredictionSelector(20, False)
        selector.run()
        state, _ = selector.events[4]
        clone = _restore_selector(selector, state, False)
        self.assertEqual(clone.ien, state["ien"])
        self.assertEqual(clone.pd, state["pd"])
        self.assertEqual(clone.pair, state["pair"])

    def test_horizon_clone_limit_is_not_outside_parent_limit(self):
        selector = SnapshotPredictionSelector(20, False)
        selector.run()
        state, _ = selector.events[4]
        clone = _restore_selector(selector, state, True)
        self.assertLessEqual(clone.limit, selector.limit)


if __name__ == "__main__":
    unittest.main()
