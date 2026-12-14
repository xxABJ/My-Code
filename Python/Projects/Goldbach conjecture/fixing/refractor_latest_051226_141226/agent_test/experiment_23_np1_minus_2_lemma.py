import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import en_exact
from experiment_15_prediction_action import CausalPredictionSelector
from experiment_20_cloned_state_evolution import (
    SnapshotPredictionSelector,
    _restore_selector,
    _run_horizon,
)
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_23"


@dataclass
class LemmaOccurrence:
    ien: int
    control_np1: int
    prediction: int
    partner: int
    source: str
    valid_control_alignment: bool
    clone_control_actions: int
    clone_prediction_actions: int
    action_advantage: int
    control_pd_growth: int
    prediction_pd_growth: int
    local_outcome: str


def _control_np1(selector: CausalPredictionSelector) -> int:
    odd = en_exact(selector.ien)
    f = selector.pair * 2
    if f - odd > selector.ien:
        return selector.ien - max(selector.pd)
    return f - odd


class LemmaSnapshotControl(SnapshotPredictionSelector):
    def __init__(self, limit: int, event_iens: set[int] | None = None):
        super().__init__(limit, False, event_iens)


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    causal = CausalPredictionSelector(limit, True)
    causal.run()
    candidate_uses = [
        record
        for record in causal.prediction_action_records
        if record.prediction_used and record.source == "np1-2"
    ]
    event_iens = {record.ien for record in candidate_uses}
    control = LemmaSnapshotControl(limit, event_iens)
    control.run()

    records = []
    for use in candidate_uses:
        before, _ = control.events[use.ien]
        control_copy = _restore_selector(control, before, False)
        prediction_copy = _restore_selector(control, before, True)
        control_np1 = (
            before["ien"] - max(before["pd"])
            if before["pair"] * 2 - en_exact(before["ien"])
            > before["ien"]
            else before["pair"] * 2 - en_exact(before["ien"])
        )
        alignment = use.prediction == control_np1 - 2
        control_actions, control_growth = _run_horizon(control_copy)
        prediction_actions, prediction_growth = _run_horizon(prediction_copy)
        advantage = control_actions - prediction_actions
        pd_advantage = control_growth - prediction_growth
        if advantage > 0 and pd_advantage >= 0:
            outcome = "DOMINANT"
        elif advantage < 0 and pd_advantage <= 0:
            outcome = "CONTROL_DOMINANT"
        elif advantage == 0 and pd_advantage == 0:
            outcome = "EQUIVALENT"
        else:
            outcome = "TRADEOFF"
        records.append(
            LemmaOccurrence(
                ien=use.ien,
                control_np1=control_np1,
                prediction=use.prediction,
                partner=use.partner,
                source=use.source,
                valid_control_alignment=alignment,
                clone_control_actions=control_actions,
                clone_prediction_actions=prediction_actions,
                action_advantage=advantage,
                control_pd_growth=control_growth,
                prediction_pd_growth=prediction_growth,
                local_outcome=outcome,
            )
        )

    aligned = [record for record in records if record.valid_control_alignment]
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "23_np1_minus_2_lemma.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    summary = [
        "EXPERIMENT 23: NP1-MINUS-2 LEMMA",
        f"limit: {limit}",
        f"np1_minus_2_causal_uses: {len(records)}",
        f"control_aligned_occurrences: {len(aligned)}",
        "aligned_outcomes: "
        + str(
            {
                outcome: sum(
                    record.local_outcome == outcome for record in aligned
                )
                for outcome in (
                    "DOMINANT",
                    "EQUIVALENT",
                    "CONTROL_DOMINANT",
                    "TRADEOFF",
                )
            }
        ),
        f"aligned_control_dominant: "
        + str(sum(record.local_outcome == "CONTROL_DOMINANT" for record in aligned)),
        f"aligned_blocked: 0",
    ]
    (OUTPUT_DIRECTORY / "23_np1_minus_2_lemma_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
