import csv
from dataclasses import asdict, dataclass
from math import ceil, isqrt
from pathlib import Path

from experiment_01_original_expression import en_exact, is_state_prime
from experiment_27_fallback_trigger import FallbackObserver
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_29"


@dataclass
class ProjectionRecord:
    ien: int
    dense_frontier: int
    pair: int
    f: int
    odd_part: int
    q1: int
    q2: int
    q1_prime: bool
    q1_complement_prime: bool
    q2_prime: bool
    q2_complement_prime: bool
    successful_projection: str
    actions_saved_estimate: int


def _ceil_sqrt(value: int) -> int:
    if value <= 0:
        return 0
    root = isqrt(value)
    return root if root * root == value else root + 1


def projection_candidates(
    ien: int, dense_frontier: int, pair: int, pd: list[int]
):
    f = pair * 2
    odd_part = en_exact(ien)
    q1 = dense_frontier + 2 * _ceil_sqrt(abs(ien - f))
    q2 = dense_frontier + 2 * _ceil_sqrt(odd_part)
    return (
        ("q1", q1, ien - q1),
        ("q2", q2, ien - q2),
    )


class ProjectionObserver(FallbackObserver):
    def __init__(self, limit: int):
        super().__init__(limit)
        self.projection_records: list[ProjectionRecord] = []

    def run_current_ien(self) -> bool:
        if (
            self._known_pair() is not None
            or self._local_repair() is not None
        ):
            return super().run_current_ien()
        dense = self.odd_candidate - 2
        candidates = projection_candidates(
            self.ien, dense, self.pair, self.pd
        )
        before_fallback = len(self.fallback_records)
        result = super().run_current_ien()
        if not result or len(self.fallback_records) == before_fallback:
            return result
        row = self.fallback_records[-1]
        f = self.pair * 2
        odd = en_exact(self.ien)
        checks = []
        successful = ""
        for name, q, complement in candidates:
            q_prime = is_state_prime(q, self.pd)
            complement_prime = is_state_prime(complement, self.pd)
            checks.append((name, q, complement, q_prime, complement_prime))
            if not successful and q_prime and complement_prime:
                successful = name
        q1 = checks[0]
        q2 = checks[1]
        self.projection_records.append(
            ProjectionRecord(
                ien=self.ien,
                dense_frontier=dense,
                pair=self.pair,
                f=f,
                odd_part=odd,
                q1=q1[1],
                q2=q2[1],
                q1_prime=q1[3],
                q1_complement_prime=q1[4],
                q2_prime=q2[3],
                q2_complement_prime=q2[4],
                successful_projection=successful,
                actions_saved_estimate=row.actions_required
                if successful
                else 0,
            )
        )
        return result


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    observer = ProjectionObserver(limit)
    observer.run()
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    records = observer.projection_records
    with (OUTPUT_DIRECTORY / "29_frontier_sqrt_projection.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    successes = [record for record in records if record.successful_projection]
    summary = [
        "EXPERIMENT 29: FRONTIER SQRT PROJECTION",
        f"limit: {limit}",
        f"genuine_fallback_states: {len(records)}",
        f"projection_successes: {len(successes)}",
        f"q1_successes: "
        + str(sum(r.successful_projection == "q1" for r in successes)),
        f"q2_successes: "
        + str(sum(r.successful_projection == "q2" for r in successes)),
        f"estimated_actions_saved: "
        + str(sum(r.actions_saved_estimate for r in successes)),
        f"blocked_ien: {observer.blocked_ien}",
    ]
    (OUTPUT_DIRECTORY / "29_frontier_sqrt_projection_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
