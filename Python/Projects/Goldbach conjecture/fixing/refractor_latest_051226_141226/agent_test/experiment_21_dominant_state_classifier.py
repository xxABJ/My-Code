import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import en_exact
from experiment_17_million_scale import MillionScaleSelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_21"


@dataclass
class DominantStateRecord:
    source_ien: int
    source: str
    dominant_class: str
    action_advantage: int
    peak_pd: int
    dense_frontier: int
    density_gap: int
    odd_part: int
    v2_ien: int
    active_pair: int
    f: int
    f_minus_ien: int
    np1: int
    np2: int
    prediction: int
    partner: int
    prediction_mod_6: int
    partner_mod_6: int
    prediction_below_peak: bool
    prediction_hole_index: int


class EventSnapshotSelector(MillionScaleSelector):
    def __init__(self, limit: int, events: set[int]):
        super().__init__(limit, False)
        self.events = events
        self.snapshots: dict[int, dict] = {}

    def _complete_ien(self) -> bool:
        if self.ien in self.events:
            self.snapshots[self.ien] = {
                "pd": list(self.pd),
                "pair": self.pair,
                "odd_candidate": self.odd_candidate,
            }
        return super()._complete_ien()


def _v2(value: int) -> int:
    exponent = 0
    while value % 2 == 0:
        exponent += 1
        value //= 2
    return exponent


def _load_previous(path: Path):
    with path.open(encoding="utf-8", newline="") as stream:
        return {
            int(row["source_ien"]): row
            for row in csv.DictReader(stream)
        }


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    previous = _load_previous(
        Path(__file__).parent
        / "experiment_results"
        / "experiment_20"
        / "20_cloned_state_evolution.csv"
    )
    causal = MillionScaleSelector(limit, True).run()
    event_iens = set(previous)
    control = EventSnapshotSelector(limit, event_iens).run()
    uses = {record.ien: record for record in causal.causal_uses}
    records = []
    for event_ien, previous_row in previous.items():
        use = uses[event_ien]
        state = control.snapshots[event_ien]
        pd = state["pd"]
        active_pair = state["pair"]
        odd = en_exact(event_ien)
        f = active_pair * 2
        np1 = (
            event_ien - pd[-1]
            if f - odd > event_ien
            else f - odd
        )
        np2 = event_ien - np1
        dense = state["odd_candidate"] - 2
        holes = [
            value
            for value in pd
            if dense < value <= use.prediction
        ]
        records.append(
            DominantStateRecord(
                source_ien=event_ien,
                source=use.source,
                dominant_class=previous_row["dominant_class"],
                action_advantage=int(previous_row["action_advantage"]),
                peak_pd=max(pd),
                dense_frontier=dense,
                density_gap=max(pd) - dense,
                odd_part=odd,
                v2_ien=_v2(event_ien),
                active_pair=active_pair,
                f=f,
                f_minus_ien=f - event_ien,
                np1=np1,
                np2=np2,
                prediction=use.prediction,
                partner=use.partner,
                prediction_mod_6=use.prediction % 6,
                partner_mod_6=use.partner % 6,
                prediction_below_peak=use.prediction < max(pd),
                prediction_hole_index=len(holes),
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "21_dominant_state_features.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    dominant = [r for r in records if r.dominant_class == "CAUSAL_DOMINANT"]
    equivalent = [r for r in records if r.dominant_class == "EQUIVALENT"]
    fields = (
        "density_gap",
        "v2_ien",
        "odd_part",
        "prediction_mod_6",
        "partner_mod_6",
        "prediction_below_peak",
        "prediction_hole_index",
    )
    distinctions = {}
    for field in fields:
        d_values = {getattr(record, field) for record in dominant}
        e_values = {getattr(record, field) for record in equivalent}
        distinctions[field] = {
            "dominant_unique": sorted(d_values - e_values, key=str),
            "equivalent_unique": sorted(e_values - d_values, key=str),
        }
    summary = [
        "EXPERIMENT 21: DOMINANT STATE CLASSIFIER",
        f"limit: {limit}",
        f"states: {len(records)}",
        f"dominant: {len(dominant)}",
        f"equivalent: {len(equivalent)}",
        f"distinctions: {distinctions}",
    ]
    (OUTPUT_DIRECTORY / "21_dominant_state_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
