import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_03_expression_prediction import (
    ExpressionPredictionExperiment,
)
OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_04"


@dataclass
class PredictionLawRecord:
    ien: int
    source: str
    branch: str
    active_pair: int
    odd_part: int
    f: int
    f_minus_ien: int
    frontier: int
    predicted_value: int
    distance_ahead: int
    next_prime: int
    next_prime_gap: int
    residual_after_gap: int
    distance_equals_gap: bool
    prediction_horizon: int


def next_frontier_prime(frontier: int, pd: list[int]) -> int:
    candidate = frontier + 2 if frontier > 2 else 3
    while True:
        if all(candidate % prime for prime in pd if prime * prime <= candidate):
            return candidate
        candidate += 2


def main() -> None:
    experiment = ExpressionPredictionExperiment(limit=1000)
    predictions = experiment.run()

    records: list[PredictionLawRecord] = []
    pd = [2]
    candidate = 3
    while candidate < 1200:
        if all(candidate % prime for prime in pd if prime * prime <= candidate):
            pd.append(candidate)
        candidate += 2

    for prediction in predictions:
        if prediction.distance_ahead <= 0:
            continue
        frontier = prediction.frontier_before_prediction
        next_prime = next_frontier_prime(frontier, pd)
        next_gap = next_prime - frontier
        residual = prediction.distance_ahead - next_gap
        records.append(
            PredictionLawRecord(
                ien=prediction.ien,
                source=prediction.source,
                branch=prediction.branch,
                active_pair=prediction.active_pair,
                odd_part=prediction.odd_part,
                f=prediction.f,
                f_minus_ien=prediction.f_minus_ien,
                frontier=frontier,
                predicted_value=prediction.predicted_value,
                distance_ahead=prediction.distance_ahead,
                next_prime=next_prime,
                next_prime_gap=next_gap,
                residual_after_gap=residual,
                distance_equals_gap=residual == 0,
                prediction_horizon=prediction.prediction_horizon or 0,
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    csv_path = OUTPUT_DIRECTORY / "04_prediction_law.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    equals_gap = sum(record.distance_equals_gap for record in records)
    by_branch: dict[str, int] = {}
    by_source: dict[str, int] = {}
    residuals: dict[int, int] = {}
    for record in records:
        by_branch[record.branch] = by_branch.get(record.branch, 0) + 1
        by_source[record.source] = by_source.get(record.source, 0) + 1
        residuals[record.residual_after_gap] = (
            residuals.get(record.residual_after_gap, 0) + 1
        )
    common_residuals = sorted(
        residuals.items(), key=lambda item: (-item[1], item[0])
    )[:10]
    summary = [
        "EXPERIMENT 04: PREDICTION LAW",
        f"future_predictions: {len(records)}",
        f"distance_equals_next_gap: {equals_gap}",
        f"distance_equals_next_gap_fraction: {equals_gap / len(records):.4f}",
        f"future_by_branch: {dict(sorted(by_branch.items()))}",
        f"future_by_source: {dict(sorted(by_source.items()))}",
        f"common_residuals: {common_residuals}",
    ]
    (OUTPUT_DIRECTORY / "04_prediction_law_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
