import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import is_state_prime
from experiment_26_expression_priority import PrioritySelector
from experiment_29_frontier_sqrt_projection import projection_candidates
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_31"


@dataclass
class ProjectionSelectorSummary:
    mode: str
    completed_iens: int
    blocked_ien: int
    actions: int
    expression_actions: int
    projection_actions: int
    pd_values: int
    fallback_occurrences: int


class SixPointProjectionSelector(PrioritySelector):
    def __init__(self, limit: int, use_projection: bool):
        super().__init__(limit, "expression_first")
        self.use_projection = use_projection
        self.projection_actions = 0
        self.fallback_occurrences = 0

    def _try_projection(self):
        if not self.use_projection:
            return False
        base = projection_candidates(
            self.ien, self.odd_candidate - 2, self.pair, self.pd
        )
        members = set(self.pd)
        for source, q, complement in (
            item
            for name, base_q, base_complement in base
            for item in (
                (name + "-2", base_q - 2, base_complement + 2),
                (name, base_q, base_complement),
                (name + "+2", base_q + 2, base_complement - 2),
            )
        ):
            if (
                is_state_prime(q, self.pd)
                and complement in members
            ):
                if q not in members:
                    self.pd.append(q)
                    self.pd.sort()
                self.completed_pairs[self.ien] = tuple(
                    sorted((q, complement))
                )
                self.pair = min(q, complement)
                self.projection_actions += 1
                return True
        return False

    def run_current_ien(self) -> bool:
        if self._known_pair() is not None:
            return super().run_current_ien()
        if self._try_projection():
            return True
        self.fallback_occurrences += 1
        return super().run_current_ien()


def _action_count(selector: SixPointProjectionSelector):
    return sum(
        record.action_count
        for record in selector.prediction_action_records
    ) + selector.projection_actions


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    summaries = []
    for mode, enabled in (("control", False), ("projection", True)):
        selector = SixPointProjectionSelector(limit, enabled)
        selector.run()
        summaries.append(
            ProjectionSelectorSummary(
                mode=mode,
                completed_iens=len(selector.completed_pairs),
                blocked_ien=selector.blocked_ien or 0,
                actions=_action_count(selector),
                expression_actions=selector.expression_actions,
                projection_actions=selector.projection_actions,
                pd_values=len(selector.pd),
                fallback_occurrences=selector.fallback_occurrences,
            )
        )
    with (OUTPUT_DIRECTORY / "31_projection_selector.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(
            stream, fieldnames=list(asdict(summaries[0]))
        )
        writer.writeheader()
        writer.writerows(asdict(summary) for summary in summaries)
    lines = [
        "EXPERIMENT 31: SIX-POINT PROJECTION SELECTOR",
        f"limit: {limit}",
        f"action_reduction: {summaries[0].actions - summaries[1].actions}",
        f"pd_value_reduction: {summaries[0].pd_values - summaries[1].pd_values}",
        f"summary: {[asdict(summary) for summary in summaries]}",
    ]
    (OUTPUT_DIRECTORY / "31_projection_selector_summary.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )
    print("\n".join(lines))


if __name__ == "__main__":
    main()
