# Experiment 19: Future-Pair Capacity

## Purpose

Experiment 18 showed that a valid prediction can improve or harm later
trajectory. Immediate current-IEN validity is therefore not enough to select a
better state.

Experiment 19 tests a candidate invariant:

```text
choose the valid pair that completes more of the next 10 IEN values
```

using the same current `PD` state.

## Capacity definition

For each candidate active pair, look at the next 10 IENs and count those that
have:

```text
an existing pair in PD
or
an np1-family local pair
```

No prediction is inserted and no future backfill is simulated.

This is intentionally a local state-capacity test.

## Result through IEN 250000

```text
Competing states:                        102
Prediction had greater capacity:           1
Prediction capacity wins with benefit:     0
Prediction capacity wins with harm:        1
Control selected at harmful IEN 7210:      yes
```

Capacity differences:

```text
delta 0:    99 states
delta -1:    1 state
delta -2:    1 state
delta +3:    1 state
```

## The one prediction capacity win

```text
IEN 344
control pair:    103 + 241
prediction pair: 163 + 181

control capacity:    2 / 10
prediction capacity: 5 / 10
```

The capacity rule would choose prediction.

However, its later 100-IEN action effect was:

```text
-2
```

It caused two more actions, so higher local capacity did not imply better
trajectory.

## The known harmful IEN

At IEN 7210:

```text
control pair:       3083 + 4127
prediction pair:    3539 + 3671

control capacity:   10 / 10
prediction capacity:10 / 10
```

The capacity rule tied and selected control.

It therefore avoided the known harmful prediction, but only because of the
tie-breaking rule:

```text
if capacities are equal, use control
```

Capacity itself did not distinguish the states.

## Why the capacity rule failed

The test showed that most next-IEN values are already completable from the
same `PD`, regardless of active pair.

The active pair affects the *generated candidate expression*, but only one part
of the future state. The selector mostly relies on existing `PD` pairs.

Consequently:

```text
current-pair capacity is too coarse
```

It ignores:

- which values are later inserted by backfill;
- the order of future candidate discovery;
- the active `pair` changes after each IEN;
- the fact that a local-capacity success changes later `f`.

## Positive result

The test does establish:

```text
future capacity did not support the harmful IEN 7210 transition
```

but this is only a tie plus a control-first default.

It does not provide a positive proof selector.

## Rejected selector

This selector should not be accepted:

```text
choose prediction when next-10 pair capacity is greater
```

It chose prediction once, and that choice was later harmful.

## Correct implication

A state-preserving condition must account for **state evolution**, not only
static pair availability.

The next experiment should simulate the two candidate states forward, not
freeze `PD` and merely count known pairs.

That means cloning the selector state at the competing IEN and running:

```text
control transition
prediction transition
```

for a fixed horizon with identical future inputs.

Then compare:

- action count;
- backfill count;
- final dense frontier;
- final peak PD;
- number of block types used;
- state invariant.

## Proof direction

The desired theorem is not:

```text
selected pair completes more currently known IENs
```

It is:

```text
selected transition preserves a better evolving state
```

Experiment 20 should therefore use state cloning rather than a static
capacity score.

## Mathematical status

Experiment 19 rejects the simple future-capacity invariant.

It does not show that no selector exists. It shows that:

```text
static lookahead is insufficient because the transition itself mutates the
state used by later lookahead steps.
```

## Raw files

```text
experiment_19_future_capacity.py
test_experiment_19_future_capacity.py
experiment_results/experiment_19/19_future_capacity.csv
experiment_results/experiment_19/19_future_capacity_summary.txt
```
