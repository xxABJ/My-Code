# Experiment 17: One-Million Scale Test

## Purpose

Experiments 15 and 16 showed that strict prediction actions can be causal, but
most replacements were alternative valid pairs rather than avoided work.

Experiment 17 asks whether the effect:

```text
continues to IEN 1000000
grows
disappears
or becomes unstable
```

## Scale design

Two equivalent-selector modes were run:

1. **Control:** existing-pair, local-repair, and dense-backfill behavior.
2. **Causal prediction:** the same behavior plus a strictly checked prediction
   action when it immediately completes the current IEN.

The million-scale runner was validated against Experiment 15 at IEN 1000:

```text
same PD
same causal uses
same action count
same completion count
```

The runner stores checkpoint summaries and causal-use rows rather than millions
of repeated trace objects.

## Overall result

```text
IEN limit:                     1000000
Completed even values:          499999

Control blocked:                     0
Causal blocked:                      0

Control actions:                541951
Causal actions:                 541621
Final action reduction:             330

Causal prediction uses:             178
Control final PD size:           42065
Causal final PD size:            41830
```

The causal prediction rule remains sparse but survives the larger range.

## Checkpoints

| IEN limit | Causal uses | Action reduction |
|---:|---:|---:|
| 100,000 | 74 | 16 |
| 250,000 | 102 | 285 |
| 500,000 | 136 | 198 |
| 750,000 | 155 | 476 |
| 1,000,000 | 178 | 330 |

The reduction is not monotonic.

For example:

```text
reduction at 250000: 285
reduction at 500000: 198
```

This means earlier savings can be consumed by later state differences.

That result matches Experiment 16's mixed downstream intervals.

## Source distribution

The 178 causal predictions came from:

```text
np2 - 2: 81
np2:     50
np1 - 2: 36
np1:      11
```

Together:

```text
np2 family: 131 uses
np1 family:  47 uses
```

The complement side remains more active, consistent with the earlier
prediction observations.

## Frequency

Causal prediction use frequency at one million:

```text
178 / 499999 ≈ 0.0356%
```

Action reduction:

```text
330 / 541951 ≈ 0.0609%
```

Therefore, the effect is:

- reproducible across a larger range;
- extremely sparse;
- measurable but not dominant.

## Late examples

Causal predictions continued near the limit:

```text
IEN 925736 -> np2     468967 + 456769
IEN 933644 -> np2 - 2 915631 + 18013
IEN 946420 -> np1 - 2 527627 + 418793
IEN 957866 -> np2     898813 + 59053
IEN 972848 -> np2 - 2 707431 + 265417
IEN 994316 -> np2 - 2 873739 + 120577
```

This rules out the small-range interpretation that prediction action existed
only at the early IEN values.

## Interpretation

The million-scale result supports three statements:

1. **The strict prediction action continues to work.**
   It completed valid pair conditions far beyond 100000.

2. **It is not a general replacement for sequential state advancement.**
   It was used in only 178 of 499999 IEN states.

3. **The 16-action improvement at 100000 was not a one-off.**
   A net 330-action reduction remained at 1000000, although the advantage
   fluctuated at intermediate checkpoints.

## What it does not show

This experiment does not show:

- a monotonic improvement;
- a bounded proof-driven prediction rule;
- that all `PD` values are independently certified in a new way;
- that prediction prevents all or most backfill;
- or a proof of Goldbach's conjecture.

The scale runner preserves Experiment 15's exact decision behavior and does
not replace that model with a new proof oracle.

## Correct next direction

The million range does not justify merely increasing the limit again.

The useful next question is why the reduction is nonmonotonic:

```text
Which causal pair choice later creates work?
Which one later removes work?
```

A targeted next experiment should select the checkpoint intervals:

```text
100000 -> 250000
250000 -> 500000
500000 -> 750000
750000 -> 1000000
```

and compare:

- active pair selected by causal mode;
- active pair selected by control;
- next local-repair use;
- subsequent number of backfill actions;
- cumulative state-divergence.

This is a state-divergence question, not another scale question.

## Proof boundary after Experiment 17

The selector continues to complete every tested IEN, but the prediction block
remains an optimization of trajectory:

```text
changes which valid pair is used
sometimes lowers work
sometimes shifts work into a later interval
```

It has not yet changed the need for dense-state/backfill progression.

## Raw files

```text
experiment_17_million_scale.py
test_experiment_17_million_scale.py
experiment_results/experiment_17/17_million_checkpoints.csv
experiment_results/experiment_17/17_million_causal_predictions.csv
experiment_results/experiment_17/17_million_comparison.json
experiment_results/experiment_17/17_million_scale_summary.txt
```
