# Experiment 05: Consecutive State-Difference Analysis

## Question

Experiment 04 rejected the idea that prediction distance is the next-prime
gap plus a small correction.

Experiment 05 asks a broader question:

> Does the original expression follow a repeating transition between consecutive
> states?

## State differences recorded

For each transition, the experiment recorded:

```text
delta_pair
delta_odd_part
delta_f
delta_np1
delta_np2
delta_frontier
```

and:

```text
np2 - current_frontier
```

The IEN step itself was always `2`.

## Result

```text
Transitions measured:                498
Unique complete delta signatures:    462
```

Only a few complete signatures repeated, and the largest repetition count was
3. Therefore, 92.8% of the transitions had a unique complete signature.

This does not support a simple repeating finite state-difference rule in the
tested range.

## Most frequent signatures

Examples of the most frequently repeated full signatures were:

```text
(delta_pair, delta_odd_part, delta_f,
 delta_np1, delta_np2, delta_frontier)

(2, -44, 4, 48, -46, 0)       repeated 3 times
(-2, -216, -4, 212, -210, 0) repeated 3 times
(2, 218, 4, -214, 216, 0)     repeated 3 times
```

The repeated examples are not a compact progression. They occur at a high
level of variation in `delta_np1` and `delta_np2`.

## Why this failed

The proposed experiment assumed that the machine might have a local transition
law:

```text
state_next - state_current = recurring pattern
```

The data instead shows that:

1. `odd_part(ien)` varies sharply.
2. `np1` and `np2` inherit that variation.
3. The active pair changes irregularly when a new pair becomes available.
4. The frontier changes only when an odd candidate advances.
5. Those changes combine to produce almost one unique signature per step.

This does not mean the formula is random. It means a first-order difference
table is not sufficient to reveal a simple repeated rule.

## Branch limitation

All 498 measured transitions used:

```text
SMALLER_OR_EQUAL
```

The BIGGER branch was not reached in this particular state path. Therefore, the
state-difference conclusion applies to the tested SMALLER trajectory only.

## `np2 - frontier` observation

Common offsets included:

```text
-2, 0, 4, 6, 10, 16, 22, 30, 46, 58, 112, 196
```

Many offsets appeared repeatedly, but the full state differences around them
did not collapse into a small recurrent machine.

This preserves a narrower possible question:

```text
Are these offsets organized by modulo 6?
```

## What to do next

Do not continue layering more unrestricted state corrections.

Return to the saved checkpoint:

```text
CHECKPOINT_1.1.1_PREDICTION_MOD6_PATH.md
experiment_results/checkpoint_1.1.1_prediction_mod6_path/
```

and test the specific modular branch:

1. `np2 mod 6`
2. `np2 - 2 mod 6`
3. `frontier mod 6`
4. `prediction - frontier mod 6`
5. next-prime-gap classes modulo 6

This is now better justified than searching for arbitrary full-state
differences because 55.2% of Experiment 04 residuals were multiples of 3, but
the distribution was not exclusively composed of such values.

## Mathematical status

Experiment 05 rejected a simple repeated first-difference law through the
measured range.

It did not prove:

- that no higher-order law exists;
- that the BIGGER branch has the same behavior;
- that the expression is random;
- or that the expression proves a Goldbach result.

It narrowed the next investigation to a modular property already preserved at
Checkpoint 01.

## Raw files

```text
experiment_05_state_differences.py
test_experiment_05_state_differences.py
experiment_results/experiment_05/05_state_differences.csv
experiment_results/experiment_05/05_state_differences_summary.txt
```
