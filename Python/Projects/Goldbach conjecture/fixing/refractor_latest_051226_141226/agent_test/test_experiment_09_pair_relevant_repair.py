import unittest

from experiment_09_pair_relevant_repair import _candidate_sources


class PairRelevantRepairTests(unittest.TestCase):
    def test_candidate_sources_are_constrained(self):
        self.assertEqual(
            _candidate_sources(91),
            (("np1", 91), ("np1-2", 89), ("np1+2", 93)),
        )


if __name__ == "__main__":
    unittest.main()
