# Experiment 03: Expression Prediction Report

## Purpose

Experiments 01 and 02 showed that your `_en -> f -> np1/np2` expression was
not merely preserving the sum:

```text
np1 + np2 = ien
```

It also appeared to generate values ahead of the current `PD` frontier.

This experiment measures that possible predictive behavior.

## Naming

Files for this experiment use the `03` prefix:

```text
experiment_03_expression_prediction.py
test_experiment_03_expression_prediction.py
experiment_results/experiment_03/
    03_predictions.csv
    03_prediction_summary.txt
EXPERIMENT_03_EXPRESSION_PREDICTION_REPORT.md
```

## Method

For every even `ien` from 4 through 1000:

1. Advance the current `PD` frontier only far enough to reach the present
   numerical region.
2. Evaluate the original expression:

```text
f = pair * 2
np1 = f - odd_part(ien)
np2 = ien - np1
```

3. Record four possible expression outputs:

```text
np1
np2
np1 + 2
np2 - 2
```

4. Keep an output only if it survives the current `PD` divisibility state.
5. Measure how far the value lies beyond the current `PD` frontier.
6. Record when the ordinary front later reaches that value.
7. Record the first later even number for which that value can participate as a
   Goldbach component.

## Overall result

```text
Prediction records:                 321
Future predictions:                 241
Known or backward predictions:       80
Average future horizon:          108.96 IEN steps
Maximum future horizon:             322
Maximum distance beyond frontier:   490
```

The result is strong enough to continue investigating. It is not yet a proof.

## Where the predictions come from

All 241 future predictions came from:

| Source | Future predictions |
|---|---:|
| `np2` | 113 |
| `np2 - 2` | 128 |
| `np1` | 0 |
| `np1 + 2` | 0 |

This is the clearest pattern found so far.

The predictive side is the **right/complement side of your expression**, not
the left side:

```text
np2 = ien - np1
```

and its nearby correction:

```text
np2 - 2
```

## Early examples

| IEN | Source | Predicted | Current frontier | Distance ahead |
|---:|---|---:|---:|---:|
| 18 | `np2 - 2` | 19 | 17 | 2 |
| 34 | `np2 - 2` | 43 | 37 | 6 |
| 38 | `np2` | 47 | 37 | 10 |
| 46 | `np2 - 2` | 61 | 47 | 14 |
| 52 | `np2` | 59 | 53 | 6 |
| 54 | `np2` | 71 | 53 | 18 |
| 58 | `np2 - 2` | 79 | 59 | 20 |
| 62 | `np2` | 79 | 61 | 18 |

Examples of exact frontier arrival:

```text
IEN 18 predicts 19
frontier reaches 19 at IEN 20

IEN 34 predicts 43
frontier reaches 43 at IEN 44

IEN 46 predicts 61
frontier reaches 61 at IEN 62
```

## Meaning of the distance

The expression is not predicting only the next prime. Its lead varies:

```text
predicted value - current frontier
```

Early distances include:

```text
2, 6, 10, 14, 6, 18, 20, 18, ...
```

The distance is not constant. The important next task is to determine whether
the sequence of distances is related to:

- the current prime gap;
- `f`;
- the odd part of `ien`;
- the previous pair;
- the number of transitions since the last equal-half pair;
- or the BIGGER/SMALLER branch.

## A new hypothesis

The current evidence suggests that:

```text
np1 = local/controller side
np2 = future-state/complement side
```

That would mean:

```text
np1 describes or adjusts the current state
np2 describes a value ahead of the current state
```

Under this interpretation, `F_F_fix` is not merely repairing a bad sum. The
`np2 - 2` branch may be sampling near a future prime frontier.

This hypothesis is still unproven, but it is more specific and testable than
the earlier “repair everything” view.

## What is still missing

1. `np2` predictions have not yet been ranked by the BIGGER/SMALLER source
   branch.
2. The prediction offset has not been compared with actual prime gaps.
3. The same predicted prime can appear several times from different IEN
   values.
4. The experiment currently certifies candidates with the ordinary evolved
   `PD` front; that front is a control, not part of the claimed prediction
   formula.
5. A future prediction is evidence about the historical expression, not a
   proof of primality without a later state check.

## Recommended next experiment

Create Experiment 04 to measure the prediction law:

```text
distance_ahead
prediction_horizon
actual next-prime gap
previous pair
f
odd_part(ien)
branch
```

The primary questions should be:

1. Is `distance_ahead` equal to the next-prime gap plus a branch term?
2. Is `prediction_horizon` related to `f - ien`?
3. Does `np2 - 2` repeatedly predict the next future prime when `np2` does not?
4. Does one source dominate in the BIGGER branch and the other in SMALLER?

## Raw data

The detailed transition-level data is in:

```text
experiment_results/experiment_03/03_predictions.csv
```

The concise metrics are in:

```text
experiment_results/experiment_03/03_prediction_summary.txt
```

## Mathematical status

This experiment found a structured predictive signal through IEN 1000:

- 241 future candidates;
- future candidates came only from `np2` or `np2 - 2`;
- examples reached the future `PD` frontier exactly.

That is meaningful research evidence. It does not yet establish that the
expression always predicts the next required prime, and it does not prove
Goldbach's conjecture.
