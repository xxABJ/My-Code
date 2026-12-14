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


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_25"


@dataclass
class ExpressionMembershipRecord:
    ien: int
    source: str
    prediction: int
    partner: int
    control_np1: int
    control_np2: int
    control_output_membership: str
    is_control_output: bool
    clone_control_actions: int
    clone_prediction_actions: int
    action_advantage: int
    control_pd_growth: int
    prediction_pd_growth: int
    local_outcome: str


def _output_memberships(prediction: int, np1: int, np2: int) -> list[str]:
    outputs = (
        ("np1", np1),
        ("np1_minus_2", np1 - 2),
        ("np1_plus_2", np1 + 2),
        ("np2", np2),
        ("np2_minus_2", np2 - 2),
        ("np2_plus_2", np2 + 2),
    )
    return [name for name, value in outputs if prediction == value]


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
        memberships = _output_memberships(use.prediction, np1, np2)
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
            ExpressionMembershipRecord(
                ien=use.ien,
                source=use.source,
                prediction=use.prediction,
                partner=use.partner,
                control_np1=np1,
                control_np2=np2,
                control_output_membership="+".join(memberships)
                if memberships
                else "none",
                is_control_output=bool(memberships),
                clone_control_actions=control_actions,
                clone_prediction_actions=prediction_actions,
                action_advantage=action_advantage,
                control_pd_growth=control_growth,
                prediction_pd_growth=prediction_growth,
                local_outcome=outcome,
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "25_control_expression_membership.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    member = [record for record in records if record.is_control_output]
    foreign = [record for record in records if not record.is_control_output]

    def counts(rows):
        return {
            outcome: sum(record.local_outcome == outcome for record in rows)
            for outcome in (
                "DOMINANT",
                "EQUIVALENT",
                "CONTROL_DOMINANT",
                "TRADEOFF",
            )
        }

    summary = [
        "EXPERIMENT 25: CONTROL EXPRESSION MEMBERSHIP",
        f"limit: {limit}",
        f"causal_uses: {len(records)}",
        f"control_output_members: {len(member)}",
        f"foreign_predictions: {len(foreign)}",
        f"member_outcomes: {counts(member)}",
        f"foreign_outcomes: {counts(foreign)}",
        f"member_action_advantage: "
        + str(sum(record.action_advantage for record in member)),
        f"foreign_action_advantage: "
        + str(sum(record.action_advantage for record in foreign)),
    ]
    (OUTPUT_DIRECTORY / "25_control_expression_membership_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
