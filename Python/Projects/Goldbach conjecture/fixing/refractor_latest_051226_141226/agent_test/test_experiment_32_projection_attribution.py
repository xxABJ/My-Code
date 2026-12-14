import unittest

from experiment_32_projection_attribution import _count_between


class ProjectionAttributionTests(unittest.TestCase):
    def test_half_open_interval_count(self):
        values = {10, 20, 30, 40}
        self.assertEqual(_count_between(values, 20, 40), 2)


if __name__ == "__main__":
    unittest.main()
