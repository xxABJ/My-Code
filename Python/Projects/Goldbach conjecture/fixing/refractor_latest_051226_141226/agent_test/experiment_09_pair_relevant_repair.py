import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_06_missing_frontier import MissingFrontierExperiment
from experiment_07_repair_conditions import valuation_two
from experiment_01_original_expression import is_state_prime


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_09"


@dataclass
class PairRelevantRepairRecord:
    ien: int
    v2_ien: int
    odd_part: int
    candidate: int
    source: str
    complement: int
    candidate_is_prime: bool
    complement_in_pd: bool
    relevant_pair: bool
    was_missing_candidate: bool
    resolves_case: bool


def _candidate_sources(np1: int) -> tuple[tuple[str, int], ...]:
    return (
        ("np1", np1),
        ("np1-2", np1 - 2),
        ("np1+2", np1 + 2),
    )


def main() -> None:
    experiment = MissingFrontierExperiment(limit=1000)
    missing_cases = experiment.run()
    records = []
    resolved_case_count = 0

    for case in missing_cases:
        pd = eval(case.pd_before)
        pd_set = set(pd)
        case_resolved = False
        for source, candidate in _candidate_sources(case.np1):
            complement = case.ien - candidate
            candidate_prime = is_state_prime(candidate, pd)
            complement_known = complement in pd_set
            relevant = candidate_prime and complement_known
            is_missing = candidate == case.missing_value
            resolves = relevant and is_missing
            case_resolved = case_resolved or resolves
            records.append(
                PairRelevantRepairRecord(
                    ien=case.ien,
                    v2_ien=valuation_two(case.ien),
                    odd_part=case.odd_part,
                    candidate=candidate,
                    source=source,
                    complement=complement,
                    candidate_is_prime=candidate_prime,
                    complement_in_pd=complement_known,
                    relevant_pair=relevant,
                    was_missing_candidate=is_missing,
                    resolves_case=resolves,
                )
            )
        if case_resolved:
            resolved_case_count += 1

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIRECTORY / "09_pair_relevant_repair.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    relevant = [record for record in records if record.relevant_pair]
    exact = [record for record in relevant if record.resolves_case]
    false_relevant = [record for record in relevant if not record.resolves_case]
    by_source = {}
    for record in exact:
        by_source[record.source] = by_source.get(record.source, 0) + 1
    summary = [
        "EXPERIMENT 09: PAIR-RELEVANT NP1 REPAIR",
        f"cases: {len(missing_cases)}",
        f"candidate_rows: {len(records)}",
        f"cases_resolved: {resolved_case_count}",
        f"relevant_pairs: {len(relevant)}",
        f"exact_missing_pairs: {len(exact)}",
        f"false_relevant_pairs: {len(false_relevant)}",
        f"exact_by_source: {by_source}",
        "exact_rows: "
        + str(
            [
                {
                    "ien": record.ien,
                    "source": record.source,
                    "candidate": record.candidate,
                    "complement": record.complement,
                }
                for record in exact
            ]
        ),
    ]
    (OUTPUT_DIRECTORY / "09_pair_relevant_repair_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
