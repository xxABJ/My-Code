import unittest

from experiment_29_frontier_sqrt_projection import _ceil_sqrt


class FrontierSqrtProjectionTests(unittest.TestCase):
    def test_ceil_sqrt_exact_and_nonexact(self):
        self.assertEqual(_ceil_sqrt(0), 0)
        self.assertEqual(_ceil_sqrt(16), 4)
        self.assertEqual(_ceil_sqrt(17), 5)


if __name__ == "__main__":
    unittest.main()
