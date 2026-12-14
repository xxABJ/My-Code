import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import is_state_prime
from experiment_12_block_selector import BlockSelector


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_13"


@dataclass
class FrontierSequence:
    ien: int
    starting_frontier: int
    ending_frontier: int
    frontier_distance: int
    candidates_tested: int
    primes_admitted: int
    actions_required: int
    resulting_pair_left: int
    resulting_pair_right: int
    new_pair_prime: int
    prediction_matched: bool
    required_frontier_reached: bool


class FrontierBoundSelector(BlockSelector):
    def __init__(self, limit: int):
        super().__init__(limit)
        self.frontier_sequences: list[FrontierSequence] = []
        self._frontier_start = 2
        self._candidates_tested = 0
        self._primes_admitted = 0
        self._actions = 0
        self._predictions_at_start: set[int] = set()

    def _advance_frontier_candidate(self):
        starting_odd_candidate = self.odd_candidate
        candidate = super()._advance_frontier_candidate()
        if candidate is None:
            self._candidates_tested += max(
                0, (self.ien - starting_odd_candidate) // 2 + 1
            )
        else:
            self._candidates_tested += (
                (candidate - starting_odd_candidate) // 2 + 1
            )
            self._primes_admitted += 1
        return candidate

    def run_current_ien(self) -> bool:
        self._frontier_start = max(self.pd)
        self._candidates_tested = 0
        self._primes_admitted = 0
        self._actions = 0
        self._predictions_at_start = set(self.predictions)

        completed = super().run_current_ien()
        if completed:
            pair = self.completed_pairs[self.ien]
            pair_values = sorted(pair)
            new_values = [
                value for value in pair_values if value > self._frontier_start
            ]
            new_pair_prime = new_values[-1] if new_values else 0
            self.frontier_sequences.append(
                FrontierSequence(
                    ien=self.ien,
                    starting_frontier=self._frontier_start,
                    ending_frontier=max(self.pd),
                    frontier_distance=max(self.pd) - self._frontier_start,
                    candidates_tested=self._candidates_tested,
                    primes_admitted=self._primes_admitted,
                    actions_required=(
                        self.actions[-1].action_number
                        if self.actions
                        and self.actions[-1].ien == self.ien
                        else 1
                    ),
                    resulting_pair_left=pair[0],
                    resulting_pair_right=pair[1],
                    new_pair_prime=new_pair_prime,
                    prediction_matched=(
                        new_pair_prime in self.predictions
                        or new_pair_prime in self._predictions_at_start
                    ),
                    required_frontier_reached=(
                        max(self.pd) >= new_pair_prime
                        if new_pair_prime
                        else True
                    ),
                )
            )
        return completed


def _write_sequences(
    path: Path, sequences: list[FrontierSequence]
) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(sequences[0])))
        writer.writeheader()
        writer.writerows(asdict(sequence) for sequence in sequences)


def main() -> None:
    limit = 100_000
    selector = FrontierBoundSelector(limit)
    selector.run()
    sequences = selector.frontier_sequences
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    _write_sequences(
        OUTPUT_DIRECTORY / "13_frontier_sequences.csv", sequences
    )

    advancing = [sequence for sequence in sequences if sequence.actions_required > 1]
    worst_actions = max(advancing, key=lambda sequence: sequence.actions_required)
    worst_candidates = max(
        sequences, key=lambda sequence: sequence.candidates_tested
    )
    worst_distance = max(
        sequences, key=lambda sequence: sequence.frontier_distance
    )
    checkpoints = (1000, 5000, 10_000, 25_000, 50_000, 100_000)
    checkpoint_worst = {
        checkpoint: max(
            (
                sequence.actions_required
                for sequence in sequences
                if sequence.ien <= checkpoint
            ),
            default=0,
        )
        for checkpoint in checkpoints
    }
    summary = [
        "EXPERIMENT 13: FRONTIER-ADVANCE BOUNDS",
        f"limit: {limit}",
        f"blocked_ien: {selector.blocked_ien}",
        f"completed_ien_values: {len(sequences)}",
        f"frontier_sequences: {len(advancing)}",
        f"prediction_matches: {sum(s.prediction_matched for s in sequences)}",
        f"maximum_actions: {worst_actions.actions_required}",
        f"maximum_actions_ien: {worst_actions.ien}",
        f"maximum_candidates_tested: {worst_candidates.candidates_tested}",
        f"maximum_candidates_ien: {worst_candidates.ien}",
        f"maximum_frontier_distance: {worst_distance.frontier_distance}",
        f"maximum_frontier_distance_ien: {worst_distance.ien}",
        f"checkpoint_max_actions: {checkpoint_worst}",
    ]
    (OUTPUT_DIRECTORY / "13_frontier_bound_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
