import unittest

from experiment_04_prediction_law import next_frontier_prime


class PredictionLawTests(unittest.TestCase):
    def test_next_frontier_prime_uses_evolved_state(self):
        self.assertEqual(next_frontier_prime(17, [2, 3, 5, 7, 11, 13, 17]), 19)
        self.assertEqual(next_frontier_prime(19, [2, 3, 5, 7, 11, 13, 17, 19]), 23)


if __name__ == "__main__":
    unittest.main()
