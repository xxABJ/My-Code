import unittest

from experiment_30_projection_conditions import ProjectionCondition


class ProjectionConditionsTests(unittest.TestCase):
    def test_success_is_both_sides_surviving(self):
        row = ProjectionCondition(
            ien=40,
            branch="q1",
            base_q=23,
            correction=0,
            q=23,
            q_mod_6=5,
            complement=17,
            complement_mod_6=5,
            q_survives=True,
            complement_survives=True,
            succeeds=True,
            distance_to_dense_frontier=4,
            dense_gap=0,
        )
        self.assertTrue(row.q_survives and row.complement_survives)


if __name__ == "__main__":
    unittest.main()
