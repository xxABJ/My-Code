import unittest

from experiment_37_fallback_termination_claim import FallbackTerminationAuditor


class FallbackTerminationClaimTests(unittest.TestCase):
    def test_small_range_has_no_counterexample(self):
        auditor = FallbackTerminationAuditor(200)
        records = auditor.run()
        self.assertGreater(len(records), 0)
        self.assertEqual(len(auditor.counterexamples), 0)
        self.assertIsNone(auditor.blocked_ien)
        self.assertTrue(
            all(not record.exhausted_without_pair for record in records)
        )


if __name__ == "__main__":
    unittest.main()
