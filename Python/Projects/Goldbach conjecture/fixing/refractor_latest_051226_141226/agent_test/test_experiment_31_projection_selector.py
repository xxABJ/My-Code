import unittest

from experiment_31_projection_selector import SixPointProjectionSelector


class ProjectionSelectorTests(unittest.TestCase):
    def test_control_and_projection_complete_small_range(self):
        for enabled in (False, True):
            selector = SixPointProjectionSelector(200, enabled)
            selector.run()
            self.assertEqual(len(selector.completed_pairs), 99)
            self.assertIsNone(selector.blocked_ien)

    def test_projection_mode_records_projection_actions(self):
        selector = SixPointProjectionSelector(300, True)
        selector.run()
        self.assertGreater(selector.projection_actions, 0)


if __name__ == "__main__":
    unittest.main()
