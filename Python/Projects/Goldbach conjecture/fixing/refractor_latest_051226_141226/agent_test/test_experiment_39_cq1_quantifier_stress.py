import unittest

from experiment_39_cq1_quantifier_stress import (
    _action_class,
    _gap_class,
    _half_gap_class,
)


class Cq1QuantifierStressTests(unittest.TestCase):
    def test_gap_class_boundaries(self):
        self.assertEqual(_gap_class(0), "gap_0")
        self.assertEqual(_gap_class(1), "gap_1_99")
        self.assertEqual(_gap_class(99), "gap_1_99")
        self.assertEqual(_gap_class(100), "gap_100_999")
        self.assertEqual(_gap_class(999), "gap_100_999")
        self.assertEqual(_gap_class(1000), "gap_1000_plus")

    def test_action_class_boundaries(self):
        self.assertEqual(_action_class(1), "actions_1_24")
        self.assertEqual(_action_class(24), "actions_1_24")
        self.assertEqual(_action_class(25), "actions_25_99")
        self.assertEqual(_action_class(99), "actions_25_99")
        self.assertEqual(_action_class(100), "actions_100_199")
        self.assertEqual(_action_class(199), "actions_100_199")
        self.assertEqual(_action_class(200), "actions_200_plus")

    def test_half_gap_class_boundaries(self):
        self.assertEqual(_half_gap_class(1000, 500), "half_gap_0_99")
        self.assertEqual(_half_gap_class(1000, 400), "half_gap_100_999")
        self.assertEqual(_half_gap_class(10000, 0), "half_gap_5000_plus")


if __name__ == "__main__":
    unittest.main()
