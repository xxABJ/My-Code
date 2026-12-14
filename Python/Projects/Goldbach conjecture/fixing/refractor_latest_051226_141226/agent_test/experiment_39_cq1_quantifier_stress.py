import csv
from dataclasses import asdict, dataclass
from pathlib import Path


INPUT_37 = (
    Path(__file__).parent
    / "experiment_results"
    / "experiment_37"
    / "37_fallback_termination_records.csv"
)
INPUT_38 = (
    Path(__file__).parent
    / "experiment_results"
    / "experiment_38"
    / "38_cq1_certification_latency.csv"
)
OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_39"


@dataclass
class QuantifierStressRecord:
    ien: int
    position_profile: str
    gap_class: str
    action_class: str
    half_gap_class: str
    certification_latency: int
    class_key: str


@dataclass
class QuantifierClassSummary:
    class_key: str
    position_profile: str
    gap_class: str
    action_class: str
    half_gap_class: str
    states: int
    zero_latency_states: int
    positive_latency_states: int
    max_latency: int


def _gap_class(value: int) -> str:
    if value == 0:
        return "gap_0"
    if value < 100:
        return "gap_1_99"
    if value < 1000:
        return "gap_100_999"
    return "gap_1000_plus"


def _action_class(value: int) -> str:
    if value <= 24:
        return "actions_1_24"
    if value <= 99:
        return "actions_25_99"
    if value <= 199:
        return "actions_100_199"
    return "actions_200_plus"


def _half_gap_class(ien: int, left: int) -> str:
    half_gap = abs(ien // 2 - left)
    if half_gap <= 99:
        return "half_gap_0_99"
    if half_gap <= 999:
        return "half_gap_100_999"
    if half_gap <= 4999:
        return "half_gap_1000_4999"
    return "half_gap_5000_plus"


def main() -> None:
    with INPUT_37.open(encoding="utf-8", newline="") as stream:
        rows37 = {
            int(row["ien"]): row for row in csv.DictReader(stream)
        }
    with INPUT_38.open(encoding="utf-8", newline="") as stream:
        rows38 = list(csv.DictReader(stream))

    records = []
    for row38 in rows38:
        ien = int(row38["ien"])
        row37 = rows37[ien]
        gap = int(row37["start_peak"]) - int(row37["start_dense_frontier"])
        action_count = int(row37["scan_actions_required"])
        left = int(row37["final_pair_left"])
        position_profile = row38["position_profile"]
        gap_class = _gap_class(gap)
        action_class = _action_class(action_count)
        half_gap_class = _half_gap_class(ien, left)
        class_key = "|".join(
            (position_profile, gap_class, action_class, half_gap_class)
        )
        records.append(
            QuantifierStressRecord(
                ien=ien,
                position_profile=position_profile,
                gap_class=gap_class,
                action_class=action_class,
                half_gap_class=half_gap_class,
                certification_latency=int(row38["certification_latency"]),
                class_key=class_key,
            )
        )

    grouped = {}
    for record in records:
        key = record.class_key
        if key not in grouped:
            grouped[key] = []
        grouped[key].append(record)

    summaries = []
    for key, items in grouped.items():
        first = items[0]
        latencies = [item.certification_latency for item in items]
        zero = sum(latency == 0 for latency in latencies)
        positive = sum(latency > 0 for latency in latencies)
        summaries.append(
            QuantifierClassSummary(
                class_key=key,
                position_profile=first.position_profile,
                gap_class=first.gap_class,
                action_class=first.action_class,
                half_gap_class=first.half_gap_class,
                states=len(items),
                zero_latency_states=zero,
                positive_latency_states=positive,
                max_latency=max(latencies),
            )
        )
    summaries.sort(key=lambda summary: summary.class_key)

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIRECTORY / "39_cq1_quantifier_stress_records.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(records[0])))
        writer.writeheader()
        writer.writerows(asdict(record) for record in records)
    with (OUTPUT_DIRECTORY / "39_cq1_quantifier_stress_classes.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=list(asdict(summaries[0])))
        writer.writeheader()
        writer.writerows(asdict(summary) for summary in summaries)

    classes_with_positive_latency = sum(
        summary.positive_latency_states > 0 for summary in summaries
    )
    summary_lines = [
        "EXPERIMENT 39: CQ1 QUANTIFIER STRESS",
        f"fallback_states: {len(records)}",
        f"structural_classes: {len(summaries)}",
        f"classes_with_positive_latency: {classes_with_positive_latency}",
        f"states_with_positive_latency: "
        + str(sum(record.certification_latency > 0 for record in records)),
        f"maximum_class_latency: {max(summary.max_latency for summary in summaries)}",
        f"largest_class_size: {max(summary.states for summary in summaries)}",
    ]
    (OUTPUT_DIRECTORY / "39_cq1_quantifier_stress_summary.txt").write_text(
        "\n".join(summary_lines) + "\n", encoding="utf-8"
    )
    print("\n".join(summary_lines))


if __name__ == "__main__":
    main()
