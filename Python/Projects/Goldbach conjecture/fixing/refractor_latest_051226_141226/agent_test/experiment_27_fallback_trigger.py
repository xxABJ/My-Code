import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import is_state_prime
from experiment_26_expression_priority import PrioritySelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_27"


@dataclass
class FallbackRecord:
    ien: int
    starting_dense_frontier: int
    starting_peak: int
    candidates_tested: int
    primes_admitted: int
    actions_required: int
    expression_outputs_initially_valid: int
    first_viable_output: str
    first_viable_step: int
    final_pair_left: int
    final_pair_right: int
    ending_dense_frontier: int
    dense_advance: int
    completed_by_expression: bool


class FallbackObserver(PrioritySelector):
    def __init__(self, limit: int):
        super().__init__(limit, "expression_first")
        self.fallback_records: list[FallbackRecord] = []

    def _valid_expression_outputs(self):
        members = set(self.pd)
        valid = []
        for source, value in self._expression_candidates():
            partner = self.ien - value
            if (
                is_state_prime(value, self.pd)
                and partner in members
            ):
                valid.append(source)
        return valid

    def run_current_ien(self) -> bool:
        if self._known_pair() is not None or self._local_repair() is not None:
            return super().run_current_ien()
        start_frontier = self.odd_candidate - 2
        start_peak = max(self.pd)
        initial_valid = self._valid_expression_outputs()
        first_viable = ""
        first_step = 0
        candidates = 0
        primes = 0
        action_count = 0

        if initial_valid:
            return super().run_current_ien()

        while True:
            action_count += 1
            candidate = self.odd_candidate
            if candidate > self.ien:
                self.blocked_ien = self.ien
                return False
            self.odd_candidate += 2
            candidates += 1
            if candidate not in self.pd and is_state_prime(candidate, self.pd):
                self.pd.append(candidate)
                primes += 1
            viable = self._valid_expression_outputs()
            if viable and not first_viable:
                first_viable = viable[0]
                first_step = action_count
            pair = self._known_pair()
            if pair is not None:
                self.completed_pairs[self.ien] = pair
                self.pair = pair[0]
                break
            local = self._local_repair()
            if local is not None:
                value, partner = local
                if value not in self.pd:
                    self.pd.append(value)
                    self.pd.sort()
                self.completed_pairs[self.ien] = tuple(
                    sorted((value, partner))
                )
                self.pair = min(value, partner)
                action_count += 1
                break
            if viable:
                chosen = next(
                    (
                        (source, value)
                        for source, value in self._expression_candidates()
                        if source == first_viable
                    ),
                    None,
                )
                if chosen is not None:
                    _, value = chosen
                    partner = self.ien - value
                    if (
                        is_state_prime(value, self.pd)
                        and partner in self.pd
                    ):
                        self.completed_pairs[self.ien] = tuple(
                            sorted((value, partner))
                        )
                        self.pair = min(value, partner)
                        break

        self.fallback_records.append(
            FallbackRecord(
                ien=self.ien,
                starting_dense_frontier=start_frontier,
                starting_peak=start_peak,
                candidates_tested=candidates,
                primes_admitted=primes,
                actions_required=action_count,
                expression_outputs_initially_valid=0,
                first_viable_output=first_viable,
                first_viable_step=first_step,
                final_pair_left=self.completed_pairs[self.ien][0],
                final_pair_right=self.completed_pairs[self.ien][1],
                ending_dense_frontier=self.odd_candidate - 2,
                dense_advance=self.odd_candidate - 2 - start_frontier,
                completed_by_expression=bool(first_viable),
            )
        )
        return True

    def run(self):
        while self.ien <= self.limit:
            if not self.run_current_ien():
                break
            self.ien += 2
        return self.fallback_records


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    observer = FallbackObserver(limit)
    records = observer.run()
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "27_fallback_triggers.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    expression_completions = sum(
        record.completed_by_expression for record in records
    )
    worst_actions = max(records, key=lambda record: record.actions_required)
    worst_candidates = max(
        records, key=lambda record: record.candidates_tested
    )
    summary = [
        "EXPERIMENT 27: FALLBACK TRIGGER",
        f"limit: {limit}",
        f"fallback_records: {len(records)}",
        f"expression_completions_after_miss: {expression_completions}",
        f"maximum_actions: {worst_actions.actions_required}",
        f"maximum_actions_ien: {worst_actions.ien}",
        f"maximum_candidates: {worst_candidates.candidates_tested}",
        f"maximum_candidates_ien: {worst_candidates.ien}",
        f"blocked_ien: {observer.blocked_ien}",
    ]
    (OUTPUT_DIRECTORY / "27_fallback_trigger_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
