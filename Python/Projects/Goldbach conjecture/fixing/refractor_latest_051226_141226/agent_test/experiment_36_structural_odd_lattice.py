import csv
from dataclasses import asdict, dataclass
from math import isqrt
from pathlib import Path

from experiment_01_original_expression import en_exact, is_state_prime
from experiment_29_frontier_sqrt_projection import projection_candidates
from experiment_31_projection_selector import SixPointProjectionSelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_36"


@dataclass
class OddLatticeRecord:
    ien: int
    dense_frontier: int
    peak_pd: int
    active_pair: int
    f: int
    odd_part: int
    delta: int
    raw_k: int
    bounded_k: int
    p: int
    q: int
    p_state_prime: bool
    q_in_pd: bool
    exact_hit: bool


def _ceil_sqrt_ratio(delta: int, odd: int, peak: int, dense: int) -> int:
    denominator = peak + dense
    if denominator <= 0:
        return 1
    numerator = delta * odd
    root = isqrt(numerator // denominator)
    estimate = root
    if estimate * estimate * denominator < numerator:
        estimate += 1
    return max(1, estimate)


def structural_pair(ien: int, dense: int, peak: int, pair: int, pd: list[int]):
    f = pair * 2
    odd = en_exact(ien)
    delta = abs(ien - f)
    raw_k = _ceil_sqrt_ratio(delta, odd, peak, dense)
    bounded_k = min(raw_k, ien // 2 - 1)
    bounded_k = max(1, bounded_k)
    q = 2 * bounded_k + 1
    p = ien - q
    return (
        f,
        odd,
        delta,
        raw_k,
        bounded_k,
        p,
        q,
        is_state_prime(p, pd),
        q in set(pd),
    )


class StructuralObserver(SixPointProjectionSelector):
    def __init__(self, limit: int):
        super().__init__(limit, True)
        self.structural_records: list[OddLatticeRecord] = []

    def _expression_or_projection_available(self) -> bool:
        members = set(self.pd)
        for _, q in self._expression_candidates():
            if is_state_prime(q, self.pd) and self.ien - q in members:
                return True
        for _, q, complement in (
            item
            for name, base_q, base_complement in projection_candidates(
                self.ien, self.odd_candidate - 2, self.pair, self.pd
            )
            for item in (
                (name + "-2", base_q - 2, base_complement + 2),
                (name, base_q, base_complement),
                (name + "+2", base_q + 2, base_complement - 2),
            )
        ):
            if (
                is_state_prime(q, self.pd)
                and complement in members
            ):
                return True
        return False

    def run_current_ien(self) -> bool:
        genuine_fallback = (
            self._known_pair() is None
            and self._local_repair() is None
            and not self._expression_or_projection_available()
        )
        if genuine_fallback:
            (
                f,
                odd,
                delta,
                raw_k,
                bounded_k,
                p,
                q,
                p_prime,
                q_in_pd,
            ) = structural_pair(
                self.ien,
                self.odd_candidate - 2,
                max(self.pd),
                self.pair,
                self.pd,
            )
            self.structural_records.append(
                OddLatticeRecord(
                    ien=self.ien,
                    dense_frontier=self.odd_candidate - 2,
                    peak_pd=max(self.pd),
                    active_pair=self.pair,
                    f=f,
                    odd_part=odd,
                    delta=delta,
                    raw_k=raw_k,
                    bounded_k=bounded_k,
                    p=p,
                    q=q,
                    p_state_prime=p_prime,
                    q_in_pd=q_in_pd,
                    exact_hit=p_prime and q_in_pd,
                )
            )
        return super().run_current_ien()


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    observer = StructuralObserver(limit)
    observer.run()
    records = observer.structural_records
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "36_structural_odd_lattice.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    summary = [
        "EXPERIMENT 36: STRUCTURAL ODD-LATTICE EXPRESSION",
        f"limit: {limit}",
        f"fallback_states: {len(records)}",
        f"p_state_prime: {sum(r.p_state_prime for r in records)}",
        f"q_in_pd: {sum(r.q_in_pd for r in records)}",
        f"exact_hits: {sum(r.exact_hit for r in records)}",
    ]
    (OUTPUT_DIRECTORY / "36_structural_odd_lattice_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
