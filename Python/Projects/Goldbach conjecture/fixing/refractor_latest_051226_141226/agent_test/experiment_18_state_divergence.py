import csv
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_15_prediction_action import CausalPredictionSelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_18"
HORIZONS = (10, 25, 100)


@dataclass
class DivergenceRecord:
    ien: int
    source: str
    causal_prediction: int
    causal_partner: int
    control_pair_left: int
    control_pair_right: int
    active_pair_delta: int
    control_action_now: int
    causal_action_now: int
    immediate_effect: int
    effect_10_ien: int
    effect_25_ien: int
    effect_100_ien: int
    pd_size_delta_at_event: int
    classification: str


def _action_by_ien(selector: CausalPredictionSelector):
    return {
        record.ien: record.action_count
        for record in selector.prediction_action_records
    }


def _classify(effect_10: int, effect_25: int, effect_100: int) -> str:
    effects = (effect_10, effect_25, effect_100)
    if all(effect > 0 for effect in effects):
        return "CONSISTENTLY_BENEFICIAL"
    if all(effect < 0 for effect in effects):
        return "CONSISTENTLY_HARMFUL"
    if effect_100 > 0 and effect_10 <= 0:
        return "LATE_BENEFIT"
    if effect_100 < 0 and effect_10 >= 0:
        return "LATE_COST"
    if all(effect == 0 for effect in effects):
        return "NEUTRAL"
    return "MIXED"


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    causal = CausalPredictionSelector(limit, True)
    control = CausalPredictionSelector(limit, False)
    causal.run()
    control.run()

    causal_actions = _action_by_ien(causal)
    control_actions = _action_by_ien(control)
    causal_uses = [
        record
        for record in causal.prediction_action_records
        if record.prediction_used
    ]
    records = []
    for use in causal_uses:
        control_pair = control.completed_pairs[use.ien]
        active_delta = min(use.prediction, use.partner) - min(control_pair)

        def effect(horizon):
            end = min(limit, use.ien + horizon * 2)
            return sum(
                control_actions.get(even, 1) - causal_actions.get(even, 1)
                for even in range(use.ien, end, 2)
            )

        effect_10 = effect(10)
        effect_25 = effect(25)
        effect_100 = effect(100)
        causal_pd_before_event = sum(
            value <= max(use.prediction, use.partner)
            for value in causal.pd
        )
        control_pd_before_event = sum(
            value <= max(control_pair)
            for value in control.pd
        )
        records.append(
            DivergenceRecord(
                ien=use.ien,
                source=use.source,
                causal_prediction=use.prediction,
                causal_partner=use.partner,
                control_pair_left=control_pair[0],
                control_pair_right=control_pair[1],
                active_pair_delta=active_delta,
                control_action_now=control_actions[use.ien],
                causal_action_now=use.action_count,
                immediate_effect=(
                    control_actions[use.ien] - use.action_count
                ),
                effect_10_ien=effect_10,
                effect_25_ien=effect_25,
                effect_100_ien=effect_100,
                pd_size_delta_at_event=(
                    causal_pd_before_event - control_pd_before_event
                ),
                classification=_classify(
                    effect_10, effect_25, effect_100
                ),
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIRECTORY / "18_state_divergence.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    classifications = Counter(record.classification for record in records)
    source_classifications = Counter(
        (record.source, record.classification) for record in records
    )
    summary = [
        "EXPERIMENT 18: STATE DIVERGENCE AFTER CAUSAL PREDICTION",
        f"limit: {limit}",
        f"causal_uses: {len(records)}",
        f"classifications: {dict(sorted(classifications.items()))}",
        f"source_classifications: {source_classifications.most_common()}",
        f"positive_10_ien: {sum(record.effect_10_ien > 0 for record in records)}",
        f"negative_10_ien: {sum(record.effect_10_ien < 0 for record in records)}",
        f"positive_25_ien: {sum(record.effect_25_ien > 0 for record in records)}",
        f"negative_25_ien: {sum(record.effect_25_ien < 0 for record in records)}",
        f"positive_100_ien: {sum(record.effect_100_ien > 0 for record in records)}",
        f"negative_100_ien: {sum(record.effect_100_ien < 0 for record in records)}",
    ]
    (OUTPUT_DIRECTORY / "18_state_divergence_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
