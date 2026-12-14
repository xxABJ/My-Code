import unittest
from math import log


class FallbackBoundTests(unittest.TestCase):
    def test_candidate_bounds_are_well_defined(self):
        ien = 160304
        self.assertGreater(ien // 2, 0)
        self.assertGreater(ien ** 0.5, 0)
        self.assertGreater(log(ien, 2) ** 2, 0)


if __name__ == "__main__":
    unittest.main()
