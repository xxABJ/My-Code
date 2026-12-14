import unittest

from experiment_21_dominant_state_classifier import _v2


class DominantStateClassifierTests(unittest.TestCase):
    def test_v2(self):
        self.assertEqual(_v2(96), 5)
        self.assertEqual(_v2(768), 8)
        self.assertEqual(_v2(18), 1)


if __name__ == "__main__":
    unittest.main()
