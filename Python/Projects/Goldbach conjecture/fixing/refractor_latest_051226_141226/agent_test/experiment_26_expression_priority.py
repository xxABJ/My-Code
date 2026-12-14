import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import en_exact, is_state_prime
from experiment_15_prediction_action import CausalPredictionSelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_26"


@dataclass
class PrioritySummary:
    mode: str
    completed_iens: int
    blocked_ien: int
    actions: int
    prediction_actions: int
    expression_actions: int
    pd_values: int


class PrioritySelector(CausalPredictionSelector):
    def __init__(self, limit: int, mode: str):
        use_causal = mode != "control"
        super().__init__(limit, use_causal)
        self.mode = mode
        self.expression_actions = 0
        self.prediction_actions = 0

    def _expression_candidates(self):
        np1, np2 = self._expression_pair()
        return (
            ("np1", np1),
            ("np1-2", np1 - 2),
            ("np1+2", np1 + 2),
            ("np2", np2),
            ("np2-2", np2 - 2),
            ("np2+2", np2 + 2),
        )

    def _try_candidates(self, candidates):
        members = set(self.pd)
        for source, candidate in candidates:
            partner = self.ien - candidate
            if (
                is_state_prime(candidate, self.pd)
                and partner in members
                and self._known_pair() is None
            ):
                if candidate not in members:
                    self.pd.append(candidate)
                    self.pd.sort()
                pair = tuple(sorted((candidate, partner)))
                self.completed_pairs[self.ien] = pair
                self.pair = pair[0]
                self.prediction_actions += 1
                return source, candidate, partner
        return None

    def run_current_ien(self) -> bool:
        if self.mode == "control":
            return super().run_current_ien()

        expression = self._try_candidates(
            self._expression_candidates()
        )
        if expression is not None:
            self.expression_actions += 1
            source, candidate, partner = expression
            return True

        if self.mode == "expression_only":
            return super().run_current_ien()

        return super().run_current_ien()


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    modes = (
        "control",
        "expression_only",
        "expression_first",
    )
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    summaries = []
    selectors = {}
    for mode in modes:
        selector = PrioritySelector(limit, mode)
        selector.run()
        selectors[mode] = selector
        summaries.append(
            PrioritySummary(
                mode=mode,
                completed_iens=len(selector.completed_pairs),
                blocked_ien=selector.blocked_ien or 0,
                actions=sum(
                    record.action_count
                    for record in selector.prediction_action_records
                ),
                prediction_actions=selector.prediction_actions,
                expression_actions=selector.expression_actions,
                pd_values=len(selector.pd),
            )
        )
    with (OUTPUT_DIRECTORY / "26_expression_priority.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(
            stream, fieldnames=list(asdict(summaries[0]))
        )
        writer.writeheader()
        writer.writerows(asdict(summary) for summary in summaries)
    comparisons = [
        "EXPERIMENT 26: EXPRESSION PRIORITY",
        f"limit: {limit}",
        f"control_vs_expression_first_action_delta: "
        + str(
            summaries[0].actions - summaries[2].actions
        ),
        f"expression_only_vs_control_action_delta: "
        + str(
            summaries[0].actions - summaries[1].actions
        ),
        f"summary: {[asdict(summary) for summary in summaries]}",
    ]
    (OUTPUT_DIRECTORY / "26_expression_priority_summary.txt").write_text(
        "\n".join(comparisons) + "\n", encoding="utf-8"
    )
    print("\n".join(comparisons))


if __name__ == "__main__":
    main()
