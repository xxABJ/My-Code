import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

from experiment_01_original_expression import en_exact, is_state_prime


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_06"


@dataclass
class MissingFrontierRecord:
    ien: int
    branch: str
    pd_before: str
    f: int
    odd_part: int
    np1: int
    np2: int
    nearest_valid_pair: str
    missing_value: int
    produced_by_expression: str
    operation_producing_missing: str
    resolved: bool


def first_pair_outside_pd(ien: int, pd: list[int]) -> Optional[tuple[int, int]]:
    members = set(pd)
    for left in range(2, ien // 2 + 1):
        right = ien - left
        if is_state_prime(left, pd) and is_state_prime(right, pd):
            if left not in members or right not in members:
                return left, right
    return None


def pd_pair(ien: int, pd: list[int]) -> Optional[tuple[int, int]]:
    members = set(pd)
    for left in pd:
        if left > ien // 2:
            break
        right = ien - left
        if right in members:
            return left, right
    return None


def operation_candidates(
    ien: int, largest: int, f: int, odd: int, np1: int, np2: int
) -> dict[str, int]:
    return {
        "np1": np1,
        "np2": np2,
        "np1_minus_2": np1 - 2,
        "np1_plus_2": np1 + 2,
        "np2_minus_2": np2 - 2,
        "np2_plus_2": np2 + 2,
        "f_minus_odd": f - odd,
        "ien_minus_largest_pd": ien - largest,
        "ien_minus_np1": ien - np1,
        "ien_minus_np2": ien - np2,
        "odd_part": odd,
        "half_ien": ien // 2,
    }


class MissingFrontierExperiment:
    def __init__(self, limit: int):
        self.limit = limit
        self.pd = [2]
        self.pair = 2
        self.ien = 4
        self.records: list[MissingFrontierRecord] = []

    def _apply_original_half_insertion(self) -> None:
        odd = en_exact(self.ien)
        if (
            odd == self.ien // 2
            and is_state_prime(odd, self.pd)
            and odd not in self.pd
        ):
            self.pd.append(odd)
            self.pd.sort()

    def step(self) -> None:
        self._apply_original_half_insertion()
        before = self.pd.copy()
        odd = en_exact(self.ien)
        largest = max(self.pd)
        f = self.pair * 2
        if f - odd > self.ien:
            branch = "BIGGER"
            np1 = self.ien - largest
        else:
            branch = "SMALLER_OR_EQUAL"
            np1 = f - odd
        np2 = self.ien - np1

        available_pair = pd_pair(self.ien, self.pd)
        missing_pair = first_pair_outside_pd(self.ien, self.pd)

        if available_pair is not None:
            self.pair = available_pair[0]
        elif missing_pair is not None:
            left, right = missing_pair
            missing = left if left not in self.pd else right
            candidates = operation_candidates(
                self.ien, largest, f, odd, np1, np2
            )
            producers = [
                name for name, value in candidates.items() if value == missing
            ]
            expression_sources = [
                name for name in ("np1", "np2") if candidates[name] == missing
            ]
            self.records.append(
                MissingFrontierRecord(
                    ien=self.ien,
                    branch=branch,
                    pd_before=repr(before),
                    f=f,
                    odd_part=odd,
                    np1=np1,
                    np2=np2,
                    nearest_valid_pair=repr(missing_pair),
                    missing_value=missing,
                    produced_by_expression=", ".join(expression_sources) or "no",
                    operation_producing_missing=", ".join(producers) or "none",
                    resolved=missing in candidates.values(),
                )
            )

        self.ien += 2

    def run(self) -> list[MissingFrontierRecord]:
        while self.ien <= self.limit:
            self.step()
        return self.records


def main() -> None:
    experiment = MissingFrontierExperiment(limit=1000)
    records = experiment.run()
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "06_missing_frontier.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    resolved = [record for record in records if record.resolved]
    expression = [
        record for record in records if record.produced_by_expression != "no"
    ]
    operations: dict[str, int] = {}
    for record in resolved:
        for operation in record.operation_producing_missing.split(", "):
            operations[operation] = operations.get(operation, 0) + 1
    lines = [
        "EXPERIMENT 06: MISSING FRONTIER",
        f"cases_studied: {len(records)}",
        f"resolved_by_local_operations: {len(resolved)}",
        f"resolved_directly_by_np1_or_np2: {len(expression)}",
        f"unresolved: {len(records) - len(resolved)}",
        f"operations_resolving_cases: {operations}",
        "ien_values: " + str([record.ien for record in records]),
    ]
    (OUTPUT_DIRECTORY / "06_missing_frontier_summary.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )
    print("\n".join(lines))


if __name__ == "__main__":
    main()
