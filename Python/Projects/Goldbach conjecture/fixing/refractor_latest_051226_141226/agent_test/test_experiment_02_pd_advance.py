import unittest

from experiment_02_pd_advance import PDAdvanceExperiment


class PDAdvanceExperimentTests(unittest.TestCase):
    def test_all_modes_record_every_even_number(self):
        for mode in ("expression", "complement", "front"):
            records = PDAdvanceExperiment(mode, 100).run()
            self.assertEqual(
                [record.ien for record in records],
                list(range(4, 101, 2)),
            )

    def test_pd_members_remain_state_valid(self):
        for mode in ("expression", "complement", "front"):
            experiment = PDAdvanceExperiment(mode, 500)
            records = experiment.run()
            self.assertTrue(all(record.pd_state_valid for record in records))

    def test_odd_front_discovers_five_for_ien_eight(self):
        experiment = PDAdvanceExperiment("front", 8)
        records = experiment.run()
        record = next(record for record in records if record.ien == 8)
        self.assertIn(5, experiment.pd)
        self.assertTrue(record.pair_found)
        self.assertEqual(record.pair, "(3, 5)")


if __name__ == "__main__":
    unittest.main()
