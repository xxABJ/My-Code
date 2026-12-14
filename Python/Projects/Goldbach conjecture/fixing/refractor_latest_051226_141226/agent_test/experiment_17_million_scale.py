import csv
import json
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import en_exact


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_17"
CHECKPOINTS = (100_000, 250_000, 500_000, 750_000, 1_000_000)


@dataclass
class ScaleCheckpoint:
    mode: str
    ien_limit: int
    completed_pairs: int
    action_total: int
    causal_prediction_uses: int
    pd_values: int
    blocked_ien: int


@dataclass
class CausalUse:
    mode: str
    ien: int
    source: str
    prediction: int
    partner: int


class MillionScaleSelector:
    def __init__(
        self, limit: int, use_prediction_action: bool
    ):
        self.limit = limit
        self.use_prediction_action = use_prediction_action
        self.mode = (
            "prediction_action"
            if use_prediction_action
            else "control_no_action"
        )
        self.pd = [2]
        self.pd_set = {2}
        self.pair = 2
        self.odd_candidate = 3
        self.ien = 4
        self.completed_pairs = 0
        self.action_total = 0
        self.prediction_uses = 0
        self.blocked_ien = 0
        self.causal_uses: list[CausalUse] = []
        self.checkpoints: list[ScaleCheckpoint] = []

    def _survives(self, candidate: int) -> bool:
        if candidate < 2:
            return False
        for prime in self.pd:
            if prime * prime > candidate:
                break
            if candidate != prime and candidate % prime == 0:
                return False
        return True

    def _insert(self, candidate: int, preserve_sort: bool = True) -> None:
        if candidate in self.pd_set:
            return
        if preserve_sort:
            self.pd.append(candidate)
            self.pd.sort()
        else:
            self.pd.append(candidate)
        self.pd_set.add(candidate)

    def _known_pair(self):
        half = self.ien // 2
        for left in self.pd:
            if left > half:
                break
            right = self.ien - left
            if right in self.pd_set:
                return left, right
        return None

    def _expression(self):
        odd = en_exact(self.ien)
        f = self.pair * 2
        if f - odd > self.ien:
            np1 = self.ien - self.pd[-1]
        else:
            np1 = f - odd
        return np1, self.ien - np1

    def _causal_prediction(self):
        if not self.use_prediction_action:
            return None
        np1, np2 = self._expression()
        for source, candidate in (
            ("np2", np2),
            ("np2-2", np2 - 2),
            ("np1", np1),
            ("np1-2", np1 - 2),
        ):
            partner = self.ien - candidate
            if partner in self.pd_set and self._survives(candidate):
                return source, candidate, partner
        return None

    def _local_repair(self):
        np1, _ = self._expression()
        for correction in (0, -2, 2):
            candidate = np1 + correction
            partner = self.ien - candidate
            if (
                partner in self.pd_set
                and self._survives(candidate)
            ):
                return candidate, partner
        return None

    def _advance_dense_candidate(self) -> bool:
        while self.odd_candidate <= self.ien:
            candidate = self.odd_candidate
            self.odd_candidate += 2
            if candidate in self.pd_set:
                continue
            if self._survives(candidate):
                self._insert(candidate, preserve_sort=False)
                return True
        return False

    def _complete_ien(self) -> bool:
        actions = 0
        pair = self._known_pair()
        if pair is not None:
            actions = 1
            self.pair = pair[0]
            self.completed_pairs += 1
            self.action_total += actions
            return True

        predicted = self._causal_prediction()
        if predicted is not None:
            source, candidate, partner = predicted
            self._insert(candidate)
            self.pair = min(candidate, partner)
            self.completed_pairs += 1
            self.prediction_uses += 1
            self.causal_uses.append(
                CausalUse(
                    self.mode, self.ien, source, candidate, partner
                )
            )
            self.action_total += 1
            return True

        local = self._local_repair()
        if local is not None:
            candidate, partner = local
            self._insert(candidate)
            self.pair = min(candidate, partner)
            self.completed_pairs += 1
            self.action_total += 1
            return True

        while True:
            actions += 1
            if not self._advance_dense_candidate():
                self.blocked_ien = self.ien
                self.action_total += actions
                return False
            pair = self._known_pair()
            if pair is not None:
                self.pair = pair[0]
                self.completed_pairs += 1
                self.action_total += actions + 1
                return True
            local = self._local_repair()
            if local is not None:
                candidate, partner = local
                self._insert(candidate)
                self.pair = min(candidate, partner)
                self.completed_pairs += 1
                self.action_total += actions + 1
                return True

    def _record_checkpoint(self, checkpoint: int) -> None:
        self.checkpoints.append(
            ScaleCheckpoint(
                mode=self.mode,
                ien_limit=checkpoint,
                completed_pairs=self.completed_pairs,
                action_total=self.action_total,
                causal_prediction_uses=self.prediction_uses,
                pd_values=len(self.pd),
                blocked_ien=self.blocked_ien,
            )
        )

    def run(self, checkpoints=CHECKPOINTS):
        checkpoint_set = set(
            checkpoint for checkpoint in checkpoints if checkpoint <= self.limit
        )
        while self.ien <= self.limit:
            if not self._complete_ien():
                break
            if self.ien in checkpoint_set:
                self._record_checkpoint(self.ien)
            self.ien += 2
        if self.ien - 2 in checkpoint_set and self.checkpoints[-1].ien_limit != self.ien - 2:
            self._record_checkpoint(self.ien - 2)
        return self


def _write_rows(path: Path, rows) -> None:
    rows = list(rows)
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(rows[0])))
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)


def main() -> None:
    limit = 1_000_000
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    causal = MillionScaleSelector(limit, True).run()
    control = MillionScaleSelector(limit, False).run()
    _write_rows(
        OUTPUT_DIRECTORY / "17_million_checkpoints.csv",
        causal.checkpoints + control.checkpoints,
    )
    _write_rows(
        OUTPUT_DIRECTORY / "17_million_causal_predictions.csv",
        causal.causal_uses,
    )
    comparison = []
    for causal_cp, control_cp in zip(
        causal.checkpoints, control.checkpoints
    ):
        comparison.append(
            {
                "ien_limit": causal_cp.ien_limit,
                "action_reduction": (
                    control_cp.action_total - causal_cp.action_total
                ),
                "causal_uses": causal_cp.causal_prediction_uses,
                "causal_pd_values": causal_cp.pd_values,
                "control_pd_values": control_cp.pd_values,
            }
        )
    (OUTPUT_DIRECTORY / "17_million_comparison.json").write_text(
        json.dumps(comparison, indent=2), encoding="utf-8"
    )
    summary = [
        "EXPERIMENT 17: ONE-MILLION SCALE",
        f"limit: {limit}",
        f"causal_completed_pairs: {causal.completed_pairs}",
        f"control_completed_pairs: {control.completed_pairs}",
        f"causal_blocked_ien: {causal.blocked_ien}",
        f"control_blocked_ien: {control.blocked_ien}",
        f"causal_prediction_uses: {causal.prediction_uses}",
        f"final_action_reduction: "
        + str(control.action_total - causal.action_total),
        f"causal_action_total: {causal.action_total}",
        f"control_action_total: {control.action_total}",
        f"causal_pd_values: {len(causal.pd)}",
        f"control_pd_values: {len(control.pd)}",
        f"checkpoint_comparison: {comparison}",
    ]
    (OUTPUT_DIRECTORY / "17_million_scale_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
