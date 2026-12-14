import unittest

from experiment_27_fallback_trigger import FallbackObserver


class FallbackTriggerTests(unittest.TestCase):
    def test_observer_completes_small_range(self):
        observer = FallbackObserver(100)
        observer.run()
        self.assertIsNone(observer.blocked_ien)
        self.assertEqual(len(observer.completed_pairs), 49)

    def test_fallback_records_have_no_initial_expression_output(self):
        observer = FallbackObserver(200)
        observer.run()
        self.assertTrue(
            all(
                record.expression_outputs_initially_valid == 0
                for record in observer.fallback_records
            )
        )


if __name__ == "__main__":
    unittest.main()
