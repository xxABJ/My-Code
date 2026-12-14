import unittest

from experiment_05_state_differences import StateDifferenceRecord


class StateDifferenceTests(unittest.TestCase):
    def test_delta_fields_are_arithmetic_differences(self):
        record = StateDifferenceRecord(
            previous_ien=20,
            ien=22,
            delta_ien=2,
            previous_pair=3,
            pair=5,
            delta_pair=2,
            previous_odd_part=5,
            odd_part=11,
            delta_odd_part=6,
            previous_f=6,
            f=10,
            delta_f=4,
            previous_np1=1,
            np1=-1,
            delta_np1=-2,
            previous_np2=19,
            np2=23,
            delta_np2=4,
            previous_frontier=19,
            frontier=23,
            delta_frontier=4,
            np2_minus_frontier=0,
            source_branch="SMALLER_OR_EQUAL",
        )
        self.assertEqual(record.delta_ien, record.ien - record.previous_ien)
        self.assertEqual(record.delta_np2, record.np2 - record.previous_np2)
        self.assertEqual(
            record.np2_minus_frontier, record.np2 - record.frontier
        )


if __name__ == "__main__":
    unittest.main()
