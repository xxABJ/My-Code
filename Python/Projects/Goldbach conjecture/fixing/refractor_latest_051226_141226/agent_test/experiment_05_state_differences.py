import csv
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_03_expression_prediction import ExpressionPredictionExperiment
from experiment_01_original_expression import en_exact


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_05"


@dataclass
class StateDifferenceRecord:
    previous_ien: int
    ien: int
    delta_ien: int
    previous_pair: int
    pair: int
    delta_pair: int
    previous_odd_part: int
    odd_part: int
    delta_odd_part: int
    previous_f: int
    f: int
    delta_f: int
    previous_np1: int
    np1: int
    delta_np1: int
    previous_np2: int
    np2: int
    delta_np2: int
    previous_frontier: int
    frontier: int
    delta_frontier: int
    np2_minus_frontier: int
    source_branch: str


def _write_csv(path: Path, records: list[StateDifferenceRecord]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)


def main() -> None:
    experiment = ExpressionPredictionExperiment(limit=1000)
    experiment.run()

    states = []
    for even in range(4, 1002, 2):
        frontier = experiment.pd_frontier_at_ien[even]
        branch, np1, np2 = experiment._base_expression_for_ien(even)
        pair = experiment.active_pair_at_ien[even]
        states.append(
            {
                "ien": even,
                "pair": pair,
                "odd_part": en_exact(even),
                "f": pair * 2,
                "np1": np1,
                "np2": np2,
                "frontier": frontier,
                "branch": branch,
            }
        )

    records = []
    for previous, current in zip(states, states[1:]):
        records.append(
            StateDifferenceRecord(
                previous_ien=previous["ien"],
                ien=current["ien"],
                delta_ien=current["ien"] - previous["ien"],
                previous_pair=previous["pair"],
                pair=current["pair"],
                delta_pair=current["pair"] - previous["pair"],
                previous_odd_part=previous["odd_part"],
                odd_part=current["odd_part"],
                delta_odd_part=current["odd_part"] - previous["odd_part"],
                previous_f=previous["f"],
                f=current["f"],
                delta_f=current["f"] - previous["f"],
                previous_np1=previous["np1"],
                np1=current["np1"],
                delta_np1=current["np1"] - previous["np1"],
                previous_np2=previous["np2"],
                np2=current["np2"],
                delta_np2=current["np2"] - previous["np2"],
                previous_frontier=previous["frontier"],
                frontier=current["frontier"],
                delta_frontier=current["frontier"] - previous["frontier"],
                np2_minus_frontier=current["np2"] - current["frontier"],
                source_branch=previous["branch"],
            )
        )

    signatures = Counter(
        (
            record.delta_pair,
            record.delta_odd_part,
            record.delta_f,
            record.delta_np1,
            record.delta_np2,
            record.delta_frontier,
        )
        for record in records
    )
    np2_offsets = Counter(record.np2_minus_frontier for record in records)
    source_branches = Counter(record.source_branch for record in records)

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    _write_csv(OUTPUT_DIRECTORY / "05_state_differences.csv", records)
    summary = [
        "EXPERIMENT 05: CONSECUTIVE STATE DIFFERENCES",
        f"transition_differences: {len(records)}",
        f"unique_full_signatures: {len(signatures)}",
        f"most_common_signatures: {signatures.most_common(15)}",
        f"np2_minus_frontier_common: {np2_offsets.most_common(20)}",
        f"source_branches: {dict(sorted(source_branches.items()))}",
    ]
    (OUTPUT_DIRECTORY / "05_state_differences_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
