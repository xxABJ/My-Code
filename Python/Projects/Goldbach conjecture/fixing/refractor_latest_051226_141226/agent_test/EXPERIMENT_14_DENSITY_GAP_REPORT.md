# Experiment 14: Density-Gap and Prediction-Causality Test

## Purpose

Experiment 13 showed that the selector often inserted missing primes below the
largest value already stored in `PD`. This action is backfill rather than
frontier advance.

Experiment 14 separates:

```text
peak(PD)            largest stored prime-like state value
dense frontier      ordinary odd-candidate position
density gap         peak(PD) - dense frontier
```

It also performs an A/B test:

- predictions enabled;
- predictions disabled.

## Result

Both modes were identical:

```text
completed IEN values:                 49999
identical pair/action trace:           True
actions with predictions:             55110
actions without predictions:          55110
maximum actions at one IEN:               35
maximum density gap:                  26690
blocked IEN:                            none
```

## Prediction causality

With predictions enabled:

```text
prediction hits: 10
```

With predictions disabled:

```text
prediction hits: 0
```

Yet:

- the selected pair for every IEN was identical;
- the number of actions was identical;
- the frontier and backfill trajectories were identical;
- no prediction changed the selector's decision.

Therefore, in the Experiment 12/14 selector, prediction storage is
observational:

```text
the expression can identify values
but it does not currently drive progress
```

That distinction is important. A future prediction may be mathematically
interesting while still being non-causal for the algorithm.

## Density-gap result

The maximum density gap observed was:

```text
26,690
```

At IEN 73738:

```text
peak(PD):            63,907
dense frontier:      37,217
density gap:         26,690
```

The current pair was completed without a backfill action:

```text
pair prime selected: 37,397
```

This means a large density gap can coexist with a completed pair. The gap is
not itself a direct blocker; it is a description of accumulated prediction
ahead of sequential state.

## Backfill usage

```text
Pair uses a prime below peak(PD) and beyond dense frontier:
14,182 cases
```

Backfilled values therefore participate repeatedly in Goldbach pair
completion.

Examples:

```text
IEN 82  -> 53
IEN 88  -> 47
IEN 92  -> 61
IEN 232 -> 131
IEN 246 -> 137
IEN 256 -> 149
IEN 688 -> 461
```

The prime used for a pair need not be the largest prediction or the current
maximum.

## What drives progress

The A/B result shows that progress was driven by:

```text
1. pair already present in PD;
2. local np1-family repair;
3. sequential odd-candidate backfill.
```

Not by storing future expression predictions.

This is a strong negative control result. It separates:

```text
pattern generation
from
decision-making
```

## What is still useful about prediction

The 10 prediction hits remain interesting structural evidence:

- an expression output matched a required future state value;
- the match occurred without reducing the number of actions;
- the same value was discovered by the dense process before it was consumed.

Prediction is therefore currently a **shadow observation** of the state
trajectory.

To become proof-relevant, it must be connected to selection:

```text
prediction -> skip or bound backfill
```

or:

```text
prediction -> prove the next required pair
```

Neither causal relationship was observed.

## What Experiment 14 rules out

It rules out the claim:

```text
Storing the expression predictions is what lets the selector complete the
current IEN.
```

It also rules out the current prediction mechanism as a backfill bound.

## What Experiment 14 does not rule out

It does not show:

- that all `np2` predictions are random;
- that the original expression has no mathematical information;
- that another selector could use predictions causally;
- that modular or partner conditions cannot make predictions actionable.

It only shows that the current selector never depends on them.

## Correct next proof question

The next proof question is:

```text
Can a predicted value replace sequential backfill?
```

To test this, a future experiment must allow predictions to enter the selector
as actions:

```text
if predicted value is prime and fills a pair:
    use it before sequential backfill
```

Then compare:

- skipped candidates;
- reduction in action count;
- errors introduced;
- maximum density gap;
- unresolved states.

But this must happen only after defining the prediction's acceptance rule.

## Mathematical status

Experiment 14 proves a finite equivalence:

```text
prediction enabled == prediction disabled
```

for:

- selected pair trace;
- action count;
- completion through 100000.

It is strong evidence that prediction is currently non-causal.

It does not prove an absence of all possible use for predictions and does not
prove Goldbach's conjecture.

## Raw files

```text
experiment_14_density_gap.py
test_experiment_14_density_gap.py
experiment_results/experiment_14/14_density_gap_predictions_enabled.csv
experiment_results/experiment_14/14_density_gap_predictions_disabled.csv
experiment_results/experiment_14/14_density_gap_predictions_enabled_summary.txt
experiment_results/experiment_14/14_density_gap_predictions_disabled_summary.txt
experiment_results/experiment_14/14_density_gap_comparison.txt
```
