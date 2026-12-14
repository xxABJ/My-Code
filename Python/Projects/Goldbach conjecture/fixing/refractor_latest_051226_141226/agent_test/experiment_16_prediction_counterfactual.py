import csv
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_15_prediction_action import CausalPredictionSelector


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_16"


@dataclass
class CounterfactualRecord:
    ien: int
    source: str
    causal_prediction: int
    causal_partner: int
    causal_actions: int
    control_actions: int
    actions_saved: int
    control_blocks: str
    control_pair: str
    classification: str
    future_net_effect_to_next_used_prediction: int


def _classify(
    control_blocks: list[str], actions_saved: int
) -> str:
    if "FRONTIER_ADVANCE" in control_blocks:
        return (
            "PREVENTED_BACKFILL"
            if actions_saved > 0
            else "REPLACED_BACKFILL_WITH_EQUAL_WORK"
        )
    if "LOCAL_REPAIR" in control_blocks:
        return (
            "REPLACED_LOCAL_REPAIR"
            if actions_saved >= 0
            else "INCREASED_WORK_OVER_LOCAL_REPAIR"
        )
    if "CURRENT_PAIR" in control_blocks:
        return "REPLACED_CURRENT_PAIR"
    return "UNKNOWN"


def main() -> None:
    limit = 100_000
    causal = CausalPredictionSelector(limit, True)
    control = CausalPredictionSelector(limit, False)
    causal.run()
    control.run()

    control_actions_by_ien: dict[int, list[str]] = {}
    control_action_counts: dict[int, int] = {}
    for action in control.actions:
        control_actions_by_ien.setdefault(action.ien, []).append(
            action.selected_block
        )
        control_action_counts[action.ien] = max(
            control_action_counts.get(action.ien, 0),
            action.action_number,
        )

    used = [
        record
        for record in causal.prediction_action_records
        if record.prediction_used
    ]
    records = []
    running_control_total = 0
    running_causal_total = 0
    for index, use in enumerate(used):
        control_blocks = control_actions_by_ien.get(use.ien, [])
        control_actions = control_action_counts.get(use.ien, 1)
        actions_saved = control_actions - use.action_count
        classification = _classify(control_blocks, actions_saved)
        next_ien = used[index + 1].ien if index + 1 < len(used) else limit + 2
        control_interval = sum(
            control_action_counts.get(even, 1)
            for even in range(use.ien, next_ien, 2)
        )
        causal_interval = sum(
            record.action_count
            for record in causal.prediction_action_records
            if use.ien <= record.ien < next_ien
        )
        future_effect = control_interval - causal_interval
        running_control_total += control_interval
        running_causal_total += causal_interval
        control_pair = control.completed_pairs.get(use.ien, (0, 0))
        records.append(
            CounterfactualRecord(
                ien=use.ien,
                source=use.source,
                causal_prediction=use.prediction,
                causal_partner=use.partner,
                causal_actions=use.action_count,
                control_actions=control_actions,
                actions_saved=actions_saved,
                control_blocks=">".join(control_blocks),
                control_pair=repr(tuple(sorted(control_pair))),
                classification=classification,
                future_net_effect_to_next_used_prediction=future_effect,
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIRECTORY / "16_prediction_counterfactual.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    classifications = Counter(record.classification for record in records)
    source_classifications = Counter(
        (record.source, record.classification) for record in records
    )
    exact_savings = sum(
        record.actions_saved for record in records
    )
    future_positive = sum(
        record.future_net_effect_to_next_used_prediction > 0
        for record in records
    )
    future_negative = sum(
        record.future_net_effect_to_next_used_prediction < 0
        for record in records
    )
    summary = [
        "EXPERIMENT 16: PREDICTION COUNTERFACTUAL",
        f"prediction_uses: {len(records)}",
        f"classifications: {dict(sorted(classifications.items()))}",
        f"source_classifications: {source_classifications.most_common()}",
        f"immediate_actions_saved: {exact_savings}",
        f"positive_future_intervals: {future_positive}",
        f"negative_future_intervals: {future_negative}",
        f"total_control_interval_actions: {running_control_total}",
        f"total_causal_interval_actions: {running_causal_total}",
        f"net_interval_reduction: {running_control_total - running_causal_total}",
    ]
    (OUTPUT_DIRECTORY / "16_prediction_counterfactual_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
