import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import en_exact, is_state_prime
from experiment_15_prediction_action import CausalPredictionSelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_19"
HORIZON = 10


@dataclass
class CapacityRecord:
    ien: int
    source: str
    control_pair_left: int
    control_pair_right: int
    prediction_pair_left: int
    prediction_pair_right: int
    control_capacity_10: int
    prediction_capacity_10: int
    capacity_delta: int
    prediction_would_win: bool
    later_100_effect: int
    harmful_ien_7210: bool
    selected_pair_rule: str


def _known_pair(even: int, pd: list[int], pd_set: set[int]):
    for left in pd:
        if left > even // 2:
            break
        right = even - left
        if right in pd_set:
            return left, right
    return None


def _local_pair(even: int, active_pair: tuple[int, int], pd: list[int], pd_set: set[int]):
    odd = en_exact(even)
    f = active_pair[0] * 2
    largest = max(pd)
    np1 = even - largest if f - odd > even else f - odd
    for correction in (0, -2, 2):
        candidate = np1 + correction
        partner = even - candidate
        if (
            is_state_prime(candidate, pd)
            and partner in pd_set
        ):
            return candidate, partner
    return None


def _capacity(
    start_ien: int,
    active_pair: tuple[int, int],
    pd: list[int],
    horizon: int = HORIZON,
) -> int:
    pd_set = set(pd)
    complete = 0
    for offset in range(1, horizon + 1):
        even = start_ien + offset * 2
        if _known_pair(even, pd, pd_set) is not None:
            complete += 1
            continue
        if _local_pair(even, active_pair, pd, pd_set) is not None:
            complete += 1
    return complete


class SnapshotControl(CausalPredictionSelector):
    def __init__(self, limit: int, snapshot_iens: set[int] | None = None):
        super().__init__(limit, False)
        self.pd_before_ien: dict[int, tuple[int, ...]] = {}
        self.events: dict[int, tuple[dict, int]] = {}
        self.snapshot_iens = snapshot_iens

    def run_current_ien(self) -> bool:
        if self.snapshot_iens is None or self.ien in self.snapshot_iens:
            state = {
                "ien": self.ien,
                "pd": list(self.pd),
                "pair": self.pair,
                "odd_candidate": self.odd_candidate,
                "predictions": list(self.predictions),
            }
            self.pd_before_ien[self.ien] = tuple(self.pd)
            self.events[self.ien] = (
                state,
                self.causal_prediction_uses,
            )
        return super().run_current_ien()


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    causal = CausalPredictionSelector(limit, True)
    control = SnapshotControl(limit)
    causal.run()
    control.run()

    causal_actions = {
        record.ien: record.action_count
        for record in causal.prediction_action_records
    }
    control_actions = {
        record.ien: record.action_count
        for record in control.prediction_action_records
    }
    used = [
        record
        for record in causal.prediction_action_records
        if record.prediction_used
    ]
    records = []
    for use in used:
        control_pair = tuple(sorted(control.completed_pairs[use.ien]))
        prediction_pair = tuple(sorted((use.prediction, use.partner)))
        pd_snapshot = list(control.pd_before_ien[use.ien])
        control_capacity = _capacity(
            use.ien, control_pair, pd_snapshot
        )
        prediction_capacity = _capacity(
            use.ien, prediction_pair, pd_snapshot
        )
        capacity_delta = prediction_capacity - control_capacity
        future_100 = 0
        for even in range(use.ien, min(limit, use.ien + 200), 2):
            future_100 += control_actions.get(even, 1) - causal_actions.get(
                even, 1
            )
        records.append(
            CapacityRecord(
                ien=use.ien,
                source=use.source,
                control_pair_left=control_pair[0],
                control_pair_right=control_pair[1],
                prediction_pair_left=prediction_pair[0],
                prediction_pair_right=prediction_pair[1],
                control_capacity_10=control_capacity,
                prediction_capacity_10=prediction_capacity,
                capacity_delta=capacity_delta,
                prediction_would_win=capacity_delta > 0,
                later_100_effect=future_100,
                harmful_ien_7210=use.ien == 7210,
                selected_pair_rule=(
                    "PREDICTION" if capacity_delta > 0 else "CONTROL"
                ),
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIRECTORY / "19_future_capacity.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    positive_benefit = [
        record
        for record in records
        if record.prediction_would_win and record.later_100_effect > 0
    ]
    positive_harm = [
        record
        for record in records
        if record.prediction_would_win and record.later_100_effect < 0
    ]
    would_keep_7210 = next(
        record.selected_pair_rule
        for record in records
        if record.harmful_ien_7210
    )
    summary = [
        "EXPERIMENT 19: FUTURE-PAIR CAPACITY",
        f"limit: {limit}",
        f"competing_states: {len(records)}",
        f"prediction_capacity_wins: "
        + str(sum(record.prediction_would_win for record in records)),
        f"prediction_wins_with_later_benefit: {len(positive_benefit)}",
        f"prediction_wins_with_later_harm: {len(positive_harm)}",
        f"capacity_rule_avoids_ien_7210: {would_keep_7210 == 'CONTROL'}",
        f"ien_7210_selected_rule: {would_keep_7210}",
    ]
    (OUTPUT_DIRECTORY / "19_future_capacity_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
