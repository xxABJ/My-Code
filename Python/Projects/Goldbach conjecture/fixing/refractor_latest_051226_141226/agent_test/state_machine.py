from dataclasses import dataclass
from enum import Enum, auto
from typing import Optional


class Phase(Enum):
    SEED = auto()
    CLASSIFY = auto()
    SEARCH_PAIR = auto()
    ADVANCE = auto()
    BLOCKED = auto()
    COMPLETE = auto()


@dataclass(frozen=True)
class DivisibilityCertificate:
    candidate: int
    divisor: Optional[int]
    tested_divisors: tuple[int, ...]

    @property
    def certifies_prime(self) -> bool:
        return self.divisor is None


@dataclass(frozen=True)
class GoldbachCertificate:
    even: int
    left: int
    right: int


@dataclass
class MachineSnapshot:
    phase: Phase
    candidate: int
    primes: tuple[int, ...]
    pairs: dict[int, GoldbachCertificate]
    blocked_even: Optional[int]
    steps: int


class GoldbachStateMachine:
    """A sequential state machine driven only by its own certified prime list."""

    def __init__(self, limit: int):
        if limit < 4:
            raise ValueError("limit must be at least 4")
        self.limit = limit
        self.phase = Phase.SEED
        self.candidate = 2
        self.primes: list[int] = []
        self._prime_set: set[int] = set()
        self.pairs: dict[int, GoldbachCertificate] = {}
        self.prime_certificates: list[DivisibilityCertificate] = []
        self.blocked_even: Optional[int] = None
        self.steps = 0
        self._certificate: Optional[DivisibilityCertificate] = None

    def snapshot(self) -> MachineSnapshot:
        return MachineSnapshot(
            phase=self.phase,
            candidate=self.candidate,
            primes=tuple(self.primes),
            pairs=self.pairs.copy(),
            blocked_even=self.blocked_even,
            steps=self.steps,
        )

    def _classify_candidate(self, candidate: int) -> DivisibilityCertificate:
        tested: list[int] = []
        for prime in self.primes:
            if prime * prime > candidate:
                break
            tested.append(prime)
            if candidate % prime == 0:
                return DivisibilityCertificate(candidate, prime, tuple(tested))
        return DivisibilityCertificate(candidate, None, tuple(tested))

    def _accept_certificate(
        self, certificate: DivisibilityCertificate
    ) -> bool:
        if not certificate.certifies_prime:
            return False
        if certificate.candidate in self._prime_set:
            return False
        self.primes.append(certificate.candidate)
        self._prime_set.add(certificate.candidate)
        return True

    def _search_pair(self, even: int) -> Optional[GoldbachCertificate]:
        for left in self.primes:
            if left > even // 2:
                break
            right = even - left
            if right in self._prime_set:
                return GoldbachCertificate(even, left, right)
        return None

    def step(self) -> Phase:
        self.steps += 1

        if self.phase == Phase.SEED:
            certificate = DivisibilityCertificate(2, None, ())
            self.prime_certificates.append(certificate)
            self._accept_certificate(certificate)
            self.phase = Phase.CLASSIFY
            self.candidate = 3

        elif self.phase == Phase.CLASSIFY:
            certificate = self._classify_candidate(self.candidate)
            self._certificate = certificate
            if self._accept_certificate(certificate):
                self.prime_certificates.append(certificate)
            self.phase = (
                Phase.SEARCH_PAIR
                if self.candidate >= 4 and self.candidate % 2 == 0
                else Phase.ADVANCE
            )

        elif self.phase == Phase.SEARCH_PAIR:
            pair = self._search_pair(self.candidate)
            if pair is None:
                self.blocked_even = self.candidate
                self.phase = Phase.BLOCKED
            else:
                self.pairs[self.candidate] = pair
                self.phase = Phase.ADVANCE

        elif self.phase == Phase.ADVANCE:
            self.candidate += 1
            self._certificate = None
            self.phase = (
                Phase.COMPLETE
                if self.candidate > self.limit
                else Phase.CLASSIFY
            )

        elif self.phase in (Phase.BLOCKED, Phase.COMPLETE):
            pass

        return self.phase

    def run(self) -> MachineSnapshot:
        while self.phase not in (Phase.BLOCKED, Phase.COMPLETE):
            self.step()
        return self.snapshot()


def format_summary(snapshot: MachineSnapshot) -> str:
    status = (
        f"blocked at {snapshot.blocked_even}"
        if snapshot.phase == Phase.BLOCKED
        else f"completed through {snapshot.candidate - 1}"
    )
    return (
        f"{status}: {len(snapshot.primes)} certified primes, "
        f"{len(snapshot.pairs)} Goldbach pairs, {snapshot.steps} transitions"
    )


def main() -> None:
    limit = 10_000
    result = GoldbachStateMachine(limit).run()
    print(format_summary(result))


if __name__ == "__main__":
    main()
