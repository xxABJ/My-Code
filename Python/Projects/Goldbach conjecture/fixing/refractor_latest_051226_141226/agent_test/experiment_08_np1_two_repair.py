import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_06_missing_frontier import MissingFrontierExperiment
from experiment_07_repair_conditions import valuation_two
from experiment_01_original_expression import first_known_divisor, is_state_prime


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_08"


@dataclass
class NP1RepairRecord:
    ien: int
    v2_ien: int
    odd_part: int
    np1: int
    np1_minus_2: int
    np1_mod_6: int
    np1_minus_2_mod_6: int
    largest_pd_mod_6: int
    f_mod_6: int
    np1_is_state_prime: bool
    np1_divisor: str
    np1_minus_2_is_state_prime: bool
    np1_minus_2_divisor: str
    missing_value: int
    correct_delta: str
    selected_by_rule: str
    rule_correct: bool


def _selection_rule(
    np1_is_prime: bool, np1_minus_2_is_prime: bool
) -> str:
    if np1_is_prime:
        return "0"
    if np1_minus_2_is_prime:
        return "2"
    return "unresolved"


def main() -> None:
    experiment = MissingFrontierExperiment(limit=1000)
    missing = experiment.run()
    records = []

    for record in missing:
        pd = eval(record.pd_before)
        np1_prime = is_state_prime(record.np1, pd)
        minus_two = record.np1 - 2
        minus_two_prime = is_state_prime(minus_two, pd)
        np1_divisor = first_known_divisor(record.np1, pd)
        minus_two_divisor = first_known_divisor(minus_two, pd)
        correct_delta = (
            "0"
            if record.missing_value == record.np1
            else "2"
            if record.missing_value == minus_two
            else "neither"
        )
        selected = _selection_rule(np1_prime, minus_two_prime)
        records.append(
            NP1RepairRecord(
                ien=record.ien,
                v2_ien=valuation_two(record.ien),
                odd_part=record.odd_part,
                np1=record.np1,
                np1_minus_2=minus_two,
                np1_mod_6=record.np1 % 6,
                np1_minus_2_mod_6=minus_two % 6,
                largest_pd_mod_6=max(pd) % 6,
                f_mod_6=record.f % 6,
                np1_is_state_prime=np1_prime,
                np1_divisor="" if np1_divisor is None else str(np1_divisor),
                np1_minus_2_is_state_prime=minus_two_prime,
                np1_minus_2_divisor=(
                    "" if minus_two_divisor is None else str(minus_two_divisor)
                ),
                missing_value=record.missing_value,
                correct_delta=correct_delta,
                selected_by_rule=selected,
                rule_correct=selected == correct_delta,
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    csv_path = OUTPUT_DIRECTORY / "08_np1_two_repair.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    delta_zero = [record for record in records if record.correct_delta == "0"]
    delta_two = [record for record in records if record.correct_delta == "2"]
    neither = [record for record in records if record.correct_delta == "neither"]
    correct = sum(record.rule_correct for record in records)
    false_zero = [
        record
        for record in neither
        if record.selected_by_rule == "0"
    ]
    false_two = [
        record
        for record in neither
        if record.selected_by_rule == "2"
    ]
    summary = [
        "EXPERIMENT 08: NP1 VERSUS NP1-2",
        f"cases: {len(records)}",
        f"correct_delta_0: {len(delta_zero)}",
        f"correct_delta_2: {len(delta_two)}",
        f"neither_delta: {len(neither)}",
        f"selection_rule_correct: {correct}",
        f"selection_rule_fraction: {correct / len(records):.4f}",
        f"false_delta_0_selections: {len(false_zero)}",
        f"false_delta_2_selections: {len(false_two)}",
        "delta_2_rows: "
        + str(
            [
                {
                    "ien": record.ien,
                    "v2": record.v2_ien,
                    "odd": record.odd_part,
                    "np1": record.np1,
                    "np1_mod_6": record.np1_mod_6,
                    "np1_minus_2_mod_6": record.np1_minus_2_mod_6,
                }
                for record in delta_two
            ]
        ),
    ]
    (OUTPUT_DIRECTORY / "08_np1_two_repair_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
