import csv
from dataclasses import asdict, dataclass, fields
from pathlib import Path

from experiment_01_original_expression import is_state_prime
from experiment_26_expression_priority import PrioritySelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_37"


@dataclass
class FallbackTerminationRecord:
    ien: int
    start_dense_frontier: int
    start_peak: int
    start_odd_candidate: int
    expression_outputs_initially_valid: int
    candidates_tested: int
    primes_admitted: int
    scan_actions_required: int
    terminating_step: int
    terminating_mode: str
    final_pair_left: int
    final_pair_right: int
    exhausted_without_pair: bool


@dataclass
class CounterexampleRecord:
    ien: int
    start_dense_frontier: int
    start_peak: int
    start_odd_candidate: int
    expression_outputs_initially_valid: int
    candidates_tested: int
    primes_admitted: int
    scan_actions_required: int
    termination_status: str
    pd_size_at_failure: int
    active_pair_at_failure: int
    odd_candidate_at_failure: int


class FallbackTerminationAuditor(PrioritySelector):
    def __init__(self, limit: int):
        super().__init__(limit, "expression_first")
        self.fallback_records: list[FallbackTerminationRecord] = []
        self.counterexamples: list[CounterexampleRecord] = []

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

    def _record_counterexample(
        self,
        start_dense_frontier: int,
        start_peak: int,
        start_odd_candidate: int,
        expression_outputs_initially_valid: int,
        candidates_tested: int,
        primes_admitted: int,
        scan_actions_required: int,
    ) -> None:
        self.counterexamples.append(
            CounterexampleRecord(
                ien=self.ien,
                start_dense_frontier=start_dense_frontier,
                start_peak=start_peak,
                start_odd_candidate=start_odd_candidate,
                expression_outputs_initially_valid=expression_outputs_initially_valid,
                candidates_tested=candidates_tested,
                primes_admitted=primes_admitted,
                scan_actions_required=scan_actions_required,
                termination_status="exhausted_without_pair",
                pd_size_at_failure=len(self.pd),
                active_pair_at_failure=self.pair,
                odd_candidate_at_failure=self.odd_candidate,
            )
        )

    def run_current_ien(self) -> bool:
        if self._known_pair() is not None or self._local_repair() is not None:
            return super().run_current_ien()

        initial_valid_outputs = self._valid_expression_outputs()
        if initial_valid_outputs:
            return super().run_current_ien()

        start_dense_frontier = self.odd_candidate - 2
        start_peak = max(self.pd)
        start_odd_candidate = self.odd_candidate
        candidates_tested = 0
        primes_admitted = 0
        scan_actions = 0

        while True:
            scan_actions += 1
            candidate = self.odd_candidate
            if candidate > self.ien:
                self._record_counterexample(
                    start_dense_frontier=start_dense_frontier,
                    start_peak=start_peak,
                    start_odd_candidate=start_odd_candidate,
                    expression_outputs_initially_valid=0,
                    candidates_tested=candidates_tested,
                    primes_admitted=primes_admitted,
                    scan_actions_required=scan_actions,
                )
                self.fallback_records.append(
                    FallbackTerminationRecord(
                        ien=self.ien,
                        start_dense_frontier=start_dense_frontier,
                        start_peak=start_peak,
                        start_odd_candidate=start_odd_candidate,
                        expression_outputs_initially_valid=0,
                        candidates_tested=candidates_tested,
                        primes_admitted=primes_admitted,
                        scan_actions_required=scan_actions,
                        terminating_step=0,
                        terminating_mode="none",
                        final_pair_left=0,
                        final_pair_right=0,
                        exhausted_without_pair=True,
                    )
                )
                self.blocked_ien = self.ien
                return False

            self.odd_candidate += 2
            candidates_tested += 1
            if candidate not in self.pd and is_state_prime(candidate, self.pd):
                self.pd.append(candidate)
                primes_admitted += 1

            known_pair = self._known_pair()
            if known_pair is not None:
                self.completed_pairs[self.ien] = known_pair
                self.pair = known_pair[0]
                self.fallback_records.append(
                    FallbackTerminationRecord(
                        ien=self.ien,
                        start_dense_frontier=start_dense_frontier,
                        start_peak=start_peak,
                        start_odd_candidate=start_odd_candidate,
                        expression_outputs_initially_valid=0,
                        candidates_tested=candidates_tested,
                        primes_admitted=primes_admitted,
                        scan_actions_required=scan_actions,
                        terminating_step=scan_actions,
                        terminating_mode="known_pair",
                        final_pair_left=known_pair[0],
                        final_pair_right=known_pair[1],
                        exhausted_without_pair=False,
                    )
                )
                return True

            local = self._local_repair()
            if local is not None:
                value, partner = local
                if value not in self.pd:
                    self.pd.append(value)
                    self.pd.sort()
                pair = tuple(sorted((value, partner)))
                self.completed_pairs[self.ien] = pair
                self.pair = pair[0]
                self.fallback_records.append(
                    FallbackTerminationRecord(
                        ien=self.ien,
                        start_dense_frontier=start_dense_frontier,
                        start_peak=start_peak,
                        start_odd_candidate=start_odd_candidate,
                        expression_outputs_initially_valid=0,
                        candidates_tested=candidates_tested,
                        primes_admitted=primes_admitted,
                        scan_actions_required=scan_actions + 1,
                        terminating_step=scan_actions + 1,
                        terminating_mode="local_repair",
                        final_pair_left=pair[0],
                        final_pair_right=pair[1],
                        exhausted_without_pair=False,
                    )
                )
                return True

    def run(self):
        while self.ien <= self.limit:
            if not self.run_current_ien():
                break
            self.ien += 2
        return self.fallback_records


def _write_rows(path: Path, rows, row_type) -> None:
    row_fields = [field.name for field in fields(row_type)]
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=row_fields)
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    auditor = FallbackTerminationAuditor(limit)
    records = auditor.run()
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    _write_rows(
        OUTPUT_DIRECTORY / "37_fallback_termination_records.csv",
        records,
        FallbackTerminationRecord,
    )
    _write_rows(
        OUTPUT_DIRECTORY / "37_fallback_termination_counterexamples.csv",
        auditor.counterexamples,
        CounterexampleRecord,
    )
    successful = [
        record for record in records if not record.exhausted_without_pair
    ]
    max_actions = max(
        successful,
        key=lambda record: record.scan_actions_required,
    )
    max_candidates = max(
        successful,
        key=lambda record: record.candidates_tested,
    )
    summary = [
        "EXPERIMENT 37: FALLBACK TERMINATION CLAIM",
        f"limit: {limit}",
        f"fallback_states_checked: {len(records)}",
        f"counterexamples: {len(auditor.counterexamples)}",
        f"claim_holds_through_limit: {len(auditor.counterexamples) == 0}",
        f"maximum_scan_actions: {max_actions.scan_actions_required}",
        f"maximum_scan_actions_ien: {max_actions.ien}",
        f"maximum_candidates_tested: {max_candidates.candidates_tested}",
        f"maximum_candidates_tested_ien: {max_candidates.ien}",
        f"blocked_ien: {auditor.blocked_ien}",
    ]
    (OUTPUT_DIRECTORY / "37_fallback_termination_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
