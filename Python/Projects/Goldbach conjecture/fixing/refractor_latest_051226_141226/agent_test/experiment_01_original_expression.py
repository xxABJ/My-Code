import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional


OUTPUT_DIRECTORY = (
    Path(__file__).parent / "experiment_results" / "experiment_01"
)


def en_exact(value: int) -> int:
    if value == 0:
        return 0
    while value % 2 == 0 and value > 2:
        value //= 2
    return value


@dataclass
class TransitionRecord:
    experiment: str
    ien: int
    branch: str
    _en: int
    largest_pd: int
    pair: int
    pair_active: bool
    f: int
    np1: int
    np2: int
    sum_preserved: bool
    np1_was_in_pd: bool
    np2_was_in_pd: bool
    final_pair_found: bool
    correction: str
    pd_before: str
    pd_after: str


def first_known_divisor(candidate: int, pd: list[int]) -> Optional[int]:
    if candidate < 2:
        return None
    for prime in pd:
        if prime * prime > candidate:
            break
        if candidate != prime and candidate % prime == 0:
            return prime
    return None


def is_state_prime(candidate: int, pd: list[int]) -> bool:
    return candidate >= 2 and first_known_divisor(candidate, pd) is None


def find_pd_pair(ien: int, pd: list[int]) -> Optional[tuple[int, int]]:
    members = set(pd)
    for np1 in pd:
        if np1 > ien // 2:
            break
        np2 = ien - np1
        if np2 in members:
            return np1, np2
    return None


class OriginalExpressionExperiment:
    def __init__(self, name: str, limit: int, use_repair: bool):
        self.name = name
        self.limit = limit
        self.use_repair = use_repair
        self.pd = [2]
        self.ien = 4
        self.pair = 0
        self.pair_active = False
        self.records: list[TransitionRecord] = []
        self.first_unresolved: Optional[int] = None

    def _base_transition(self) -> tuple[str, int, int, int, int, int]:
        _en = en_exact(self.ien)
        largest_pd = max(self.pd)
        f = (self.pair if self.pair_active else largest_pd) * 2

        if f - _en > self.ien:
            branch = "BIGGER"
            np1 = self.ien - largest_pd
            np2 = self.ien - np1
        else:
            branch = "SMALLER_OR_EQUAL"
            np1 = f - _en
            np2 = self.ien - np1

        return branch, _en, largest_pd, f, np1, np2

    def _seven_patch(
        self, f: int, _en: int, largest_pd: int, np1: int, np2: int
    ) -> tuple[int, int, str]:
        if (
            np1 == 1
            and (np2 + 1) % 7 == 0
            or np2 == 1
            and (np1 + 1) % 7 == 0
        ):
            increment = (f - _en + 1) // 7
            return (
                self.ien - (largest_pd + increment),
                largest_pd + increment,
                "seven_patch",
            )
        return np1, np2, "none"

    def _divisor_reduction(self, np1: int, np2: int) -> tuple[int, int, str]:
        divisor = first_known_divisor(np1, self.pd)
        if divisor is not None:
            reduced = np1 // divisor
            return reduced, self.ien - reduced, f"divide_np1_by_{divisor}"
        divisor = first_known_divisor(np2, self.pd)
        if divisor is not None:
            mirrored = self.ien - np2
            return mirrored, self.ien - mirrored, f"mirror_bad_np2_{divisor}"
        return np1, np2, "none"

    def _limited_two_fix(self, np1: int) -> Optional[int]:
        for corrected in (np1 - 2, np1 + 2):
            if is_state_prime(corrected, self.pd):
                if corrected + (self.ien - corrected) == self.ien:
                    return corrected
        return None

    def _extend_pd_with_halves(self) -> None:
        half = self.ien // 2
        if is_state_prime(half, self.pd) and half not in self.pd:
            self.pd.append(half)
        self.pd.sort()

    def step(self) -> bool:
        pd_before = self.pd.copy()
        self._extend_pd_with_halves()
        branch, _en, largest_pd, f, np1, np2 = self._base_transition()
        correction = "none"

        if self.use_repair:
            np1, np2, correction = self._seven_patch(
                f, _en, largest_pd, np1, np2
            )
            if correction == "none":
                np1, np2, correction = self._divisor_reduction(np1, np2)
            if (
                correction != "none"
                and not (
                    np1 in self.pd
                    and np2 in self.pd
                )
            ):
                corrected = self._limited_two_fix(np1)
                if corrected is not None:
                    np1 = corrected
                    np2 = self.ien - np1
                    correction = f"{correction}+limited_two_fix"

        pair = find_pd_pair(self.ien, self.pd)
        final_pair_found = pair is not None
        if pair is None and np1 in self.pd and np2 in self.pd:
            pair = (np1, np2)
            final_pair_found = True

        if pair is not None:
            self.pair = pair[0]
            self.pair_active = True
        elif self.first_unresolved is None:
            self.first_unresolved = self.ien

        self.records.append(
            TransitionRecord(
                experiment=self.name,
                ien=self.ien,
                branch=branch,
                _en=_en,
                largest_pd=largest_pd,
                pair=self.pair,
                pair_active=self.pair_active,
                f=f,
                np1=np1,
                np2=np2,
                sum_preserved=np1 + np2 == self.ien,
                np1_was_in_pd=np1 in self.pd,
                np2_was_in_pd=np2 in self.pd,
                final_pair_found=final_pair_found,
                correction=correction,
                pd_before=repr(pd_before),
                pd_after=repr(self.pd),
            )
        )

        self.ien += 2
        return final_pair_found

    def run(self) -> list[TransitionRecord]:
        while self.ien <= self.limit:
            self.step()
        return self.records


def write_records(records: list[TransitionRecord], path: Path) -> None:
    if not records:
        return
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)


def summarize(records: list[TransitionRecord]) -> dict[str, int]:
    return {
        "transitions": len(records),
        "pairs_found": sum(record.final_pair_found for record in records),
        "sum_failures": sum(not record.sum_preserved for record in records),
        "np1_not_in_pd": sum(not record.np1_was_in_pd for record in records),
        "np2_not_in_pd": sum(not record.np2_was_in_pd for record in records),
        "seven_repairs": sum(
            "seven_patch" in record.correction for record in records
        ),
        "divisor_repairs": sum(
            record.correction.startswith("divide_np1") for record in records
        ),
        "mirror_repairs": sum(
            record.correction.startswith("mirror_bad_np2")
            for record in records
        ),
        "two_repairs": sum(
            "limited_two_fix" in record.correction for record in records
        ),
    }


def main() -> None:
    limit = 1000
    OUTPUT_DIRECTORY.mkdir(exist_ok=True)
    experiments = (
        OriginalExpressionExperiment("baseline", limit, False),
        OriginalExpressionExperiment("repairs_enabled", limit, True),
    )

    for experiment in experiments:
        records = experiment.run()
        prefix = "01"
        write_records(
            records,
            OUTPUT_DIRECTORY / f"{prefix}_{experiment.name}_transitions.csv",
        )
        summary_path = (
            OUTPUT_DIRECTORY / f"{prefix}_{experiment.name}_summary.txt"
        )
        summary_path.write_text(
            "\n".join(
                f"{key}: {value}" for key, value in summarize(records).items()
            )
            + f"\nfirst_unresolved: {experiment.first_unresolved}\n",
            encoding="utf-8",
        )

    print(f"Recorded experiments in {OUTPUT_DIRECTORY}")


if __name__ == "__main__":
    main()
