import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from statistics import median


INPUT = (
    Path(__file__).parent
    / "experiment_results"
    / "experiment_37"
    / "37_fallback_termination_records.csv"
)
OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_38"


@dataclass
class CertificationLatencyRecord:
    ien: int
    start_odd_candidate: int
    scan_actions_required: int
    final_pair_left: int
    final_pair_right: int
    left_reach_step: int
    right_reach_step: int
    partner_reach_step: int
    certification_latency: int
    position_profile: str


def _reach_step(start_odd_candidate: int, value: int) -> int:
    if value < start_odd_candidate:
        return 0
    return ((value - start_odd_candidate) // 2) + 1


def _position_profile(
    start_odd_candidate: int, left: int, right: int
) -> str:
    left_scan = left >= start_odd_candidate
    right_scan = right >= start_odd_candidate
    if left_scan and right_scan:
        return "both_scan_interval"
    if not left_scan and not right_scan:
        return "both_below_start"
    return "one_below_one_scan"


def main() -> None:
    with INPUT.open(encoding="utf-8", newline="") as stream:
        source = list(csv.DictReader(stream))

    records = []
    for row in source:
        start = int(row["start_odd_candidate"])
        actions = int(row["scan_actions_required"])
        left = int(row["final_pair_left"])
        right = int(row["final_pair_right"])
        left_step = _reach_step(start, left)
        right_step = _reach_step(start, right)
        partner_step = max(left_step, right_step)
        records.append(
            CertificationLatencyRecord(
                ien=int(row["ien"]),
                start_odd_candidate=start,
                scan_actions_required=actions,
                final_pair_left=left,
                final_pair_right=right,
                left_reach_step=left_step,
                right_reach_step=right_step,
                partner_reach_step=partner_step,
                certification_latency=actions - partner_step,
                position_profile=_position_profile(start, left, right),
            )
        )

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "38_cq1_certification_latency.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)

    latencies = [record.certification_latency for record in records]
    profile_counts = {}
    for record in records:
        profile_counts[record.position_profile] = (
            profile_counts.get(record.position_profile, 0) + 1
        )
    max_actions = max(records, key=lambda record: record.scan_actions_required)
    summary = [
        "EXPERIMENT 38: CQ1 CERTIFICATION LATENCY",
        f"fallback_states: {len(records)}",
        f"max_scan_actions: {max_actions.scan_actions_required}",
        f"max_scan_actions_ien: {max_actions.ien}",
        f"max_partner_reach_step: {max(record.partner_reach_step for record in records)}",
        f"max_certification_latency: {max(latencies)}",
        f"median_certification_latency: {median(latencies)}",
        f"states_with_zero_latency: {sum(latency == 0 for latency in latencies)}",
        f"states_with_positive_latency: {sum(latency > 0 for latency in latencies)}",
        f"position_profiles: {dict(sorted(profile_counts.items()))}",
    ]
    (OUTPUT_DIRECTORY / "38_cq1_certification_latency_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
