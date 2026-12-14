# Checkpoint 6.1.1: Fallback Termination Formalization

## Branch identity

```text
6 = fallback-termination proof branch
1 = first formal revision
1 = primary branch
```

## Purpose

Convert the open proof-gap statement into a strict, machine-checkable claim:

```text
For every genuine fallback state, the fallback scan
reaches a valid pair before scan exhaustion.
```

## Genuine fallback state definition

A state is classified as genuine fallback when all of the following hold at the
start of `IEN`:

1. no known pair in current PD;
2. no immediate local repair;
3. no immediately valid expression output.

Only these states are audited by Experiment 37.

## Included experiment

```text
Experiment 37: fallback-termination claim audit
```

## Machine-checkable artifacts

```text
37_fallback_termination_records.csv
37_fallback_termination_counterexamples.csv
37_fallback_termination_summary.txt
```

The counterexample file is always emitted with a fixed schema. If any row
appears there, the claim fails for that `IEN` under the tested policy.

## Frozen data

```text
experiment_results/checkpoint_6.1.1_fallback_termination_formalization/
```

## Status

```text
Claim formalization: completed
Machine-checkable counterexample structure: completed
Universal mathematical proof: still open
```
