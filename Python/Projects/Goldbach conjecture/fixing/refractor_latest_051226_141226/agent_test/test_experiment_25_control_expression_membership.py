import unittest

from experiment_25_control_expression_membership import _output_memberships


class ControlExpressionMembershipTests(unittest.TestCase):
    def test_memberships_include_exact_historical_outputs(self):
        memberships = _output_memberships(17, 19, 9)
        self.assertIn("np1_minus_2", memberships)

    def test_foreign_value_has_no_membership(self):
        self.assertEqual(_output_memberships(101, 19, 9), [])


if __name__ == "__main__":
    unittest.main()
