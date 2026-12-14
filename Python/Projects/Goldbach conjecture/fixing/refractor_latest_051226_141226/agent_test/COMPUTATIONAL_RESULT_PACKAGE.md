# Computational Result Package

## 1) Problem statement and scope

This package reports finite computational results for the state-machine
Goldbach workflow and its proof-obligation diagnostics.

Scope:

1. deterministic completion behavior in tested ranges;
2. action/state efficiency deltas from expression and projection policies;
3. fallback-behavior diagnostics tied to theorem-gap tracking.

## 2) Machine definition (operational)

For each even `IEN`, the machine executes:

```text
expression output
    -> known pair
        -> local repair
            -> fallback scan
```

Fallback scan increments odd candidates in `+2` steps until pair completion or
exhaustion for the current `IEN`.

## 3) Experimental protocol

Primary reproducibility runs for this package:

```text
python experiment_17_million_scale.py
python experiment_26_expression_priority.py
python experiment_31_projection_selector.py
python experiment_37_fallback_termination_claim.py
python experiment_38_cq1_certification_latency.py
python experiment_39_cq1_quantifier_stress.py
python experiment_28_fallback_bound.py
```

## 4) Core results

From `experiment_results/experiment_17/17_million_scale_summary.txt`:

```text
limit: 1000000
causal_completed_pairs: 499999
control_completed_pairs: 499999
causal_blocked_ien: 0
control_blocked_ien: 0
final_action_reduction: 330
```

From `experiment_results/experiment_26/26_expression_priority_summary.txt`:

```text
limit: 250000
control_vs_expression_first_action_delta: 380
expression_only_vs_control_action_delta: 380
```

From `experiment_results/experiment_31/31_projection_selector_summary.txt`:

```text
limit: 250000
action_reduction: 425
pd_value_reduction: 43
projection_actions: 373
fallback_occurrences: 1767 -> 1680
```

From `experiment_results/experiment_37/37_fallback_termination_summary.txt`:

```text
limit: 250000
fallback_states_checked: 1641
counterexamples: 0
maximum_scan_actions: 474
blocked_ien: None
```

From `experiment_results/experiment_38/38_cq1_certification_latency_summary.txt`:

```text
fallback_states: 1641
max_certification_latency: 0
states_with_zero_latency: 1641
states_with_positive_latency: 0
```

From `experiment_results/experiment_39/39_cq1_quantifier_stress_summary.txt`:

```text
fallback_states: 1641
structural_classes: 21
classes_with_positive_latency: 0
states_with_positive_latency: 0
maximum_class_latency: 0
```

From `experiment_results/experiment_28/28_fallback_bound_summary.txt`:

```text
max_dense_advance: 948
all_bounded_by_log2: False
all_bounded_by_sqrt: False
all_bounded_by_half_interval: True
```

## 5) Limitations and non-claims

This package does **not** claim:

1. a universal proof of Goldbach's conjecture;
2. a universal fallback-completion theorem;
3. an unconditional theorem replacing fallback.

The theorem-track verdict remains:

```text
NO-GO for unconditional proof claim at current gate status.
```

## 6) Reproducibility appendix

Machine-readable claim bundle:

```text
computational_claims.json
```

Derived numerical appendix:

```text
THEOREM_NUMERICAL_APPENDIX.md
```

Publication-ready result tables:

```text
PUBLISHABLE_RESULTS_TABLES.md
```

One-page narrative summary:

```text
PUBLISHABLE_EXECUTIVE_SUMMARY_ONE_PAGE.md
```

## Release boundary statement

This is a finite computational verification and research package with explicit
limits and reproducible artifacts.

It is **not** a proof package.
