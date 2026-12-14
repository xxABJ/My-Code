import unittest

from experiment_10_small_partner_families import _relation


class SmallPartnerFamilyTests(unittest.TestCase):
    def test_relation_classes(self):
        self.assertEqual(_relation(43, 43), "np1")
        self.assertEqual(_relation(91, 89), "np1-2")
        self.assertEqual(_relation(41, 43), "np1+2")
        self.assertEqual(_relation(11, 17), "other")


if __name__ == "__main__":
    unittest.main()
