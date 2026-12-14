import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import en_exact
from experiment_31_projection_selector import SixPointProjectionSelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_33"


@dataclass
class DirectRelation:
    ien: int
    source: str
    candidate: int
    partner: int
    dense_frontier: int
    peak_pd: int
    density_gap: int
    active_pair: int
    f: int
    odd_part: int
    candidate_minus_frontier: int
    candidate_minus_odd: int
    candidate_minus_pair: int
    candidate_mod_6: int
    partner_mod_6: int
    candidate_above_peak: bool
    immediate_actions_saved: int


class DirectSnapshotSelector(SixPointProjectionSelector):
    def __init__(self, limit: int):
        super().__init__(limit, True)
        self.events = []

    def _try_projection(self):
        before_peak = max(self.pd)
        before_dense = self.odd_candidate - 2
        before = len(self.projection_actions_list) if hasattr(
            self, "projection_actions_list"
        ) else self.projection_actions
        result = super()._try_projection()
        if result and not hasattr(self, "projection_actions_list"):
            self.projection_actions_list = []
        if result:
            pair = self.completed_pairs[self.ien]
            self.projection_actions_list.append(
                {
                    "ien": self.ien,
                    "candidate": max(pair),
                    "partner": min(pair),
                    "dense_frontier": before_dense,
                    "peak_pd": before_peak,
                    "pair": self.pair,
                }
            )
        return result


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    selector = DirectSnapshotSelector(limit)
    selector.run()

    attribution_input = (
        Path(__file__).parent
        / "experiment_results"
        / "experiment_32"
        / "32_projection_attribution.csv"
    )
    with attribution_input.open(encoding="utf-8", newline="") as stream:
        direct_rows = [
            row
            for row in csv.DictReader(stream)
            if row["direct_fallback_removal"] == "True"
        ]
    by_ien = {
        event["ien"]: event
        for event in getattr(selector, "projection_actions_list", [])
    }
    records = []
    for row in direct_rows:
        ien = int(row["ien"])
        event = by_ien[ien]
        odd = en_exact(ien)
        candidate = int(row["candidate"])
        partner = int(row["partner"])
        dense = event["dense_frontier"]
        peak = event["peak_pd"]
        active_pair = event["pair"]
        records.append(
            DirectRelation(
                ien=ien,
                source=row["source"],
                candidate=candidate,
                partner=partner,
                dense_frontier=dense,
                peak_pd=peak,
                density_gap=peak - dense,
                active_pair=active_pair,
                f=active_pair * 2,
                odd_part=odd,
                candidate_minus_frontier=candidate - dense,
                candidate_minus_odd=candidate - odd,
                candidate_minus_pair=candidate - active_pair,
                candidate_mod_6=candidate % 6,
                partner_mod_6=partner % 6,
                candidate_above_peak=candidate > peak,
                immediate_actions_saved=int(row["immediate_actions_saved"]),
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "33_direct_projection_relations.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    summary = [
        "EXPERIMENT 33: DIRECT PROJECTION RELATIONS",
        f"limit: {limit}",
        f"direct_relations: {len(records)}",
        f"candidate_above_peak: "
        + str(sum(record.candidate_above_peak for record in records)),
        f"sources: "
        + str(
            {
                source: sum(record.source == source for record in records)
                for source in (
                    "q1-2",
                    "q1",
                    "q1+2",
                    "q2-2",
                    "q2",
                    "q2+2",
                )
            }
        ),
        f"immediate_actions_saved: "
        + str(sum(record.immediate_actions_saved for record in records)),
    ]
    (OUTPUT_DIRECTORY / "33_direct_projection_relations_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
