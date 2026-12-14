import unittest

from experiment_33_direct_projection_relations import DirectRelation


class DirectProjectionRelationsTests(unittest.TestCase):
    def test_relation_fields_are_consistent(self):
        row = DirectRelation(
            ien=8,
            source="q1-2",
            candidate=5,
            partner=3,
            dense_frontier=3,
            peak_pd=3,
            density_gap=0,
            active_pair=3,
            f=6,
            odd_part=2,
            candidate_minus_frontier=2,
            candidate_minus_odd=3,
            candidate_minus_pair=2,
            candidate_mod_6=5,
            partner_mod_6=3,
            candidate_above_peak=True,
            immediate_actions_saved=1,
        )
        self.assertEqual(row.candidate + row.partner, row.ien)


if __name__ == "__main__":
    unittest.main()
