# Experiment 15: Strict Causal Prediction Action

## Purpose

Experiment 14 showed that merely storing predictions changed no selector
action. Prediction was observational.

Experiment 15 gives predictions one strictly limited opportunity to become
causal:

```text
prediction must survive current PD
and
ien - prediction must already be in PD
```

Only a prediction that immediately completes the current pair may be used.

## A/B design

### Control

The Experiment 12 selector, with future prediction storage but no
prediction-driven action.

### Causal mode

Before normal pair/backfill selection, try:

```text
np2
np2 - 2
np1
np1 - 2
```

Use the first value satisfying the strict pair condition.

## Result through IEN 100000

```text
Control completed IEN values:       49999
Causal mode completed IEN values:   49999
Blocked states in both modes:          0

Causal prediction uses:                74
Control actions:                    55110
Causal-mode actions:                55094
Action reduction:                       16
```

The traces did not select identical pairs. This was expected: a prediction may
find a different valid pair earlier than the ordinary selector.

## Validation

The causal mode retained 5,186 values in `PD`.

Verification found:

```text
invalid retained PD values: 0
```

Every used prediction also satisfied:

```text
prediction survives PD
prediction partner is in PD
prediction + partner = IEN
```

## Source distribution

The 74 causal uses came from:

```text
np2 - 2:   25
np2:       21
np1 - 2:   19
np1:        9
```

This changes the conclusion of earlier prediction-only experiments:

- `np2` remains the most frequent future-side source;
- `np1` can act causally once pair completion is required;
- `-2` is active in both `np1` and `np2` families.

## Early causal examples

```text
IEN 12:   np1      7   + 5
IEN 28:   np1 - 2  17  + 11
IEN 56:   np1 - 2  37  + 19
IEN 80:   np1 - 2  67  + 13
IEN 88:   np2 - 2  59  + 29
IEN 224:  np1      211 + 13
IEN 334:  np2 - 2  293 + 41
IEN 446:  np2      367 + 79
```

Later examples continued through IEN 99,686:

```text
IEN 92738: np2 47149 + 45589
IEN 95466: np2 83357 + 12109
IEN 97596: np2 75869 + 21727
IEN 99686: np2 99223 + 463
```

The action path therefore survives far beyond the early small-partner family.

## Meaning of the 16-action reduction

The prediction action produced only 16 fewer total actions despite 74 direct
uses.

This occurs because:

1. A causal prediction may replace one normal final action with another final
   action.
2. The selected alternate pair can change later state evolution.
3. Some reductions are offset by later backfill requirements.
4. The selector mostly completes IEN values with existing pairs already
   available.

Thus:

```text
prediction can be causal
but it is not currently a major efficiency driver
```

## Strong causal claim

Experiment 15 supports the finite claim:

```text
There are 74 states through IEN 100000 where a generated prediction,
checked against the current PD, directly completed the current IEN before
the normal selector action.
```

That is genuinely causal, unlike Experiment 14's stored predictions.

## What it does not establish

It does not establish:

- that predictions are necessary;
- that all IEN values can be predicted;
- that the action count has a useful global bound;
- that prediction prevents backfill generally;
- that the mechanism proves Goldbach's conjecture.

## Pair trace difference

The selected pair trace changed because the selector now allowed prediction to
choose another valid decomposition earlier.

This is valid, but it means action reduction cannot be read as an identical
execution with a minor shortcut. It is an alternative valid evolution.

## Correct next target

The most useful next experiment is not to loosen the prediction rule.

It should classify the 74 causal uses:

```text
replaced CURRENT_PAIR
replaced LOCAL_REPAIR
prevented one or more BACKFILL actions
changed no action count
```

For each use, record the counterfactual control action at the same IEN.

Then identify the states where prediction truly avoids work rather than merely
changing the valid pair.

## Mathematical status

Experiment 15 establishes finite, valid causal prediction use through IEN
100000:

```text
74 direct pair completions
16 fewer actions
0 invalid PD values
0 blocked states
```

That is a positive result, but a small effect relative to the 49,999 completed
even numbers.

## Raw files

```text
experiment_15_prediction_action.py
test_experiment_15_prediction_action.py
experiment_results/experiment_15/15_prediction_action_prediction_action.csv
experiment_results/experiment_15/15_prediction_action_control_no_action.csv
experiment_results/experiment_15/15_prediction_action_prediction_action_summary.txt
experiment_results/experiment_15/15_prediction_action_control_no_action_summary.txt
experiment_results/experiment_15/15_prediction_action_comparison.txt
```
