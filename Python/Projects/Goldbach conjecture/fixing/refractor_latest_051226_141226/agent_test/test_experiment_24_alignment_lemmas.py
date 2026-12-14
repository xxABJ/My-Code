import unittest

from experiment_24_alignment_lemmas import _alignment_family


class AlignmentLemmaTests(unittest.TestCase):
    def test_families_are_exactly_classified(self):
        self.assertEqual(_alignment_family("np1", 19, 19, 9), "np1")
        self.assertEqual(
            _alignment_family("np1-2", 17, 19, 9),
            "np1_minus_2",
        )
        self.assertEqual(_alignment_family("np2", 9, 19, 9), "np2")
        self.assertEqual(
            _alignment_family("np2-2", 7, 19, 9),
            "np2_minus_2",
        )


if __name__ == "__main__":
    unittest.main()
