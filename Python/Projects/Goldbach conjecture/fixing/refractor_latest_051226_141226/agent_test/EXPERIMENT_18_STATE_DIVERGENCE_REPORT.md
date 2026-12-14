# Experiment 18: State Divergence After Causal Prediction

## Purpose

Experiment 17 showed that causal prediction saved actions nonmonotonically
through 1000000.

Experiment 18 asks:

```text
Does selecting the predicted pair improve the following state, harm it, or
merely choose a different path?
```

The configured limit for this and future experiments is 250000.

## Method

At every causal prediction IEN, compare:

```text
causal pair
control pair
active pair selected
actions at the event
```

Then compare cumulative actions for:

```text
next 10 IEN values
next 25 IEN values
next 100 IEN values
```

## Result

```text
Causal prediction uses:                 102
Consistently beneficial:                 19
Consistently harmful:                     1
Late benefit:                            32
Late cost:                               25
Neutral:                                 25
```

At 100 IEN values:

```text
Positive effect:                         51
Negative effect:                         26
Neutral:                                 25
```

The causal branch therefore benefits the following trajectory more often than
it harms it, but it is not uniformly preferable.

## Strongest result

Nineteen predictions improved all tested horizons.

Examples:

```text
IEN 88,  np2 - 2:
    10-IEN effect  1
    25-IEN effect  1
    100-IEN effect 6

IEN 260, np2 - 2:
    10-IEN effect  4
    25-IEN effect  3
    100-IEN effect 10

IEN 6208, np1 - 2:
    10-IEN effect  10
    25-IEN effect 10
    100-IEN effect 22

IEN 33616, np1 - 2:
    10-IEN effect  16
    25-IEN effect 16
    100-IEN effect 20
```

These are actual trajectory improvements, not only alternate pair choices.

## Unique consistently harmful result

```text
IEN 7210
source: np2 - 2
prediction: 3671
partner: 3539
control pair: 3083 + 4127

effect over 10 IEN:   -16
effect over 25 IEN:   -16
effect over 100 IEN:  -31
```

This is the strongest counterexample to always accepting a causal prediction.

Therefore:

```text
valid prediction
+
known partner
does not imply better future trajectory
```

## Active-pair result

The active pair difference did not cleanly separate benefit from cost.

Examples:

- large negative and positive pair deltas both occur in beneficial states;
- similar `np2 - 2` cases can lead to late benefit or late cost;
- the unique harmful state is not uniquely the largest or smallest pair
  difference.

The result rejects this simple selector:

```text
choose the smaller/larger active pair
```

## Source result

Consistently beneficial counts:

```text
np2 - 2: 11
np1 - 2: 4
np2:      3
np1:      1
```

`np2 - 2` is the strongest beneficial source, but it also supplied the unique
consistently harmful state.

Therefore source alone is insufficient.

## Important interpretation

Prediction is selecting a trajectory, not merely choosing a proof-completing
pair.

The active pair affects:

- later `f`;
- later `np1` and `np2`;
- later local repair opportunities;
- later backfill sequences.

The next proof-oriented question is:

> Which state information predicts whether the current valid pair choice will
> preserve or improve future transition availability?

## No simple state feature survived

The following were insufficient on their own:

```text
prediction source
active pair size
local validation
partner membership
immediate action count
```

This means another selector feature must be tested.

## Recommended next feature

Track the **future-pair capacity** of `PD`.

For a candidate pair, before selecting it, count:

```text
number of upcoming IEN values
for which PD + selected active pair would provide
pair, local repair, or fewer backfills
```

Use a short lookahead, for example:

```text
next 10 IENs
```

The state selector can then choose the pair with the higher transition
capacity.

This is proof-oriented because it changes the claim from:

```text
this pair completes the current IEN
```

to:

```text
this selected state preserves future completion capacity
```

## Mathematical status

Experiment 18 establishes finite evidence through 250000:

- 19 consistently beneficial causal states;
- 51 positive 100-IEN effects;
- 26 negative 100-IEN effects;
- one consistently harmful state;
- no source-only or pair-size-only selection rule.

It does not establish a general selector theorem.

It identifies the next missing invariant:

```text
future completion capacity of the chosen active-pair state
```

## Raw files

```text
experiment_18_state_divergence.py
test_experiment_18_state_divergence.py
experiment_results/experiment_18/18_state_divergence.csv
experiment_results/experiment_18/18_state_divergence_summary.txt
```
