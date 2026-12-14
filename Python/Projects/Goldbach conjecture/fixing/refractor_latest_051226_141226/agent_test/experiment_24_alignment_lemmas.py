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


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_24"


@dataclass
class AlignmentLemmaRecord:
    ien: int
    source: str
    alignment_family: str
    control_np1: int
    control_np2: int
    prediction: int
    partner: int
    aligned: bool
    clone_control_actions: int
    clone_prediction_actions: int
    action_advantage: int
    control_pd_growth: int
    prediction_pd_growth: int
    local_outcome: str


def _alignment_family(source: str, prediction: int, np1: int, np2: int):
    matches = []
    for family, expected in (
        ("np1", np1),
        ("np1_minus_2", np1 - 2),
        ("np2", np2),
        ("np2_minus_2", np2 - 2),
    ):
        if prediction == expected:
            matches.append(family)
    return matches[0] if matches else "none"


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    causal = CausalPredictionSelector(limit, True)
    causal.run()
    uses = [
        record
        for record in causal.prediction_action_records
        if record.prediction_used
    ]
    event_iens = {record.ien for record in uses}
    control = SnapshotPredictionSelector(limit, False, event_iens)
    control.run()

    records = []
    for use in uses:
        before, _ = control.events[use.ien]
        odd = en_exact(use.ien)
        f = before["pair"] * 2
        np1 = (
            use.ien - max(before["pd"])
            if f - odd > use.ien
            else f - odd
        )
        np2 = use.ien - np1
        family = _alignment_family(
            use.source, use.prediction, np1, np2
        )
        control_clone = _restore_selector(control, before, False)
        prediction_clone = _restore_selector(control, before, True)
        control_actions, control_growth = _run_horizon(control_clone)
        prediction_actions, prediction_growth = _run_horizon(
            prediction_clone
        )
        action_advantage = control_actions - prediction_actions
        pd_advantage = control_growth - prediction_growth
        if action_advantage > 0 and pd_advantage >= 0:
            outcome = "DOMINANT"
        elif action_advantage < 0 and pd_advantage <= 0:
            outcome = "CONTROL_DOMINANT"
        elif action_advantage == 0 and pd_advantage == 0:
            outcome = "EQUIVALENT"
        else:
            outcome = "TRADEOFF"
        records.append(
            AlignmentLemmaRecord(
                ien=use.ien,
                source=use.source,
                alignment_family=family,
                control_np1=np1,
                control_np2=np2,
                prediction=use.prediction,
                partner=use.partner,
                aligned=family != "none",
                clone_control_actions=control_actions,
                clone_prediction_actions=prediction_actions,
                action_advantage=action_advantage,
                control_pd_growth=control_growth,
                prediction_pd_growth=prediction_growth,
                local_outcome=outcome,
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "24_alignment_lemmas.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    families = ("np1", "np1_minus_2", "np2", "np2_minus_2")
    family_summary = {}
    for family in families:
        rows = [
            record
            for record in records
            if record.alignment_family == family
        ]
        family_summary[family] = {
            "occurrences": len(rows),
            "dominant": sum(
                record.local_outcome == "DOMINANT" for record in rows
            ),
            "equivalent": sum(
                record.local_outcome == "EQUIVALENT" for record in rows
            ),
            "control_dominant": sum(
                record.local_outcome == "CONTROL_DOMINANT"
                for record in rows
            ),
            "tradeoff": sum(
                record.local_outcome == "TRADEOFF" for record in rows
            ),
            "action_advantage": sum(
                record.action_advantage for record in rows
            ),
        }
    summary = [
        "EXPERIMENT 24: ALIGNMENT LEMMAS",
        f"limit: {limit}",
        f"causal_uses: {len(records)}",
        f"aligned_uses: {sum(record.aligned for record in records)}",
        f"unaligned_uses: {sum(not record.aligned for record in records)}",
        f"family_summary: {family_summary}",
    ]
    (OUTPUT_DIRECTORY / "24_alignment_lemmas_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
