# Publishable Results Tables

## Table 1 — Completion and blocked-state outcomes

| Experiment | Limit | Completed pairs | Blocked IEN |
|---|---:|---:|---:|
| Experiment 17 (causal) | 1,000,000 | 499,999 | 0 |
| Experiment 17 (control) | 1,000,000 | 499,999 | 0 |
| Experiment 37 fallback audit | 250,000 | 1,641 fallback states audited | None |

Source:

- `experiment_results/experiment_17/17_million_scale_summary.txt`
- `experiment_results/experiment_37/37_fallback_termination_summary.txt`

## Table 2 — Action and state reductions

| Comparison | Action delta | Action delta (%) | PD/state delta |
|---|---:|---:|---:|
| Exp 26: control vs expression-first | 380 | 0.277486% | 198 fewer PD values |
| Exp 31: control vs projection | 425 | 0.311209% | 43 fewer PD values |
| Exp 17: control vs causal (1M) | 330 | 0.060891% | 235 fewer PD values |

Source:

- `experiment_results/experiment_26/26_expression_priority_summary.txt`
- `experiment_results/experiment_31/31_projection_selector_summary.txt`
- `experiment_results/experiment_17/17_million_scale_summary.txt`

## Table 3 — Fallback profile and stress diagnostics

| Metric | Value |
|---|---:|
| Genuine fallback states audited (Exp 37) | 1,641 |
| Counterexamples found (Exp 37) | 0 |
| Maximum scan actions (Exp 37) | 474 |
| Maximum certification latency (Exp 38) | 0 |
| States with positive latency (Exp 38) | 0 |
| Structural classes audited (Exp 39) | 21 |
| Classes with positive latency (Exp 39) | 0 |

Source:

- `experiment_results/experiment_37/37_fallback_termination_summary.txt`
- `experiment_results/experiment_38/38_cq1_certification_latency_summary.txt`
- `experiment_results/experiment_39/39_cq1_quantifier_stress_summary.txt`

## Table 4 — Bound checks and theorem-gap checklist

| Item | Status |
|---|---|
| `log^2` fallback bound | Failed |
| `sqrt` fallback bound | Failed |
| Half-interval bound | Held |
| DQ1 | Pass |
| DQ2 | Partial |
| DQ3 | Open |
| DQ4 | Partial |

Source:

- `experiment_results/experiment_28/28_fallback_bound_summary.txt`
- `CQ1_DISCHARGE_CHECKLIST.md`
- `GO_NO_GO_THEOREM_VERDICT.md`
