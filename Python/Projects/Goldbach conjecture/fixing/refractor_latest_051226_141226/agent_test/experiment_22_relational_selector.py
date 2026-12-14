import csv
from dataclasses import asdict, dataclass
from itertools import combinations
from pathlib import Path

from experiment_defaults import FUTURE_EXPERIMENT_LIMIT


INPUT = (
    Path(__file__).parent
    / "experiment_results"
    / "experiment_21"
    / "21_dominant_state_features.csv"
)
OUTPUT_DIRECTORY = Path(__file__).parent / "experiment_results" / "experiment_22"


@dataclass
class RelationalRule:
    predicates: str
    true_positives: int
    false_positives: int
    precision: float
    recall: float
    false_negative_count: int


def _as_row(raw: dict[str, str]) -> dict:
    numeric = {
        key: (
            value
            if key in {"source", "dominant_class"}
            else value == "True"
            if key in {"prediction_below_peak"}
            else int(value)
        )
        for key, value in raw.items()
    }
    return numeric


def _predicate_library():
    return {
        "source_np1": lambda r: r["source"] == "np1",
        "source_np1_minus_2": lambda r: r["source"] == "np1-2",
        "source_np2": lambda r: r["source"] == "np2",
        "source_np2_minus_2": lambda r: r["source"] == "np2-2",
        "gap_zero": lambda r: r["density_gap"] == 0,
        "gap_positive": lambda r: r["density_gap"] > 0,
        "hole_zero": lambda r: r["prediction_hole_index"] == 0,
        "hole_le_1": lambda r: r["prediction_hole_index"] <= 1,
        "hole_le_2": lambda r: r["prediction_hole_index"] <= 2,
        "hole_nonzero": lambda r: r["prediction_hole_index"] > 0,
        "prediction_below_peak": lambda r: r["prediction_below_peak"],
        "prediction_above_dense": lambda r: r["prediction"] > r["dense_frontier"],
        "prediction_below_dense": lambda r: r["prediction"] < r["dense_frontier"],
        "partner_below_dense": lambda r: r["partner"] < r["dense_frontier"],
        "active_below_prediction": lambda r: r["active_pair"] < r["prediction"],
        "active_below_partner": lambda r: r["active_pair"] < r["partner"],
        "prediction_is_smaller_side": lambda r: r["prediction"] < r["partner"],
        "f_below_ien": lambda r: r["f"] < r["source_ien"],
        "f_above_ien": lambda r: r["f"] > r["source_ien"],
        "np1_positive": lambda r: r["np1"] > 0,
        "np2_positive": lambda r: r["np2"] > 0,
        "prediction_mod6_1": lambda r: r["prediction_mod_6"] == 1,
        "prediction_mod6_5": lambda r: r["prediction_mod_6"] == 5,
        "partner_mod6_1": lambda r: r["partner_mod_6"] == 1,
        "partner_mod6_5": lambda r: r["partner_mod_6"] == 5,
        "prediction_exceeds_np1": lambda r: r["prediction"] > r["np1"],
        "prediction_equals_np1": lambda r: r["prediction"] == r["np1"],
        "prediction_equals_np1_minus_2": lambda r: r["prediction"] == r["np1"] - 2,
        "prediction_equals_np2": lambda r: r["prediction"] == r["np2"],
        "prediction_equals_np2_minus_2": lambda r: r["prediction"] == r["np2"] - 2,
    }


def _evaluate_rules(rows):
    predicates = _predicate_library()
    dominant_total = sum(
        row["dominant_class"] == "CAUSAL_DOMINANT" for row in rows
    )
    rules = []
    names = list(predicates)
    for width in (1, 2, 3):
        for chosen in combinations(names, width):
            selected = [
                row
                for row in rows
                if all(predicates[name](row) for name in chosen)
            ]
            if not selected:
                continue
            true_positive = sum(
                row["dominant_class"] == "CAUSAL_DOMINANT"
                for row in selected
            )
            false_positive = len(selected) - true_positive
            rules.append(
                RelationalRule(
                    predicates=" AND ".join(chosen),
                    true_positives=true_positive,
                    false_positives=false_positive,
                    precision=true_positive / len(selected),
                    recall=true_positive / dominant_total,
                    false_negative_count=dominant_total - true_positive,
                )
            )
    return sorted(
        rules,
        key=lambda rule: (
            -rule.precision,
            -rule.true_positives,
            rule.false_positives,
            -rule.recall,
        ),
    )


def main() -> None:
    with INPUT.open(encoding="utf-8", newline="") as stream:
        rows = [_as_row(row) for row in csv.DictReader(stream)]
    rules = _evaluate_rules(rows)
    reliable = [
        rule
        for rule in rules
        if rule.false_positives == 0 and rule.true_positives > 0
    ]
    top_balanced = sorted(
        rules,
        key=lambda rule: (
            -(rule.precision * rule.recall),
            -rule.precision,
            -rule.true_positives,
        ),
    )[:25]
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    for name, selected in (
        ("22_relational_rules.csv", rules[:500]),
        ("22_reliable_rules.csv", reliable[:500]),
        ("22_balanced_rules.csv", top_balanced),
    ):
        with (OUTPUT_DIRECTORY / name).open(
            "w", newline="", encoding="utf-8"
        ) as stream:
            writer = csv.DictWriter(
                stream,
                fieldnames=list(asdict(selected[0])),
            )
            writer.writeheader()
            writer.writerows(asdict(rule) for rule in selected)
    summary = [
        "EXPERIMENT 22: RELATIONAL SELECTOR",
        f"future_limit: {FUTURE_EXPERIMENT_LIMIT}",
        f"states: {len(rows)}",
        f"dominant_states: "
        + str(sum(row["dominant_class"] == "CAUSAL_DOMINANT" for row in rows)),
        f"candidate_rules: {len(rules)}",
        f"perfect_precision_rules: {len(reliable)}",
        f"best_reliable_rule: "
        + (str(reliable[0]) if reliable else "none"),
        f"best_balanced_rule: "
        + (str(top_balanced[0]) if top_balanced else "none"),
    ]
    (OUTPUT_DIRECTORY / "22_relational_selector_summary.txt").write_text(
        "\n".join(summary) + "\n", encoding="utf-8"
    )
    print("\n".join(summary))


if __name__ == "__main__":
    main()
