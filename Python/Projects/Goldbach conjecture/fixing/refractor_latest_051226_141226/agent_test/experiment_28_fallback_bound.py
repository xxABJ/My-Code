import csv
from dataclasses import asdict, dataclass
from math import log
from pathlib import Path

from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


INPUT = (
    Path(__file__).parent
    / "experiment_results"
    / "experiment_27"
    / "27_fallback_triggers.csv"
)
OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_28"


@dataclass
class FallbackBoundRecord:
    ien: int
    starting_dense_frontier: int
    ending_dense_frontier: int
    candidates_tested: int
    primes_admitted: int
    dense_advance: int
    pair_gap_from_half: int
    ratio_to_ien: float
    log_ien_squared: float
    bounded_by_log2: bool
    bounded_by_sqrt: bool
    bounded_by_half_interval: bool


def _write_rows(path: Path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(rows[0])))
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)


def main() -> None:
    with INPUT.open(encoding="utf-8", newline="") as stream:
        source = list(csv.DictReader(stream))
    records = []
    for row in source:
        ien = int(row["ien"])
        candidates = int(row["candidates_tested"])
        dense_advance = int(row["dense_advance"])
        half_gap = abs(
            ien // 2 - int(row["final_pair_left"])
        )
        log2 = log(ien, 2) ** 2
        sqrt_bound = ien ** 0.5
        records.append(
            FallbackBoundRecord(
                ien=ien,
                starting_dense_frontier=int(
                    row["starting_dense_frontier"]
                ),
                ending_dense_frontier=int(
                    row["ending_dense_frontier"]
                ),
                candidates_tested=candidates,
                primes_admitted=int(row["primes_admitted"]),
                dense_advance=dense_advance,
                pair_gap_from_half=half_gap,
                ratio_to_ien=dense_advance / ien,
                log_ien_squared=log2,
                bounded_by_log2=dense_advance <= log2,
                bounded_by_sqrt=dense_advance <= sqrt_bound,
                bounded_by_half_interval=dense_advance <= ien // 2,
            )
        )
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    _write_rows(OUTPUT_DIRECTORY / "28_fallback_bounds.csv", records)
    worst = max(records, key=lambda record: record.dense_advance)
    summary = [
        "EXPERIMENT 28: FALLBACK BOUNDS",
        f"default_future_limit: {FUTURE_EXPERIMENT_LIMIT}",
        f"fallback_states: {len(records)}",
        f"max_dense_advance: {worst.dense_advance}",
        f"max_dense_advance_ien: {worst.ien}",
        f"max_ratio_to_ien: {max(r.ratio_to_ien for r in records):.8f}",
        f"all_bounded_by_log2: {all(r.bounded_by_log2 for r in records)}",
        f"all_bounded_by_sqrt: {all(r.bounded_by_sqrt for r in records)}",
        f"all_bounded_by_half_interval: "
        + str(all(r.bounded_by_half_interval for r in records)),
        "violations_log2: "
        + str(sum(not r.bounded_by_log2 for r in records)),
        "violations_sqrt: "
        + str(sum(not r.bounded_by_sqrt for r in records)),
    ]
    (OUTPUT_DIRECTORY / "28_fallback_bound_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
