import unittest

from experiment_36_structural_odd_lattice import _ceil_sqrt_ratio


class StructuralOddLatticeTests(unittest.TestCase):
    def test_ceil_sqrt_ratio_rounds_up(self):
        self.assertEqual(_ceil_sqrt_ratio(10, 3, 20, 5), 2)
        self.assertEqual(_ceil_sqrt_ratio(0, 3, 20, 5), 1)


if __name__ == "__main__":
    unittest.main()
