import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

from experiment_01_original_expression import (
    en_exact,
    first_known_divisor,
    is_state_prime,
)


OUTPUT_DIRECTORY = (
    Path(__file__).parent / "experiment_results" / "experiment_02"
)


@dataclass
class AdvanceRecord:
    mode: str
    ien: int
    branch: str
    candidate_added: str
    pd_before: str
    pd_after: str
    np1: int
    np2: int
    pair: str
    pair_found: bool
    pd_state_valid: bool
    correction: str


def pd_pair(ien: int, pd: list[int]) -> Optional[tuple[int, int]]:
    members = set(pd)
    for left in pd:
        if left > ien // 2:
            break
        right = ien - left
        if right in members:
            return left, right
    return None


class PDAdvanceExperiment:
    def __init__(self, mode: str, limit: int):
        self.mode = mode
        self.limit = limit
        self.pd = [2]
        self.ien = 4
        self.odd_candidate = 3
        self.pair = 2
        self.pair_active = True
        self.records: list[AdvanceRecord] = []

    def _base_expression(self) -> tuple[str, int, int, int, int]:
        _en = en_exact(self.ien)
        largest_pd = max(self.pd)
        f = (self.pair if self.pair_active else largest_pd) * 2
        if f - _en > self.ien:
            return "BIGGER", _en, f, self.ien - largest_pd, largest_pd
        np1 = f - _en
        return "SMALLER_OR_EQUAL", _en, f, np1, self.ien - np1

    def _advance_expression(self, np1: int, np2: int) -> tuple[Optional[int], str]:
        candidates = (np1, np2, np1 + 2, np2 - 2)
        for candidate in candidates:
            if is_state_prime(candidate, self.pd) and candidate not in self.pd:
                return candidate, f"expression_candidate_{candidate}"
        return None, "expression_no_candidate"

    def _advance_complement(self) -> tuple[Optional[int], str]:
        for left in self.pd:
            complement = self.ien - left
            if is_state_prime(complement, self.pd) and complement not in self.pd:
                return complement, f"complement_{self.ien - left}={self.ien}-{left}"
        return None, "complement_no_candidate"

    def _advance_front(self) -> tuple[Optional[int], str]:
        while self.odd_candidate <= self.ien:
            candidate = self.odd_candidate
            self.odd_candidate += 2
            if is_state_prime(candidate, self.pd) and candidate not in self.pd:
                return candidate, f"front_{candidate}"
        return None, "front_no_candidate"

    def _advance_pd(
        self, np1: int, np2: int
    ) -> tuple[Optional[int], str]:
        if self.mode == "expression":
            return self._advance_expression(np1, np2)
        if self.mode == "complement":
            return self._advance_complement()
        if self.mode == "front":
            return self._advance_front()
        raise ValueError(f"unknown mode: {self.mode}")

    def _state_is_valid(self) -> bool:
        return all(
            value >= 2 and first_known_divisor(value, self.pd) is None
            for value in self.pd
        )

    def step(self) -> None:
        before = self.pd.copy()
        branch, _en, f, np1, np2 = self._base_expression()
        candidate, correction = self._advance_pd(np1, np2)
        if candidate is not None:
            self.pd.append(candidate)
            self.pd.sort()

        pair = pd_pair(self.ien, self.pd)
        if pair is not None:
            self.pair = pair[0]
            self.pair_active = True

        self.records.append(
            AdvanceRecord(
                mode=self.mode,
                ien=self.ien,
                branch=branch,
                candidate_added="" if candidate is None else str(candidate),
                pd_before=repr(before),
                pd_after=repr(self.pd),
                np1=np1,
                np2=np2,
                pair="" if pair is None else repr(pair),
                pair_found=pair is not None,
                pd_state_valid=self._state_is_valid(),
                correction=correction,
            )
        )
        self.ien += 2

    def run(self) -> list[AdvanceRecord]:
        while self.ien <= self.limit:
            self.step()
        return self.records


def write_csv(records: list[AdvanceRecord], path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)


def write_summary(experiment: PDAdvanceExperiment, path: Path) -> None:
    lines = [
        f"mode: {experiment.mode}",
        f"transitions: {len(experiment.records)}",
        f"pairs_found: {sum(r.pair_found for r in experiment.records)}",
        f"pd_values: {len(experiment.pd)}",
        f"pd_tail: {experiment.pd[-15:]}",
        f"state_valid: {experiment._state_is_valid()}",
        "first_failure: "
        + str(next(
            (
                record.ien
                for record in experiment.records
                if not record.pair_found
            ),
            None,
        )),
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    OUTPUT_DIRECTORY.mkdir(exist_ok=True)
    limit = 1000
    modes = ("expression", "complement", "front")
    for mode in modes:
        experiment = PDAdvanceExperiment(mode, limit)
        experiment.run()
        write_csv(
            experiment.records,
            OUTPUT_DIRECTORY / f"02_pd_advance_{mode}.csv",
        )
        write_summary(
            experiment,
            OUTPUT_DIRECTORY / f"02_pd_advance_{mode}_summary.txt",
        )
    print(f"Recorded PD-advance comparison in {OUTPUT_DIRECTORY}")


if __name__ == "__main__":
    main()
