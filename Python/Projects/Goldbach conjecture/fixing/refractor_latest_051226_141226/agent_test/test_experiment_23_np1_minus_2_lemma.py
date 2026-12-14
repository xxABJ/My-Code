import unittest

from experiment_23_np1_minus_2_lemma import _control_np1


class NP1Minus2LemmaTests(unittest.TestCase):
    def test_control_np1_returns_integer_for_state_machine_shape(self):
        class State:
            ien = 12
            pair = 5
            pd = [2, 3, 5]

        self.assertEqual(_control_np1(State()), 7)


if __name__ == "__main__":
    unittest.main()
