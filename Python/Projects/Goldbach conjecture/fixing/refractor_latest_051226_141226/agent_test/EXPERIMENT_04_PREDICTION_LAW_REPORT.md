# Experiment 04: Prediction-Law Test

## Hypothesis

Experiment 03 observed that `np2` and `np2 - 2` could produce values ahead of
the current prime frontier.

The hypothesis for Experiment 04 was:

```text
distance_ahead = next_prime_gap + branch_term
```

If `branch_term` repeatedly followed from `f`, the odd part of `ien`, the active
pair, or the BIGGER/SMALLER branch, the original expression could be turned into
a testable transition law.

## State recorded

For each future prediction, the experiment recorded:

```text
ien
source
branch
active pair
odd_part(ien)
f
f - ien
current frontier
predicted value
distance_ahead
next prime
next-prime gap
residual_after_gap
prediction horizon
```

## Result

```text
Future predictions:                  241
Predictions in SMALLER OR EQUAL:     241
Predictions in BIGGER:                  0

distance_ahead == next_prime_gap:       7
Fraction:                            2.9%

np2 predictions:                    113
np2 - 2 predictions:                128
```

Therefore, the simple proposed law fails in this model:

```text
distance_ahead = next_prime_gap + branch_term
```

Only 7 of 241 future predictions had zero residual.

## Residuals

The most common residuals were:

| Residual after next-prime gap | Count |
|---:|---:|
| 0 | 7 |
| 36 | 6 |
| 66 | 6 |
| 18 | 5 |
| 42 | 5 |
| 2 | 4 |
| 6 | 4 |
| 12 | 4 |
| 30 | 4 |
| 60 | 4 |

Several residuals are even and some are multiples of 6, but none occurs
frequently enough to justify a law. The residual distribution is broad.

## Branch result

All measured future predictions occurred in:

```text
SMALLER OR EQUAL
```

The recorder produced no future prediction in the BIGGER branch through IEN
1000.

This narrows the next question:

```text
Is the predictive behavior a SMALLER-branch phenomenon?
```

It also means the experiment does not justify a statement about the BIGGER
branch yet.

## Source result

The two sources remain balanced:

```text
np2:       113
np2 - 2:   128
```

This supports investigating a relation between the two rather than treating
`np2 - 2` as an unrelated repair.

## What failed

The proposed explanation that prediction distance is:

```text
next-prime gap + a small stable branch term
```

is not supported by the data.

The expression is not simply saying:

> advance by the next prime gap.

It is generating farther-ahead values through a more complicated interaction
with the current pair and even-number state.

## What remains meaningful

The following observations survived Experiment 04:

1. The future signal is confined to `np2` and `np2 - 2`.
2. The future signal occurred in the SMALLER branch in this range.
3. The signal does not reduce to the immediate next-prime gap.
4. Predicted values eventually reach the ordinary prime frontier in the finite
   experiment.

## Correct next direction

Do not keep inventing branch corrections for the residual.

Instead, run Experiment 05 as a state-difference experiment:

```text
compare consecutive expression states

(ien, pair, odd_part, np1, np2)
    ->
(next_ien, next_pair, next_odd_part, next_np1, next_np2)
```

The target claim should be:

```text
np2 - next_frontier
```

follows from a previous-state difference, not from the immediate prime gap.

Record:

```text
delta_ien
delta_pair
delta_odd_part
delta_f
delta_np1
delta_np2
delta_frontier
```

If these differences cluster, there may be a transition expression. If they
do not, the prediction effect should be classified as heuristic rather than
treated as proof progress.

## Proof status

Experiment 04 does not establish a proof.

It did usefully reject one proposed explanation:

```text
prediction distance is the next-prime gap plus a stable branch correction
```

Rejecting an unsupported theorem is valuable. It prevents a finite numerical
pattern from being mistaken for a general law.

## Raw files

```text
experiment_04_prediction_law.py
test_experiment_04_prediction_law.py
experiment_results/experiment_04/04_prediction_law.csv
experiment_results/experiment_04/04_prediction_law_summary.txt
```
