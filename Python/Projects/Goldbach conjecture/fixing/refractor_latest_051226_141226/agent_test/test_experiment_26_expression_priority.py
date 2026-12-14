import unittest

from experiment_26_expression_priority import PrioritySelector


class ExpressionPriorityTests(unittest.TestCase):
    def test_all_modes_complete_small_range(self):
        for mode in ("control", "expression_only", "expression_first"):
            selector = PrioritySelector(200, mode)
            selector.run()
            self.assertEqual(len(selector.completed_pairs), 99)
            self.assertIsNone(selector.blocked_ien)

    def test_expression_modes_record_expression_actions(self):
        selector = PrioritySelector(200, "expression_first")
        selector.run()
        self.assertGreater(selector.expression_actions, 0)


if __name__ == "__main__":
    unittest.main()
