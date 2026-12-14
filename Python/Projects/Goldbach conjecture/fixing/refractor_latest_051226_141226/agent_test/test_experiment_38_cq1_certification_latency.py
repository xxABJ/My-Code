import unittest

from experiment_38_cq1_certification_latency import (
    _position_profile,
    _reach_step,
)


class Cq1CertificationLatencyTests(unittest.TestCase):
    def test_reach_step_for_scanned_and_below_values(self):
        self.assertEqual(_reach_step(101, 99), 0)
        self.assertEqual(_reach_step(101, 101), 1)
        self.assertEqual(_reach_step(101, 107), 4)

    def test_position_profile_classification(self):
        self.assertEqual(
            _position_profile(101, 97, 113), "one_below_one_scan"
        )
        self.assertEqual(
            _position_profile(101, 103, 113), "both_scan_interval"
        )
        self.assertEqual(
            _position_profile(101, 97, 99), "both_below_start"
        )


if __name__ == "__main__":
    unittest.main()
