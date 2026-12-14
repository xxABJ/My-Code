# Cq-1 Dependency Audit

## Purpose

Audit what parts of `Cq-1` are already supported by machine semantics and
computed evidence, versus what still needs external theorem strength.

## Cq-1 (from `CQ_MINIMAL_FORMALIZATION.md`)

```text
During fallback, for any odd prime q <= current scan frontier,
either:
  (a) q has been admitted to PD, or
  (b) a known-pair/local-repair certification involving q is immediately
      available at that iteration.
```

## Computed audit from Experiment 37 records

Source:

```text
experiment_results/experiment_37/37_fallback_termination_records.csv
```

Counts over 1641 fallback states:

```text
both final-pair primes below start_odd_candidate: 0
one below start and one in scan interval:         1638
both in scan interval:                               3
both partners reachable by termination step:      1641
max partner reach step:                            474
```

Interpretation of these counts:

1. In all observed fallback states, completion happened only after scan reached
   enough frontier to make the final pair machine-visible.
2. Most completions are mixed-position (one previously available + one scanned).
3. This strongly matches the operational shape needed by Cq-1.

Experiment 38 confirmed the same boundary with an explicit latency variable:

```text
max_certification_latency: 0
states_with_zero_latency: 1641
states_with_positive_latency: 0
```

So in all observed fallback states, completion happened exactly when the later
pair member became scan-reachable.

Experiment 39 added structural-class quantifier stress:

```text
fallback states: 1641
structural classes: 21
classes with positive latency: 0
states with positive latency: 0
maximum class latency: 0
largest class size: 486
```

So the zero-latency behavior remained uniform across all observed structural
classes in this audit.

## Top hard fallback states (by scan_actions_required)

Format:

```text
IEN,scan_actions,start_odd_candidate,final_left,final_right,partner_reach_step
```

```text
160304,474,80781,78577,81727,474
247318,332,123639,123017,124301,332
164376,289,85093,78707,85669,289
192424,281,96261,95603,96821,281
210962,276,106131,104281,106681,276
```

## Dependency classification

### Internal (machine-level) parts

1. Scan monotonicity/fairness over odd candidates.
2. Immediate post-admission certification checks (`known_pair`, `local_repair`).
3. Pair completion trigger once certifiable state is reached.

### Still open / external-strength part

The universal guarantee that every required prime complement reaches
admitted-or-certifiable status in all fallback states, not only observed ones.

This is the remaining theorem burden behind Cq-1.

## Current proof-track consequence

```text
Data support: strong finite operational alignment with Cq-1
Universal derivation from O1/O2/O3 alone: not proved
```

So Cq-1 remains a conditional bridge, not yet a discharged theorem lemma.

Discharge criteria are defined in:

```text
CQ1_DISCHARGE_CHECKLIST.md
```
