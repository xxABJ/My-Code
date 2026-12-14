import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import is_state_prime
from experiment_29_frontier_sqrt_projection import ProjectionObserver
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_34"
SMALL_LIMIT = 31


@dataclass
class ProjectionResidue:
    ien: int
    branch: str
    correction: int
    q: int
    complement: int
    survives_3: bool
    survives_5: bool
    survives_7: bool
    survives_11: bool
    survives_13: bool
    survives_17: bool
    survives_19: bool
    survives_23: bool
    survives_29: bool
    survives_31: bool
    admissible_count: int
    both_exactly_state_prime: bool
    first_small_divisor: int


def _first_divisor(pair: tuple[int, int], primes: list[int]) -> int:
    for prime in primes:
        if prime * prime > min(pair):
            continue
        if pair[0] % prime == 0 or pair[1] % prime == 0:
            return prime
    return 0


def _residue_row(
    ien: int, branch: str, correction: int, q: int, pd: list[int]
):
    complement = ien - q
    primes = [prime for prime in pd if prime <= SMALL_LIMIT]
    flags = {
        prime: (
            q % prime != 0
            and complement % prime != 0
        )
        for prime in primes
    }
    return ProjectionResidue(
        ien=ien,
        branch=branch,
        correction=correction,
        q=q,
        complement=complement,
        survives_3=flags.get(3, True),
        survives_5=flags.get(5, True),
        survives_7=flags.get(7, True),
        survives_11=flags.get(11, True),
        survives_13=flags.get(13, True),
        survives_17=flags.get(17, True),
        survives_19=flags.get(19, True),
        survives_23=flags.get(23, True),
        survives_29=flags.get(29, True),
        survives_31=flags.get(31, True),
        admissible_count=sum(flags.values()),
        both_exactly_state_prime=(
            is_state_prime(q, pd)
            and is_state_prime(complement, pd)
        ),
        first_small_divisor=_first_divisor((q, complement), primes),
    )


def main() -> None:
    observer = ProjectionObserver(FUTURE_EXPERIMENT_LIMIT)
    observer.run()
    rows = []
    for record in observer.projection_records:
        for branch, base in (("q1", record.q1), ("q2", record.q2)):
            for correction in (-2, 0, 2):
                rows.append(
                    _residue_row(
                        record.ien,
                        branch,
                        correction,
                        base + correction,
                        observer.pd,
                    )
                )
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "34_projection_residues.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(rows[0])))
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)

    success = [row for row in rows if row.both_exactly_state_prime]
    failure = [row for row in rows if not row.both_exactly_state_prime]
    summary = [
        "EXPERIMENT 34: PROJECTION RESIDUES",
        f"limit: {FUTURE_EXPERIMENT_LIMIT}",
        f"rows: {len(rows)}",
        f"exact_successes: {len(success)}",
        f"failures: {len(failure)}",
        f"success_min_admissible_count: "
        + str(min(row.admissible_count for row in success)),
        f"failure_max_admissible_count: "
        + str(max(row.admissible_count for row in failure)),
        f"fully_admissible_failures: "
        + str(
            sum(
                row.admissible_count == len(
                    [p for p in observer.pd if p <= SMALL_LIMIT]
                )
                for row in failure
            )
        ),
    ]
    (OUTPUT_DIRECTORY / "34_projection_residues_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
