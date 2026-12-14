import copy
import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_15_prediction_action import CausalPredictionSelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_20"
HORIZON_IENS = 100


@dataclass
class CloneEvolutionRecord:
    source_ien: int
    source: str
    causal_prediction: int
    causal_partner: int
    control_pair: str
    control_actions_100: int
    causal_actions_100: int
    action_advantage: int
    control_pd_growth: int
    causal_pd_growth: int
    pd_growth_delta: int
    control_final_pair: int
    causal_final_pair: int
    active_pair_delta_at_end: int
    control_blocked: bool
    causal_blocked: bool
    dominant_class: str


class SnapshotPredictionSelector(CausalPredictionSelector):
    def __init__(
        self,
        limit: int,
        use_prediction_action: bool,
        snapshot_iens: set[int] | None = None,
    ):
        super().__init__(limit, use_prediction_action)
        self.events: dict[int, tuple[object, object]] = {}
        self.snapshot_iens = snapshot_iens

    def run_current_ien(self) -> bool:
        before = None
        if self.snapshot_iens is None or self.ien in self.snapshot_iens:
            before = copy.deepcopy(
                {
                    "ien": self.ien,
                    "pd": self.pd,
                    "pair": self.pair,
                    "odd_candidate": self.odd_candidate,
                    "predictions": self.predictions,
                }
            )
        completed = super().run_current_ien()
        if before is not None:
            self.events[self.ien] = (before, self.causal_prediction_uses)
        return completed


def _restore_selector(
    selector: SnapshotPredictionSelector,
    state: dict,
    use_prediction_action: bool,
) -> SnapshotPredictionSelector:
    clone = SnapshotPredictionSelector(
        min(
            selector.limit,
            state["ien"] + HORIZON_IENS * 2,
        ),
        use_prediction_action,
    )
    clone.ien = state["ien"]
    clone.pd = list(state["pd"])
    clone.pair = state["pair"]
    clone.odd_candidate = state["odd_candidate"]
    clone.predictions = list(state["predictions"])
    clone.actions = []
    clone.prediction_action_records = []
    clone.causal_prediction_uses = 0
    clone.blocked_ien = None
    return clone


def _run_horizon(clone: SnapshotPredictionSelector) -> tuple[int, int]:
    start_action_count = len(clone.actions)
    start_pd_count = len(clone.pd)
    target = min(
        clone.limit, clone.ien + HORIZON_IENS * 2
    )
    while clone.ien < target and clone.blocked_ien is None:
        if not clone.run_current_ien():
            break
        clone.ien += 2
    return (
        sum(
            record.action_count
            for record in clone.prediction_action_records
        ),
        len(clone.pd) - start_pd_count,
    )


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    causal = SnapshotPredictionSelector(limit, True, set())
    causal.run()
    causal_iens = {
        record.ien
        for record in causal.prediction_action_records
        if record.prediction_used
    }
    control = SnapshotPredictionSelector(limit, False, causal_iens)
    control.run()

    uses = [
        record
        for record in causal.prediction_action_records
        if record.prediction_used
    ]
    records = []
    for use in uses:
        before, _ = control.events[use.ien]
        control_clone = _restore_selector(control, before, False)
        causal_clone = _restore_selector(control, before, True)
        control_actions, control_growth = _run_horizon(control_clone)
        causal_actions, causal_growth = _run_horizon(causal_clone)
        advantage = control_actions - causal_actions
        pd_delta = control_growth - causal_growth
        if advantage > 0 and pd_delta >= 0:
            dominant = "CAUSAL_DOMINANT"
        elif advantage < 0 and pd_delta <= 0:
            dominant = "CONTROL_DOMINANT"
        elif advantage == 0 and pd_delta == 0:
            dominant = "EQUIVALENT"
        else:
            dominant = "TRADEOFF"
        records.append(
            CloneEvolutionRecord(
                source_ien=use.ien,
                source=use.source,
                causal_prediction=use.prediction,
                causal_partner=use.partner,
                control_pair=repr(
                    tuple(sorted(control.completed_pairs[use.ien]))
                ),
                control_actions_100=control_actions,
                causal_actions_100=causal_actions,
                action_advantage=advantage,
                control_pd_growth=control_growth,
                causal_pd_growth=causal_growth,
                pd_growth_delta=pd_delta,
                control_final_pair=control_clone.pair,
                causal_final_pair=causal_clone.pair,
                active_pair_delta_at_end=(
                    causal_clone.pair - control_clone.pair
                ),
                control_blocked=control_clone.blocked_ien is not None,
                causal_blocked=causal_clone.blocked_ien is not None,
                dominant_class=dominant,
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIRECTORY / "20_cloned_state_evolution.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    summary = [
        "EXPERIMENT 20: CLONED STATE EVOLUTION",
        f"limit: {limit}",
        f"horizon_iens: {HORIZON_IENS}",
        f"states_tested: {len(records)}",
        f"causal_dominant: "
        + str(sum(r.dominant_class == "CAUSAL_DOMINANT" for r in records)),
        f"control_dominant: "
        + str(sum(r.dominant_class == "CONTROL_DOMINANT" for r in records)),
        f"equivalent: "
        + str(sum(r.dominant_class == "EQUIVALENT" for r in records)),
        f"tradeoff: "
        + str(sum(r.dominant_class == "TRADEOFF" for r in records)),
        f"total_action_advantage: "
        + str(sum(record.action_advantage for record in records)),
        f"blocked_clones: "
        + str(
            sum(
                record.control_blocked or record.causal_blocked
                for record in records
            )
        ),
    ]
    (OUTPUT_DIRECTORY / "20_cloned_state_evolution_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
