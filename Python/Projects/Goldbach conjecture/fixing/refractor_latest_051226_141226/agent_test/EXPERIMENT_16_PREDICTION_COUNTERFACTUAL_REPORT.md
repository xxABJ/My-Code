# Experiment 16: Prediction Counterfactual

## Purpose

Experiment 15 proved that predictions could be used causally:

```text
74 direct pair completions
16 fewer actions through IEN 100000
```

Experiment 16 asks what the prediction replaced at each of those 74 states.

## Counterfactual model

For each causal-prediction IEN, the control selector was inspected:

```text
CURRENT_PAIR
LOCAL_REPAIR
FRONTIER_ADVANCE ... CURRENT_PAIR
```

The causal prediction was then classified by the first control action sequence
it replaced.

## Overall classification

```text
Prediction uses:                    74

Replaced CURRENT_PAIR:             65
Replaced LOCAL_REPAIR:              6
Prevented BACKFILL:                  3
```

Immediate total action savings:

```text
5 actions
```

The full causal run's net saving was:

```text
16 actions
```

so some saving accumulated through later state differences.

## The three productive predictions

Only three uses directly prevented backfill:

| IEN | Source | Prediction | Partner | Control actions |
|---:|---|---:|---:|---:|
| 88 | `np2 - 2` | 59 | 29 | 3 |
| 260 | `np2 - 2` | 229 | 31 | 2 |
| 344 | `np1 - 2` | 181 | 163 | 3 |

Control paths:

```text
IEN 88:
FRONTIER_ADVANCE
FRONTIER_ADVANCE
CURRENT_PAIR

IEN 260:
FRONTIER_ADVANCE
CURRENT_PAIR

IEN 344:
FRONTIER_ADVANCE
FRONTIER_ADVANCE
CURRENT_PAIR
```

Each prediction completed the pair in one action.

Immediate saving:

```text
IEN 88:  2 actions
IEN 260: 1 action
IEN 344: 2 actions
```

## Most predictions replaced existing pairs

```text
65 of 74 = 87.8%
```

In these states, the control already had a valid Goldbach pair.

The prediction:

- did not unblock a state;
- did not prevent a required backfill;
- selected a different valid pair;
- changed later state through the active pair value.

This is the key limitation.

## Local repair replacements

```text
6 of 74
```

These cases replaced a local repair that the control could already perform in
one action. No immediate action was saved.

## Source result

| Source | Current pair | Local repair | Prevented backfill |
|---|---:|---:|---:|
| `np1` | 7 | 2 | 0 |
| `np1 - 2` | 14 | 4 | 1 |
| `np2` | 21 | 0 | 0 |
| `np2 - 2` | 23 | 0 | 2 |

The two sources that prevented backfill were:

```text
np2 - 2
np1 - 2
```

## Downstream effect

Until the next causal prediction:

```text
35 intervals had positive net action savings
31 intervals had negative net effect
8 intervals were neutral
```

The total still favored the causal selector by 16 actions, but the local effect
was not consistently positive.

This indicates:

```text
changing the active pair changes future trajectories
```

and can either remove or introduce later backfill.

## Main conclusion

Prediction is genuinely causal in 74 states, but only three uses directly
prevented required backfill.

Most causal uses:

```text
replace a valid pair with another valid pair
```

Therefore the prediction does not currently serve as a general progress
shortcut.

## The positive interpretation

The mechanism is not completely inert:

- it safely completed 74 current IEN values;
- it prevented three concrete backfill sequences;
- it changed downstream work in ways that accumulated a 16-action net gain.

## The limiting interpretation

The effect is too sparse to supply a proof:

```text
3 backfill preventions / 49,999 IEN values
```

Most of the machine's progress still comes from:

```text
existing pairs
ordinary backfill
```

## Correct next direction

Do not increase the accepted prediction family yet.

First compare the three backfill-preventing states:

```text
IEN 88
IEN 260
IEN 344
```

Record:

```text
pair
f
odd_part
np1
np2
dense frontier
peak PD
prediction source
control backfilled primes
```

The question is:

> What makes these three prediction actions necessary rather than merely
> alternative?

If a stable condition appears, prioritize it. If not, treat prediction as a
rare shortcut block rather than a proof engine.

## Mathematical status

Experiment 16 establishes:

- 74 valid causal uses;
- 3 direct backfill preventions;
- 65 replacements of already-complete pairs;
- mixed downstream effects;
- a net finite-range reduction of 16 actions.

It does not establish a general action bound or an induction step.

## Raw files

```text
experiment_16_prediction_counterfactual.py
test_experiment_16_prediction_counterfactual.py
experiment_results/experiment_16/16_prediction_counterfactual.csv
experiment_results/experiment_16/16_prediction_counterfactual_summary.txt
```
