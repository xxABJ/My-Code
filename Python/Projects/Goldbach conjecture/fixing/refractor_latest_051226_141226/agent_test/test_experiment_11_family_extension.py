import unittest

from experiment_11_family_extension import _next_state_prime


class FamilyExtensionTests(unittest.TestCase):
    def test_next_state_prime_from_evolved_pd(self):
        self.assertEqual(
            _next_state_prime(17, [2, 3, 5, 7, 11, 13, 17]),
            19,
        )
        self.assertEqual(
            _next_state_prime(19, [2, 3, 5, 7, 11, 13, 17, 19]),
            23,
        )


if __name__ == "__main__":
    unittest.main()
