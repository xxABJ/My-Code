import unittest

from experiment_34_projection_residues import _residue_row


class ProjectionResidueTests(unittest.TestCase):
    def test_residue_row_marks_exact_prime_pair(self):
        row = _residue_row(40, "q1", 0, 17, [2, 3, 5, 7, 11])
        self.assertTrue(row.both_exactly_state_prime)


if __name__ == "__main__":
    unittest.main()
