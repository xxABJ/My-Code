import csv
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_06_missing_frontier import MissingFrontierExperiment
from experiment_07_repair_conditions import valuation_two
from experiment_01_original_expression import is_state_prime


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_10"


@dataclass
class SmallPartnerRecord:
    ien: int
    v2_ien: int
    odd_part: int
    branch: str
    np1: int
    pd_before: str
    partner: int
    partner_mod_6: int
    complement: int
    complement_is_prime: bool
    relation: str
    is_actual_missing: bool


def _relation(np1: int, complement: int) -> str:
    delta = complement - np1
    if delta == 0:
        return "np1"
    if delta == -2:
        return "np1-2"
    if delta == 2:
        return "np1+2"
    return "other"


def main() -> None:
    experiment = MissingFrontierExperiment(limit=1000)
    cases = experiment.run()
    records = []
    for case in cases:
        pd = eval(case.pd_before)
        for partner in pd:
            if partner > 31:
                break
            complement = case.ien - partner
            if complement <= 1:
                continue
            records.append(
                SmallPartnerRecord(
                    ien=case.ien,
                    v2_ien=valuation_two(case.ien),
                    odd_part=case.odd_part,
                    branch=case.branch,
                    np1=case.np1,
                    pd_before=case.pd_before,
                    partner=partner,
                    partner_mod_6=partner % 6,
                    complement=complement,
                    complement_is_prime=is_state_prime(complement, pd),
                    relation=_relation(case.np1, complement),
                    is_actual_missing=complement == case.missing_value,
                )
            )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIRECTORY / "10_small_partner_families.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    actual = [record for record in records if record.is_actual_missing]
    exact_relations = [
        record for record in actual if record.relation != "other"
    ]
    actual_partner_counts = Counter(record.partner for record in actual)
    exact_partner_counts = Counter(record.partner for record in exact_relations)
    relation_counts = Counter(record.relation for record in exact_relations)
    pair_groups = Counter(
        (record.partner, record.relation) for record in exact_relations
    )
    summary = [
        "EXPERIMENT 10: SMALL-PARTNER FAMILIES",
        f"missing_cases: {len(cases)}",
        f"partner_rows: {len(records)}",
        f"actual_missing_rows: {len(actual)}",
        f"actual_partner_counts: {actual_partner_counts.most_common()}",
        f"exact_expression_relations: {len(exact_relations)}",
        f"exact_relation_counts: {dict(relation_counts)}",
        f"exact_partner_counts: {exact_partner_counts.most_common()}",
        f"exact_partner_relation_groups: {pair_groups.most_common()}",
        "exact_rows: "
        + str(
            [
                {
                    "ien": record.ien,
                    "partner": record.partner,
                    "complement": record.complement,
                    "relation": record.relation,
                    "v2": record.v2_ien,
                    "odd": record.odd_part,
                }
                for record in exact_relations
            ]
        ),
    ]
    (OUTPUT_DIRECTORY / "10_small_partner_families_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
