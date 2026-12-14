import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_06_missing_frontier import MissingFrontierExperiment
from experiment_01_original_expression import is_state_prime


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_11"


@dataclass
class FamilyOccurrence:
    ien: int
    family: str
    partner: int
    correction: int
    candidate: int
    candidate_is_prime: bool
    candidate_beyond_frontier: bool
    candidate_is_next_frontier_prime: bool
    later_frontier_ien: int
    gap_from_frontier: int


def _next_state_prime(frontier: int, pd: list[int]) -> int:
    candidate = frontier + 2 if frontier > 2 else 3
    while True:
        if is_state_prime(candidate, pd):
            return candidate
        candidate += 2


def main() -> None:
    limit = 100_000
    experiment = MissingFrontierExperiment(limit=limit)
    missing_cases = experiment.run()
    families = (
        ("partner_5_np1", 5, 0),
        ("partner_7_np1_minus_2", 7, -2),
        ("partner_13_np1", 13, 0),
    )
    records = []
    for case in missing_cases:
        pd = eval(case.pd_before)
        frontier = max(pd)
        next_prime = _next_state_prime(frontier, pd)
        for family, partner, correction in families:
            predicted = case.np1 + correction
            if case.ien != predicted + partner:
                continue
            prime = is_state_prime(predicted, pd)
            records.append(
                FamilyOccurrence(
                    ien=case.ien,
                    family=family,
                    partner=partner,
                    correction=correction,
                    candidate=predicted,
                    candidate_is_prime=prime,
                    candidate_beyond_frontier=predicted > frontier,
                    candidate_is_next_frontier_prime=predicted == next_prime,
                    later_frontier_ien=limit + 2,
                    gap_from_frontier=predicted - frontier,
                )
            )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIRECTORY / "11_family_extension.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    checkpoints = (1000, 5000, 10_000, 25_000, 50_000, 100_000)
    family_summary = {}
    for family, _, _ in families:
        rows = [record for record in records if record.family == family]
        family_summary[family] = {
            "occurrences": len(rows),
            "prime_occurrences": sum(
                record.candidate_is_prime for record in rows
            ),
            "next_frontier_occurrences": sum(
                record.candidate_is_next_frontier_prime for record in rows
            ),
            "last_occurrence": rows[-1].ien if rows else None,
            "checkpoint_counts": {
                checkpoint: sum(
                    record.ien <= checkpoint for record in rows
                )
                for checkpoint in checkpoints
            },
        }
    summary_lines = [
        "EXPERIMENT 11: STRONG FAMILY EXTENSION",
        f"limit: {limit}",
        f"total_occurrences: {len(records)}",
        f"family_summary: {family_summary}",
    ]
    (OUTPUT_DIRECTORY / "11_family_extension_summary.txt").write_text(
        "\n".join(summary_lines) + "\n", encoding="utf-8"
    )
    print("\n".join(summary_lines))


if __name__ == "__main__":
    main()
