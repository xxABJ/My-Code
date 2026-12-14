import unittest

from experiment_08_np1_two_repair import _selection_rule


class NP1TwoRepairTests(unittest.TestCase):
    def test_rule_prefers_valid_np1(self):
        self.assertEqual(_selection_rule(True, True), "0")

    def test_rule_uses_minus_two_when_np1_fails(self):
        self.assertEqual(_selection_rule(False, True), "2")

    def test_rule_reports_unresolved(self):
        self.assertEqual(_selection_rule(False, False), "unresolved")


if __name__ == "__main__":
    unittest.main()
