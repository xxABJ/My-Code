import unittest

from experiment_35_projection_prime_gaps import _neighbors


class ProjectionPrimeGapTests(unittest.TestCase):
    def test_neighbors_for_nonprime_value(self):
        self.assertEqual(
            _neighbors(10, [2, 3, 5, 7, 11, 13]),
            (7, 11),
        )

    def test_neighbors_for_prime_value(self):
        self.assertEqual(
            _neighbors(11, [2, 3, 5, 7, 11, 13]),
            (7, 13),
        )


if __name__ == "__main__":
    unittest.main()
