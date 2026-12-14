import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import is_state_prime
from experiment_14_density_gap import DensityGapSelector


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_15"


@dataclass
class PredictionActionRecord:
    mode: str
    ien: int
    source: str
    prediction: int
    partner: int
    candidate_survives_pd: bool
    partner_in_pd: bool
    completes_pair: bool
    prediction_used: bool
    action_count: int
    selected_pair: str


class CausalPredictionSelector(DensityGapSelector):
    def __init__(self, limit: int, use_prediction_action: bool):
        super().__init__(limit, use_predictions=True)
        self.use_prediction_action = use_prediction_action
        self.mode = (
            "prediction_action"
            if use_prediction_action
            else "control_no_action"
        )
        self.prediction_action_records: list[PredictionActionRecord] = []
        self.causal_prediction_uses = 0

    def _prediction_candidates(self):
        np1, np2 = self._expression_pair()
        return (
            ("np2", np2),
            ("np2-2", np2 - 2),
            ("np1", np1),
            ("np1-2", np1 - 2),
        )

    def run_current_ien(self) -> bool:
        if self.use_prediction_action:
            members = set(self.pd)
            for source, prediction in self._prediction_candidates():
                partner = self.ien - prediction
                survives = is_state_prime(prediction, self.pd)
                partner_known = partner in members
                completes = survives and partner_known
                if not completes:
                    continue
                if self._known_pair() is not None:
                    break
                if prediction not in members:
                    self.pd.append(prediction)
                    self.pd.sort()
                pair = tuple(sorted((prediction, partner)))
                self.completed_pairs[self.ien] = pair
                self.pair = pair[0]
                self.causal_prediction_uses += 1
                self.prediction_action_records.append(
                    PredictionActionRecord(
                        mode=self.mode,
                        ien=self.ien,
                        source=source,
                        prediction=prediction,
                        partner=partner,
                        candidate_survives_pd=survives,
                        partner_in_pd=partner_known,
                        completes_pair=True,
                        prediction_used=True,
                        action_count=1,
                        selected_pair=repr(pair),
                    )
                )
                return True
        completed = super().run_current_ien()
        if completed:
            pair = self.completed_pairs[self.ien]
            self.prediction_action_records.append(
                PredictionActionRecord(
                    mode=self.mode,
                    ien=self.ien,
                    source="none",
                    prediction=0,
                    partner=0,
                    candidate_survives_pd=False,
                    partner_in_pd=False,
                    completes_pair=False,
                    prediction_used=False,
                    action_count=self.actions[-1].action_number,
                    selected_pair=repr(tuple(sorted(pair))),
                )
            )
        return completed


def _write(path: Path, records: list[PredictionActionRecord]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)


def _summary(selector: CausalPredictionSelector) -> list[str]:
    return [
        f"mode: {selector.mode}",
        f"completed_ien_values: {len(selector.completed_pairs)}",
        f"causal_prediction_uses: {selector.causal_prediction_uses}",
        f"action_count: "
        + str(
            sum(
                record.action_count
                for record in selector.prediction_action_records
            )
        ),
        f"stored_predictions: {len(selector.predictions)}",
        f"blocked_ien: {selector.blocked_ien}",
    ]


def main() -> None:
    limit = 100_000
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    results = {}
    summaries = []
    for use_action in (True, False):
        selector = CausalPredictionSelector(limit, use_action)
        selector.run()
        _write(
            OUTPUT_DIRECTORY
            / f"15_prediction_action_{selector.mode}.csv",
            selector.prediction_action_records,
        )
        lines = _summary(selector)
        (OUTPUT_DIRECTORY / f"15_prediction_action_{selector.mode}_summary.txt").write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )
        results[selector.mode] = selector
        summaries.append("\n".join(lines))

    causal = results["prediction_action"]
    control = results["control_no_action"]
    trace_equal = (
        causal.completed_pairs == control.completed_pairs
    )
    causal_action_total = sum(
        record.action_count
        for record in causal.prediction_action_records
    )
    control_action_total = sum(
        record.action_count
        for record in control.prediction_action_records
    )
    comparison = [
        "EXPERIMENT 15 COMPARISON",
        f"same_selected_pairs: {trace_equal}",
        f"causal_prediction_uses: {causal.causal_prediction_uses}",
        f"action_reduction: {control_action_total - causal_action_total}",
        f"causal_action_total: {causal_action_total}",
        f"control_action_total: {control_action_total}",
    ]
    (OUTPUT_DIRECTORY / "15_prediction_action_comparison.txt").write_text(
        "\n".join(comparison) + "\n", encoding="utf-8"
    )
    print("\n\n".join(summaries + ["\n".join(comparison)]))


if __name__ == "__main__":
    main()
