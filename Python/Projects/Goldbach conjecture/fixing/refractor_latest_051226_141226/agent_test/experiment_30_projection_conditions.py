import csv
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import is_state_prime
from experiment_29_frontier_sqrt_projection import ProjectionObserver
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_30"


@dataclass
class ProjectionCondition:
    ien: int
    branch: str
    base_q: int
    correction: int
    q: int
    q_mod_6: int
    complement: int
    complement_mod_6: int
    q_survives: bool
    complement_survives: bool
    succeeds: bool
    distance_to_dense_frontier: int
    dense_gap: int


def _conditions(observer: ProjectionObserver):
    records = []
    for record in observer.projection_records:
        fallback = next(
            row
            for row in observer.fallback_records
            if row.ien == record.ien
        )
        for branch, base in (("q1", record.q1), ("q2", record.q2)):
            for correction in (-2, 0, 2):
                q = base + correction
                complement = record.ien - q
                q_prime = is_state_prime(q, observer.pd)
                complement_prime = is_state_prime(complement, observer.pd)
                records.append(
                    ProjectionCondition(
                        ien=record.ien,
                        branch=branch,
                        base_q=base,
                        correction=correction,
                        q=q,
                        q_mod_6=q % 6,
                        complement=complement,
                        complement_mod_6=complement % 6,
                        q_survives=q_prime,
                        complement_survives=complement_prime,
                        succeeds=q_prime and complement_prime,
                        distance_to_dense_frontier=(
                            q - record.dense_frontier
                        ),
                        dense_gap=(
                            fallback.starting_peak
                            - record.dense_frontier
                        ),
                    )
                )
    return records


def main() -> None:
    observer = ProjectionObserver(FUTURE_EXPERIMENT_LIMIT)
    observer.run()
    records = _conditions(observer)
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "30_projection_conditions.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    by_branch = {}
    for branch in ("q1", "q2"):
        branch_rows = [
            record for record in records if record.branch == branch
        ]
        by_branch[branch] = {
            correction: sum(
                record.succeeds
                for record in branch_rows
                if record.correction == correction
            )
            for correction in (-2, 0, 2)
        }
    successes_by_mod = Counter(
        (record.branch, record.correction, record.q_mod_6, record.complement_mod_6)
        for record in records
        if record.succeeds
    )
    unique_success_iens = len(
        {record.ien for record in records if record.succeeds}
    )
    summary = [
        "EXPERIMENT 30: PROJECTION CONDITIONS",
        f"limit: {FUTURE_EXPERIMENT_LIMIT}",
        f"fallback_states: {len(observer.projection_records)}",
        f"condition_rows: {len(records)}",
        f"successful_iens_after_neighbors: {unique_success_iens}",
        f"success_by_branch_correction: {by_branch}",
        f"successful_mod6_groups: {successes_by_mod.most_common(15)}",
    ]
    (OUTPUT_DIRECTORY / "30_projection_conditions_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
