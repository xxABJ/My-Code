import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from experiment_01_original_expression import is_state_prime
from experiment_29_frontier_sqrt_projection import projection_candidates
from experiment_31_projection_selector import SixPointProjectionSelector
from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_32"


@dataclass
class ProjectionAttribution:
    ien: int
    source: str
    candidate: int
    partner: int
    control_action_here: int
    projection_action_here: int
    immediate_actions_saved: int
    control_was_fallback: bool
    direct_fallback_removal: bool
    fallback_occurrences_50_ien: int
    control_fallbacks_50_ien: int
    indirect_fallback_difference: int
    pd_growth_delta_50: int


class AttributionSelector(SixPointProjectionSelector):
    def __init__(self, limit: int, use_projection: bool):
        super().__init__(limit, use_projection)
        self.projection_events: list[tuple[int, str, int, int]] = []
        self.action_counts: dict[int, int] = {}
        self.fallback_at: set[int] = set()
        self.pd_count_at: dict[int, int] = {}

    def _try_projection(self):
        if not self.use_projection:
            return False
        base = projection_candidates(
            self.ien, self.odd_candidate - 2, self.pair, self.pd
        )
        members = set(self.pd)
        for name, base_q, base_complement in base:
            for suffix, q, complement in (
                ("-2", base_q - 2, base_complement + 2),
                ("", base_q, base_complement),
                ("+2", base_q + 2, base_complement - 2),
            ):
                if (
                    is_state_prime(q, self.pd)
                    and complement in members
                ):
                    if q not in members:
                        self.pd.append(q)
                        self.pd.sort()
                    pair = tuple(sorted((q, complement)))
                    self.completed_pairs[self.ien] = pair
                    self.pair = pair[0]
                    self.projection_actions += 1
                    self.projection_events.append(
                        (self.ien, name + suffix, q, complement)
                    )
                    return True
        return False

    def run_current_ien(self) -> bool:
        fallback_before = self.fallback_occurrences
        result = super().run_current_ien()
        if self.fallback_occurrences > fallback_before:
            self.fallback_at.add(self.ien)
        if self.ien in self.completed_pairs:
            self.action_counts[self.ien] = (
                1
                if self.ien in {event[0] for event in self.projection_events}
                else next(
                    (
                        record.action_count
                        for record in reversed(
                            self.prediction_action_records
                        )
                        if record.ien == self.ien
                    ),
                    1,
                )
            )
        self.pd_count_at[self.ien] = len(self.pd)
        return result


def _count_between(values: set[int], start: int, end: int) -> int:
    return sum(start <= value < end for value in values)


def main() -> None:
    limit = FUTURE_EXPERIMENT_LIMIT
    control = AttributionSelector(limit, False)
    projection = AttributionSelector(limit, True)
    control.run()
    projection.run()

    records = []
    for ien, source, candidate, partner in projection.projection_events:
        end = min(limit + 2, ien + 100)
        control_fallbacks = _count_between(
            control.fallback_at, ien, end
        )
        projection_fallbacks = _count_between(
            projection.fallback_at, ien, end
        )
        direct = ien in control.fallback_at
        records.append(
            ProjectionAttribution(
                ien=ien,
                source=source,
                candidate=candidate,
                partner=partner,
                control_action_here=control.action_counts[ien],
                projection_action_here=1,
                immediate_actions_saved=(
                    control.action_counts[ien] - 1
                ),
                control_was_fallback=direct,
                direct_fallback_removal=direct,
                fallback_occurrences_50_ien=projection_fallbacks,
                control_fallbacks_50_ien=control_fallbacks,
                indirect_fallback_difference=(
                    control_fallbacks - projection_fallbacks
                ),
                pd_growth_delta_50=(
                    control.pd_count_at.get(end - 2, len(control.pd))
                    - control.pd_count_at.get(ien, 0)
                    - (
                        projection.pd_count_at.get(
                            end - 2, len(projection.pd)
                        )
                        - projection.pd_count_at.get(ien, 0)
                    )
                ),
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "32_projection_attribution.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    direct = sum(record.direct_fallback_removal for record in records)
    indirect = sum(
        record.indirect_fallback_difference > 0 for record in records
    )
    summary = [
        "EXPERIMENT 32: PROJECTION ATTRIBUTION",
        f"limit: {limit}",
        f"projection_events: {len(records)}",
        f"direct_fallback_removals: {direct}",
        f"events_with_positive_indirect_effect: {indirect}",
        f"immediate_actions_saved: "
        + str(sum(record.immediate_actions_saved for record in records)),
        f"net_50_ien_fallback_reduction: "
        + str(sum(record.indirect_fallback_difference for record in records)),
    ]
    (OUTPUT_DIRECTORY / "32_projection_attribution_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
