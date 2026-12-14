import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

from experiment_01_original_expression import en_exact, is_state_prime


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_03"


@dataclass
class PredictionRecord:
    ien: int
    source: str
    branch: str
    active_pair: int
    odd_part: int
    f: int
    f_minus_ien: int
    predicted_value: int
    frontier_before_prediction: int
    distance_ahead: int
    known_when_predicted: bool
    later_frontier_ien: Optional[int]
    later_goldbach_ien: Optional[int]
    prediction_horizon: Optional[int]


class ExpressionPredictionExperiment:
    def __init__(self, limit: int):
        self.limit = limit
        self.pd = [2]
        self.ien = 4
        self.odd_candidate = 3
        self.pair = 2
        self.predictions: list[PredictionRecord] = []
        self.pd_frontier_at_ien: dict[int, int] = {}
        self.active_pair_at_ien: dict[int, int] = {}
        self.expression_at_ien: dict[int, tuple[str, int, int]] = {}

    def _base_expression(self) -> tuple[str, int, int]:
        _en = en_exact(self.ien)
        f = self.pair * 2
        largest = max(self.pd)
        if f - _en > self.ien:
            return "BIGGER", self.ien - largest, largest
        np1 = f - _en
        return "SMALLER_OR_EQUAL", np1, self.ien - np1

    def _expression_candidates(
        self, np1: int, np2: int
    ) -> tuple[tuple[str, int], ...]:
        return (
            ("np1", np1),
            ("np2", np2),
            ("np1+2", np1 + 2),
            ("np2-2", np2 - 2),
        )

    def _advance_front(self) -> int:
        while True:
            candidate = self.odd_candidate
            self.odd_candidate += 2
            if is_state_prime(candidate, self.pd):
                self.pd.append(candidate)
                return candidate

    def _base_expression_for_ien(
        self, even: int
    ) -> tuple[str, int, int]:
        return self.expression_at_ien[even]

    def _current_pair(self) -> tuple[int, int]:
        members = set(self.pd)
        for left in self.pd:
            if left > self.ien // 2:
                break
            right = self.ien - left
            if right in members:
                return left, right
        return 0, 0

    def step(self) -> None:
        while max(self.pd) < self.ien and self.odd_candidate <= self.ien:
            self._advance_front()

        frontier = max(self.pd)
        self.pd_frontier_at_ien[self.ien] = frontier
        branch, np1, np2 = self._base_expression()
        self.active_pair_at_ien[self.ien] = self.pair
        self.expression_at_ien[self.ien] = (branch, np1, np2)
        odd_part = en_exact(self.ien)
        f = self.pair * 2

        for source, predicted in self._expression_candidates(np1, np2):
            if predicted < 2:
                continue
            if not is_state_prime(predicted, self.pd):
                continue
            self.predictions.append(
                PredictionRecord(
                    ien=self.ien,
                    source=source,
                    branch=branch,
                    active_pair=self.pair,
                    odd_part=odd_part,
                    f=f,
                    f_minus_ien=f - self.ien,
                    predicted_value=predicted,
                    frontier_before_prediction=frontier,
                    distance_ahead=predicted - frontier,
                    known_when_predicted=predicted in self.pd,
                    later_frontier_ien=None,
                    later_goldbach_ien=None,
                    prediction_horizon=None,
                )
            )

        pair = self._current_pair()
        if pair != (0, 0):
            self.pair = pair[0]
        self.ien += 2

    def run(self) -> list[PredictionRecord]:
        while self.ien <= self.limit:
            self.step()
        self._resolve_prediction_dates()
        return self.predictions

    def _resolve_prediction_dates(self) -> None:
        frontier_items = sorted(self.pd_frontier_at_ien.items())
        pd_by_limit: dict[int, tuple[int, ...]] = {}
        probe_pd = [2]
        probe_candidate = 3

        for even in range(4, self.limit + 1, 2):
            while max(probe_pd) < even:
                while True:
                    candidate = probe_candidate
                    probe_candidate += 2
                    if is_state_prime(candidate, probe_pd):
                        probe_pd.append(candidate)
                        break
            pd_by_limit[even] = tuple(probe_pd)

        for prediction in self.predictions:
            for even, frontier in frontier_items:
                if even > prediction.ien and frontier >= prediction.predicted_value:
                    prediction.later_frontier_ien = even
                    prediction.prediction_horizon = even - prediction.ien
                    break

            for even, known_pd in pd_by_limit.items():
                if even <= prediction.ien:
                    continue
                required = (
                    prediction.predicted_value <= even
                    and any(
                        left + prediction.predicted_value == even
                        for left in known_pd
                    )
                )
                if required:
                    prediction.later_goldbach_ien = even
                    break


def _write_predictions(path: Path, records: list[PredictionRecord]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)


def _write_summary(path: Path, records: list[PredictionRecord]) -> None:
    future = [record for record in records if record.distance_ahead > 0]
    backward = [record for record in records if record.distance_ahead <= 0]
    horizons = [
        record.prediction_horizon
        for record in future
        if record.prediction_horizon is not None
    ]
    by_source: dict[str, int] = {}
    for record in future:
        by_source[record.source] = by_source.get(record.source, 0) + 1

    lines = [
        "EXPERIMENT 03: EXPRESSION PREDICTION",
        f"prediction_records: {len(records)}",
        f"future_predictions: {len(future)}",
        f"known_or_backward_predictions: {len(backward)}",
        f"future_by_source: {dict(sorted(by_source.items()))}",
        "first_future_horizon: "
        + str(min(horizons) if horizons else None),
        "maximum_future_horizon: "
        + str(max(horizons) if horizons else None),
        "average_future_horizon: "
        + (
            f"{sum(horizons) / len(horizons):.2f}"
            if horizons
            else "not_available"
        ),
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    experiment = ExpressionPredictionExperiment(limit=1000)
    records = experiment.run()
    _write_predictions(OUTPUT_DIRECTORY / "03_predictions.csv", records)
    _write_summary(OUTPUT_DIRECTORY / "03_prediction_summary.txt", records)
    print(f"Recorded prediction experiment in {OUTPUT_DIRECTORY}")


if __name__ == "__main__":
    main()
