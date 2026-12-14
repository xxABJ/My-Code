import csv
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

from experiment_01_original_expression import en_exact, is_state_prime


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_12"


@dataclass
class SelectorAction:
    ien: int
    action_number: int
    selected_block: str
    pd_before: str
    pd_after: str
    frontier_before: int
    frontier_after: int
    candidate: str
    partner: str
    pair_completed: bool
    prediction_stored: str
    progress: str
    blocked: bool


class BlockSelector:
    """Choose among historical Lego blocks while preserving PD certification."""

    def __init__(self, limit: int, max_actions_per_ien: int = 256):
        self.limit = limit
        self.max_actions_per_ien = max_actions_per_ien
        self.ien = 4
        self.pd = [2]
        self.pair = 2
        self.odd_candidate = 3
        self.predictions: list[int] = []
        self.actions: list[SelectorAction] = []
        self.completed_pairs: dict[int, tuple[int, int]] = {}
        self.blocked_ien: Optional[int] = None

    def _known_pair(self) -> Optional[tuple[int, int]]:
        members = set(self.pd)
        for left in self.pd:
            if left > self.ien // 2:
                break
            right = self.ien - left
            if right in members:
                return left, right
        return None

    def _expression_pair(self) -> tuple[int, int]:
        odd = en_exact(self.ien)
        largest = max(self.pd)
        f = self.pair * 2
        np1 = self.ien - largest if f - odd > self.ien else f - odd
        return np1, self.ien - np1

    def _local_repair(self) -> Optional[tuple[int, int]]:
        np1, _ = self._expression_pair()
        members = set(self.pd)
        for correction in (0, -2, 2):
            candidate = np1 + correction
            partner = self.ien - candidate
            if (
                is_state_prime(candidate, self.pd)
                and partner in members
            ):
                return candidate, partner
        return None

    def _future_prediction(self) -> Optional[int]:
        np1, np2 = self._expression_pair()
        for predicted in (np2, np2 - 2, np1, np1 - 2):
            if (
                predicted > max(self.pd)
                and predicted > 1
                and is_state_prime(predicted, self.pd)
                and predicted not in self.predictions
            ):
                return predicted
        return None

    def _advance_frontier_candidate(self) -> Optional[int]:
        while self.odd_candidate <= self.ien:
            candidate = self.odd_candidate
            self.odd_candidate += 2
            if (
                candidate not in self.pd
                and is_state_prime(candidate, self.pd)
            ):
                self.pd.append(candidate)
                return candidate
        return None

    def _record(
        self,
        action_number: int,
        block: str,
        before: list[int],
        candidate: Optional[int],
        partner: Optional[int],
        pair_completed: bool,
        prediction: Optional[int],
        progress: str,
        blocked: bool = False,
    ) -> None:
        self.actions.append(
            SelectorAction(
                ien=self.ien,
                action_number=action_number,
                selected_block=block,
                pd_before=repr(before),
                pd_after=repr(self.pd),
                frontier_before=max(before),
                frontier_after=max(self.pd),
                candidate="" if candidate is None else str(candidate),
                partner="" if partner is None else str(partner),
                pair_completed=pair_completed,
                prediction_stored=(
                    "" if prediction is None else str(prediction)
                ),
                progress=progress,
                blocked=blocked,
            )
        )

    def run_current_ien(self) -> bool:
        for action_number in range(1, self.max_actions_per_ien + 1):
            before = self.pd.copy()
            pair = self._known_pair()
            if pair is not None:
                self.completed_pairs[self.ien] = pair
                self.pair = pair[0]
                self._record(
                    action_number,
                    "CURRENT_PAIR",
                    before,
                    pair[0],
                    pair[1],
                    True,
                    None,
                    "ien_completed",
                )
                return True

            local = self._local_repair()
            if local is not None:
                candidate, partner = local
                if candidate not in self.pd:
                    self.pd.append(candidate)
                    self.pd.sort()
                self.completed_pairs[self.ien] = (partner, candidate)
                self.pair = min(partner, candidate)
                self._record(
                    action_number,
                    "LOCAL_REPAIR",
                    before,
                    candidate,
                    partner,
                    True,
                    None,
                    "pd_extended_and_ien_completed",
                )
                return True

            prediction = self._future_prediction()
            if prediction is not None:
                self.predictions.append(prediction)

            frontier = self._advance_frontier_candidate()
            if frontier is not None:
                self._record(
                    action_number,
                    "FRONTIER_ADVANCE",
                    before,
                    frontier,
                    None,
                    False,
                    prediction,
                    "pd_extended_for_future_check",
                )
                continue

            self._record(
                action_number,
                "FUTURE_PREDICTION",
                before,
                None,
                None,
                False,
                prediction,
                "no_current_frontier_candidate",
            )
            self.blocked_ien = self.ien
            return False

        self._record(
            self.max_actions_per_ien,
            "ACTION_LIMIT",
            self.pd.copy(),
            None,
            None,
            False,
            None,
            "action_limit_reached",
            True,
        )
        self.blocked_ien = self.ien
        return False

    def run(self) -> list[SelectorAction]:
        while self.ien <= self.limit:
            if not self.run_current_ien():
                break
            self.ien += 2
        return self.actions


def _write_actions(path: Path, actions: list[SelectorAction]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(actions[0])))
        writer.writeheader()
        writer.writerows(asdict(action) for action in actions)


def main() -> None:
    limit = 10_000
    selector = BlockSelector(limit)
    actions = selector.run()
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    _write_actions(OUTPUT_DIRECTORY / "12_block_selector_actions.csv", actions)
    counts = Counter(action.selected_block for action in actions)
    summary = [
        "EXPERIMENT 12: LEGO-BLOCK SELECTOR",
        f"limit: {limit}",
        f"last_ien: {selector.ien}",
        f"blocked_ien: {selector.blocked_ien}",
        f"completed_pairs: {len(selector.completed_pairs)}",
        f"pd_values: {len(selector.pd)}",
        f"stored_predictions: {len(selector.predictions)}",
        f"actions: {len(actions)}",
        f"block_counts: {dict(sorted(counts.items()))}",
    ]
    (OUTPUT_DIRECTORY / "12_block_selector_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
