import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_13_frontier_bound import FrontierBoundSelector


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_14"


@dataclass
class DensityGapSequence:
    mode: str
    ien: int
    peak_before: int
    dense_frontier_before: int
    density_gap_before: int
    actions_required: int
    candidates_tested: int
    primes_backfilled: int
    dense_frontier_after: int
    pair_prime: int
    pair_prime_was_backfill: bool
    prediction_hit: bool
    gap_closed: bool


class DensityGapSelector(FrontierBoundSelector):
    def __init__(self, limit: int, use_predictions: bool):
        super().__init__(limit)
        self.use_predictions = use_predictions
        self.mode = "predictions_enabled" if use_predictions else "predictions_disabled"
        self.density_sequences: list[DensityGapSequence] = []
        self._dense_frontier_before = 1

    def _future_prediction(self):
        if not self.use_predictions:
            return None
        return super()._future_prediction()

    def run_current_ien(self) -> bool:
        self._dense_frontier_before = max(1, self.odd_candidate - 2)
        completed = super().run_current_ien()
        if completed and self.actions[-1].ien == self.ien:
            pair = self.completed_pairs[self.ien]
            pair_prime = max(pair)
            was_backfill = (
                pair_prime > self._dense_frontier_before
                and pair_prime < self._frontier_start
            )
            sequence = self.frontier_sequences[-1]
            self.density_sequences.append(
                DensityGapSequence(
                    mode=self.mode,
                    ien=self.ien,
                    peak_before=self._frontier_start,
                    dense_frontier_before=self._dense_frontier_before,
                    density_gap_before=(
                        self._frontier_start - self._dense_frontier_before
                    ),
                    actions_required=sequence.actions_required,
                    candidates_tested=sequence.candidates_tested,
                    primes_backfilled=sequence.primes_admitted,
                    dense_frontier_after=max(1, self.odd_candidate - 2),
                    pair_prime=pair_prime,
                    pair_prime_was_backfill=was_backfill,
                    prediction_hit=sequence.prediction_matched,
                    gap_closed=(
                        max(1, self.odd_candidate - 2) >= self._frontier_start
                    ),
                )
            )
        return completed


def _write(path: Path, records: list[DensityGapSequence]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)


def _summarize(
    selector: DensityGapSelector,
) -> list[str]:
    records = selector.density_sequences
    extended = [record for record in records if record.actions_required > 1]
    backfilled_pairs = [
        record for record in records if record.pair_prime_was_backfill
    ]
    worst_actions = max(
        extended, key=lambda record: record.actions_required
    )
    worst_gap = max(records, key=lambda record: record.density_gap_before)
    return [
        f"mode: {selector.mode}",
        f"completed_ien_values: {len(records)}",
        f"multi_action_sequences: {len(extended)}",
        f"prediction_hits: {sum(record.prediction_hit for record in records)}",
        f"pair_uses_backfill_prime: {len(backfilled_pairs)}",
        f"maximum_actions: {worst_actions.actions_required}",
        f"maximum_actions_ien: {worst_actions.ien}",
        f"maximum_candidates_tested: "
        + str(max(record.candidates_tested for record in records)),
        f"maximum_density_gap: {worst_gap.density_gap_before}",
        f"maximum_density_gap_ien: {worst_gap.ien}",
        f"last_density_gap: {records[-1].density_gap_before}",
        f"blocked_ien: {selector.blocked_ien}",
    ]


def main() -> None:
    limit = 100_000
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    summaries = []
    results = {}
    for enabled in (True, False):
        selector = DensityGapSelector(limit, enabled)
        selector.run()
        _write(
            OUTPUT_DIRECTORY / f"14_density_gap_{selector.mode}.csv",
            selector.density_sequences,
        )
        lines = _summarize(selector)
        (OUTPUT_DIRECTORY / f"14_density_gap_{selector.mode}_summary.txt").write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )
        results[selector.mode] = selector.density_sequences
        summaries.append("\n".join(lines))

    enabled = results["predictions_enabled"]
    disabled = results["predictions_disabled"]
    same_pair_trace = all(
        left.ien == right.ien
        and left.pair_prime == right.pair_prime
        and left.actions_required == right.actions_required
        for left, right in zip(enabled, disabled)
    )
    comparison = [
        "EXPERIMENT 14 COMPARISON",
        f"identical_action_and_pair_trace: {same_pair_trace}",
        f"enabled_action_total: {sum(r.actions_required for r in enabled)}",
        f"disabled_action_total: {sum(r.actions_required for r in disabled)}",
    ]
    (OUTPUT_DIRECTORY / "14_density_gap_comparison.txt").write_text(
        "\n".join(comparison) + "\n", encoding="utf-8"
    )
    print("\n\n".join(summaries + ["\n".join(comparison)]))


if __name__ == "__main__":
    main()
