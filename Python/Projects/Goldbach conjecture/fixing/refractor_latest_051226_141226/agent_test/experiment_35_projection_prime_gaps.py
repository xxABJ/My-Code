import bisect
import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_29_frontier_sqrt_projection import ProjectionObserver
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_35"


@dataclass
class ProjectionGapRecord:
    ien: int
    branch: str
    correction: int
    q: int
    complement: int
    succeeds: bool
    previous_q_prime: int
    next_q_prime: int
    q_left_gap: int
    q_right_gap: int
    previous_complement_prime: int
    next_complement_prime: int
    complement_left_gap: int
    complement_right_gap: int
    symmetric_q_landing: bool
    symmetric_complement_landing: bool


def _neighbors(value: int, pd: list[int]):
    index = bisect.bisect_left(pd, value)
    previous = pd[index - 1] if index > 0 else 0
    next_prime = pd[index] if index < len(pd) and pd[index] != value else (
        pd[index + 1] if index + 1 < len(pd) else pd[-1]
    )
    return previous, next_prime


def main() -> None:
    observer = ProjectionObserver(FUTURE_EXPERIMENT_LIMIT)
    observer.run()
    pd = sorted(observer.pd)
    records = []
    for record in observer.projection_records:
        for branch, base in (("q1", record.q1), ("q2", record.q2)):
            for correction in (-2, 0, 2):
                q = base + correction
                complement = record.ien - q
                q_previous, q_next = _neighbors(q, pd)
                c_previous, c_next = _neighbors(complement, pd)
                succeeds = (
                    q > 1
                    and complement > 1
                    and q in observer.pd
                    and complement in observer.pd
                )
                q_left = q - q_previous
                q_right = q_next - q
                c_left = complement - c_previous
                c_right = c_next - complement
                records.append(
                    ProjectionGapRecord(
                        ien=record.ien,
                        branch=branch,
                        correction=correction,
                        q=q,
                        complement=complement,
                        succeeds=succeeds,
                        previous_q_prime=q_previous,
                        next_q_prime=q_next,
                        q_left_gap=q_left,
                        q_right_gap=q_right,
                        previous_complement_prime=c_previous,
                        next_complement_prime=c_next,
                        complement_left_gap=c_left,
                        complement_right_gap=c_right,
                        symmetric_q_landing=(
                            q_left == q_right and q_left > 0
                        ),
                        symmetric_complement_landing=(
                            c_left == c_right and c_left > 0
                        ),
                    )
                )
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "35_projection_prime_gaps.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    success = [record for record in records if record.succeeds]
    failure = [record for record in records if not record.succeeds]
    summary = [
        "EXPERIMENT 35: PROJECTION PRIME GAPS",
        f"limit: {FUTURE_EXPERIMENT_LIMIT}",
        f"rows: {len(records)}",
        f"successes: {len(success)}",
        f"failures: {len(failure)}",
        f"success_q_symmetric: "
        + str(sum(record.symmetric_q_landing for record in success)),
        f"failure_q_symmetric: "
        + str(sum(record.symmetric_q_landing for record in failure)),
        f"success_complement_symmetric: "
        + str(sum(record.symmetric_complement_landing for record in success)),
        f"failure_complement_symmetric: "
        + str(sum(record.symmetric_complement_landing for record in failure)),
    ]
    (OUTPUT_DIRECTORY / "35_projection_prime_gaps_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
