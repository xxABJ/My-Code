# Submission Copy (Ready to Share)

## Title

Deterministic State-Machine Verification for Goldbach Pair Completion:
Finite Computational Results and Conditional Theorem Scaffold

## Abstract

We report a deterministic state-machine framework for finite computational
verification around Goldbach pair completion, together with a formal
proof-obligation audit of its fallback mechanism. Across tested ranges, the
machine completed all even targets through 1,000,000 with no blocked states in
the final million-scale run. Policy refinements improved work metrics:
expression-first transitions reduced actions versus control (380 actions saved
through 250,000), and a bounded six-point projection block provided additional
reductions (425 actions saved, 43 fewer retained PD values through 250,000).

To isolate the proof gap, we audited genuine fallback states (1,641 cases
through 250,000) and found zero finite-range counterexamples. Additional
certification-latency and structural-class stress diagnostics showed zero
positive-latency cases under the tested policy partitions. However, simple
global fallback bounds (`log^2`, `sqrt`) were empirically violated, and the
universal fallback-completion theorem remains unproved.

The resulting contribution is a strong, reproducible finite computational
verification package and a transparent conditional-theorem scaffold, not an
unconditional proof of Goldbach's conjecture.

## One-Page Executive Summary

### What was done

We developed and evaluated a deterministic state-machine workflow:

```text
expression output -> known pair -> local repair -> fallback scan
```

We also tracked formal proof obligations (DQ1–DQ4) to separate computational
success from theorem-level claims.

### Main outcomes

1. Million-scale completion:
   - both causal and control modes completed every tested even `IEN` through
     1,000,000;
   - no blocked state in the final million-scale run.

2. Efficiency gains:
   - expression-first policy reduced actions versus control through 250,000;
   - six-point projection selector added further action and state reductions.

3. Fallback audit:
   - 1,641 genuine fallback states audited through 250,000;
   - zero finite-range counterexamples observed.

4. Fallback stress diagnostics:
   - certification latency max = 0 in audited fallback states;
   - structural-class stress (21 classes) showed zero positive-latency classes.

### Proof boundary

The universal theorem required for an unconditional proof remains open:

```text
For every valid fallback state, fallback must terminate with a prime pair.
```

Current theorem gate status:

```text
V1: partial
V2: open
V3: partial
```

Therefore:

```text
NO-GO for unconditional proof claim at this stage.
```

## Key Results Tables

### Table A — Completion and blocked-state outcomes

| Experiment | Limit | Completed pairs | Blocked IEN |
|---|---:|---:|---:|
| Experiment 17 (causal) | 1,000,000 | 499,999 | 0 |
| Experiment 17 (control) | 1,000,000 | 499,999 | 0 |
| Experiment 37 fallback audit | 250,000 | 1,641 fallback states audited | None |

### Table B — Action and state reductions

| Comparison | Action delta | Action delta (%) | PD/state delta |
|---|---:|---:|---:|
| Exp 26: control vs expression-first | 380 | 0.277486% | 198 fewer PD values |
| Exp 31: control vs projection | 425 | 0.311209% | 43 fewer PD values |
| Exp 17: control vs causal (1M) | 330 | 0.060891% | 235 fewer PD values |

### Table C — Fallback diagnostics

| Metric | Value |
|---|---:|
| Genuine fallback states audited (Exp 37) | 1,641 |
| Counterexamples found (Exp 37) | 0 |
| Maximum scan actions (Exp 37) | 474 |
| Maximum certification latency (Exp 38) | 0 |
| States with positive latency (Exp 38) | 0 |
| Structural classes audited (Exp 39) | 21 |
| Classes with positive latency (Exp 39) | 0 |

### Table D — Bound checks and theorem-gap checklist

| Item | Status |
|---|---|
| `log^2` fallback bound | Failed |
| `sqrt` fallback bound | Failed |
| Half-interval bound | Held |
| DQ1 | Pass |
| DQ2 | Partial |
| DQ3 | Open |
| DQ4 | Partial |

## Claim Boundary (must stay explicit)

```text
This is a finite computational verification package with conditional theorem
scaffolding. It is not an unconditional proof of Goldbach's conjecture.
```

## Reproducibility Command Block

Run from the `agent_test` directory:

```text
python experiment_17_million_scale.py
python experiment_26_expression_priority.py
python experiment_31_projection_selector.py
python experiment_37_fallback_termination_claim.py
python experiment_38_cq1_certification_latency.py
python experiment_39_cq1_quantifier_stress.py
python experiment_28_fallback_bound.py
```

## Source Packet

- `COMPUTATIONAL_RESULT_PACKAGE.md`
- `PUBLISHABLE_RESULTS_TABLES.md`
- `REPRODUCIBILITY_AUDIT_PATH_B.md`
- `computational_claims.json`
- `THEOREM_NUMERICAL_APPENDIX.md`
- `GO_NO_GO_THEOREM_VERDICT.md`
