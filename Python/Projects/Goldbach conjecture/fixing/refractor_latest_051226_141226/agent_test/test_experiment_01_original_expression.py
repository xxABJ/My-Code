import unittest

from experiment_01_original_expression import (
    OriginalExpressionExperiment,
    en_exact,
)


class OriginalExpressionExperimentTests(unittest.TestCase):
    def test_exact_odd_part_operation(self):
        self.assertEqual(en_exact(2), 2)
        self.assertEqual(en_exact(16), 2)
        self.assertEqual(en_exact(24), 3)
        self.assertEqual(en_exact(30), 15)

    def test_every_record_preserves_expression_sum(self):
        for use_repair in (False, True):
            machine = OriginalExpressionExperiment(
                f"test_{use_repair}", 200, use_repair
            )
            records = machine.run()
            self.assertTrue(all(record.sum_preserved for record in records))

    def test_results_are_recorded_for_each_even_number(self):
        machine = OriginalExpressionExperiment("test", 100, True)
        records = machine.run()
        self.assertEqual(
            [record.ien for record in records],
            list(range(4, 101, 2)),
        )


if __name__ == "__main__":
    unittest.main()
