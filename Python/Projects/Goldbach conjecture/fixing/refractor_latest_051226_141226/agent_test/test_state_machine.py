import unittest

from state_machine import GoldbachStateMachine, Phase


class GoldbachStateMachineTests(unittest.TestCase):
    def test_initial_sequence_is_certified_by_machine_state(self):
        machine = GoldbachStateMachine(30)
        result = machine.run()

        self.assertEqual(result.phase, Phase.COMPLETE)
        self.assertEqual(
            result.primes,
            (2, 3, 5, 7, 11, 13, 17, 19, 23, 29),
        )
        self.assertEqual(len(result.pairs), 14)
        self.assertIsNone(result.blocked_even)

    def test_historical_composites_never_enter_pd(self):
        result = GoldbachStateMachine(10_000).run()
        historical_slips = {
            2501,
            5057,
            5411,
            5561,
            5621,
            5687,
            5747,
            5777,
            5819,
            6065,
            6227,
            6341,
            6671,
            6821,
            6839,
            6905,
            7157,
            7217,
            7241,
            7367,
            7391,
            7787,
            7931,
            8207,
            8375,
            8561,
            8921,
            9131,
            9509,
        }
        certified = set(result.primes)

        self.assertEqual(result.phase, Phase.COMPLETE)
        self.assertTrue(historical_slips.isdisjoint(certified))
        self.assertEqual(len(result.pairs), 4_999)

    def test_every_pair_uses_certified_state(self):
        machine = GoldbachStateMachine(500)
        result = machine.run()
        certified = set(result.primes)

        for even, certificate in result.pairs.items():
            self.assertEqual(certificate.left + certificate.right, even)
            self.assertIn(certificate.left, certified)
            self.assertIn(certificate.right, certified)

    def test_each_prime_has_a_surviving_divisibility_certificate(self):
        machine = GoldbachStateMachine(200)
        machine.run()

        certificates = {
            certificate.candidate: certificate
            for certificate in machine.prime_certificates
        }
        self.assertEqual(set(certificates), set(machine.primes))
        self.assertTrue(
            all(
                certificate.certifies_prime
                for certificate in certificates.values()
            )
        )

    def test_limit_guard(self):
        with self.assertRaises(ValueError):
            GoldbachStateMachine(3)


if __name__ == "__main__":
    unittest.main()
