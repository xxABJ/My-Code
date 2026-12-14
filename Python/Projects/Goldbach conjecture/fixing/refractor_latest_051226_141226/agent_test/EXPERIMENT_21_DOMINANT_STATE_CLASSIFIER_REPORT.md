# Experiment 21: Dominant-State Classifier

## Purpose

Experiment 20 found:

```text
13 causal-dominant cloned states
89 equivalent cloned states
0 control-dominant cloned states
```

Experiment 21 asks whether simple state features distinguish the 13 dominant
states.

## Features tested

```text
density gap
v2(ien)
odd_part(ien)
active pair
f
np1
np2
prediction mod 6
partner mod 6
prediction below peak(PD)
prediction hole index
```

The prediction-hole index counts known PD values between the dense frontier
and the prediction.

## Main result

No scalar feature tested was sufficient to classify dominance.

## Hole-index distribution

Dominant states:

```text
0: 6
1: 4
2: 2
9: 1
```

Equivalent states:

```text
0: 30
1: 11
2: 17
3: 3
4: 8
5: 7
6: 3
7: 2
9: 6
10: 2
```

An initial feature summary appeared to suggest `hole index <= 2`, but the
corrected complete check found:

- a dominant state at hole index 9;
- 58 equivalent states at hole index 0–2.

Therefore hole index is not a sufficient selector.

## Features that did not separate classes

### Prediction modulo 6

No unique class value appeared.

### Partner modulo 6

No unique class value appeared.

### Prediction below peak

Both classes contained predictions below the current peak.

### `v2(ien)`

The dominant and equivalent classes overlapped almost completely. Equivalent
states additionally included valuations 6 and 9, but this does not create a
predictive condition.

## Density-gap observation

Some exact gap values appeared only in one class, but the gaps ranged broadly:

- dominant states include gaps from 0 to 27504;
- equivalent states also cover small, medium, and very large gaps.

An exact-value distinction is not a general rule.

## Dominant examples

```text
IEN 12      source np1
IEN 28      source np1-2
IEN 56      source np1-2
IEN 76      source np1-2
IEN 80      source np1-2
IEN 88      source np2-2
IEN 224     source np1
IEN 260     source np2-2
IEN 718     source np2-2
IEN 2518    source np2-2
IEN 5576    source np2
IEN 8030    source np2
IEN 172342  source np2-2
```

The dominant cases are diverse:

- `np1`, `np1 - 2`, `np2`, and `np2 - 2` all appear;
- density gaps range from zero to large;
- prediction-hole index reaches 9;
- odd parts differ substantially.

## What failed

The attempted classifier asked:

```text
Can one scalar feature identify whether a prediction is dominant?
```

The answer is no for the features tested.

This is important because it prevents a premature rule such as:

```text
low density gap => use prediction
low hole index => use prediction
prediction mod 6 = ... => use prediction
```

## Important remaining fact

Experiment 20 remains stronger than the classifier:

```text
strict prediction is locally non-regressive in all 102 cloned cases
```

Experiment 21 only fails to distinguish:

```text
dominant improvement
from
equivalent behavior
```

It does not negate the observed non-regression.

## Correct next direction

A scalar feature is insufficient. The next useful model should test a
**combined state relation** over a small feature set:

```text
density gap
hole index
active pair
np1
np2
control pair
prediction-to-frontier position
```

Before fitting arbitrary models, use a constrained decision tree or explicit
logic only for the 13 dominant cases.

The theorem-oriented question becomes:

```text
Is dominance caused by a relation between at least two state variables rather
than by one variable alone?
```

## Mathematical status

Experiment 21 finds no sufficient one-variable selector.

It does not:

- invalidate the strict prediction condition;
- prove that no combined condition exists;
- prove a universal transition;
- prove Goldbach's conjecture.

It narrows the next task to relational state conditions.

## Raw files

```text
experiment_21_dominant_state_classifier.py
test_experiment_21_dominant_state_classifier.py
experiment_results/experiment_21/21_dominant_state_features.csv
experiment_results/experiment_21/21_dominant_state_summary.txt
```
