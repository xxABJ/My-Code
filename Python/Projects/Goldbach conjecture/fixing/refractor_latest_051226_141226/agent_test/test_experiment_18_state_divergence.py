import unittest

from experiment_18_state_divergence import _classify


class StateDivergenceTests(unittest.TestCase):
    def test_consistent_benefit(self):
        self.assertEqual(
            _classify(1, 2, 3), "CONSISTENTLY_BENEFICIAL"
        )

    def test_consistent_harm(self):
        self.assertEqual(
            _classify(-1, -2, -3), "CONSISTENTLY_HARMFUL"
        )

    def test_late_benefit(self):
        self.assertEqual(_classify(0, 1, 2), "LATE_BENEFIT")


if __name__ == "__main__":
    unittest.main()
