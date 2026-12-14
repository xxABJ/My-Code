import unittest

from experiment_19_future_capacity import (
    SnapshotControl,
    _capacity,
    _local_pair,
)


class FutureCapacityTests(unittest.TestCase):
    def test_known_future_pair_counts_in_capacity(self):
        pd = [2, 3, 5, 7, 11, 13, 17, 19]
        self.assertGreater(_capacity(20, (3, 17), pd, 3), 0)

    def test_local_pair_preserves_sum(self):
        pd = [2, 3, 5]
        pair = _local_pair(12, (5, 7), pd, set(pd))
        self.assertTrue(pair is None or sum(pair) == 12)

    def test_snapshot_records_state_before_transition(self):
        selector = SnapshotControl(20)
        selector.run()
        self.assertEqual(selector.pd_before_ien[4], (2,))
        self.assertIn(4, selector.pd_before_ien)


if __name__ == "__main__":
    unittest.main()
