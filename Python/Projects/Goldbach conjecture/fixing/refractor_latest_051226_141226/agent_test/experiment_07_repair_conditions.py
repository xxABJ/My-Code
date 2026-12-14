import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_06_missing_frontier import MissingFrontierExperiment
from experiment_01_original_expression import en_exact


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_07"


def valuation_two(value: int) -> int:
    exponent = 0
    while value % 2 == 0:
        exponent += 1
        value //= 2
    return exponent


@dataclass
class RepairConditionRecord:
    ien: int
    branch: str
    v2_ien: int
    odd_part: int
    largest_pd: int
    f: int
    f_minus_ien: int
    np1: int
    np2: int
    missing_value: int
    resolved: bool
    operation: str
    successful_expression_side: str
    missing_minus_largest_pd: int
    missing_minus_odd_part: int
    missing_minus_np1: int
    missing_minus_np2: int
    distance_to_previous_success: int
    distance_to_next_success: int


def _side(operation: str) -> str:
    if operation == "none":
        return "none"
    if "np1" in operation:
        return "np1-side"
    if "np2" in operation:
        return "np2-side"
    if "f_minus_odd" in operation or "ien_minus_largest_pd" in operation:
        return "state-equation"
    return "derived"


def main() -> None:
    experiment = MissingFrontierExperiment(limit=1000)
    missing = experiment.run()
    successes = [record.ien for record in missing if record.resolved]

    records = []
    for record in missing:
        largest = max(eval(record.pd_before))
        previous_success = max(
            (success for success in successes if success < record.ien),
            default=0,
        )
        next_success = min(
            (success for success in successes if success > record.ien),
            default=record.ien,
        )
        records.append(
            RepairConditionRecord(
                ien=record.ien,
                branch=record.branch,
                v2_ien=valuation_two(record.ien),
                odd_part=en_exact(record.ien),
                largest_pd=largest,
                f=record.f,
                f_minus_ien=record.f - record.ien,
                np1=record.np1,
                np2=record.np2,
                missing_value=record.missing_value,
                resolved=record.resolved,
                operation=record.operation_producing_missing,
                successful_expression_side=_side(
                    record.operation_producing_missing
                ),
                missing_minus_largest_pd=record.missing_value - largest,
                missing_minus_odd_part=record.missing_value
                - en_exact(record.ien),
                missing_minus_np1=record.missing_value - record.np1,
                missing_minus_np2=record.missing_value - record.np2,
                distance_to_previous_success=record.ien - previous_success,
                distance_to_next_success=next_success - record.ien,
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIRECTORY / "07_repair_conditions.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    successes_only = [record for record in records if record.resolved]
    failures = [record for record in records if not record.resolved]
    success_v2 = sorted({record.v2_ien for record in successes_only})
    failure_v2 = sorted({record.v2_ien for record in failures})
    success_sides = {}
    for record in successes_only:
        success_sides[record.successful_expression_side] = (
            success_sides.get(record.successful_expression_side, 0) + 1
        )
    summary = [
        "EXPERIMENT 07: REPAIR CONDITIONS",
        f"cases: {len(records)}",
        f"successes: {len(successes_only)}",
        f"failures: {len(failures)}",
        f"successful_ien_values: {successes}",
        f"successful_v2_values: {success_v2}",
        f"failure_v2_values: {failure_v2}",
        f"successful_expression_sides: {success_sides}",
        "successful_rows: "
        + str(
            [
                {
                    "ien": record.ien,
                    "v2": record.v2_ien,
                    "odd": record.odd_part,
                    "operation": record.operation,
                    "missing-np1": record.missing_minus_np1,
                    "missing-np2": record.missing_minus_np2,
                }
                for record in successes_only
            ]
        ),
    ]
    (OUTPUT_DIRECTORY / "07_repair_conditions_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
