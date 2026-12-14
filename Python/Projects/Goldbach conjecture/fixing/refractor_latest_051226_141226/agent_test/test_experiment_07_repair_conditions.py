import unittest

from experiment_07_repair_conditions import valuation_two


class RepairConditionTests(unittest.TestCase):
    def test_power_of_two_valuation(self):
        self.assertEqual(valuation_two(8), 3)
        self.assertEqual(valuation_two(96), 5)
        self.assertEqual(valuation_two(384), 7)
        self.assertEqual(valuation_two(768), 8)


if __name__ == "__main__":
    unittest.main()
