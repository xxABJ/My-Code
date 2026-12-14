# Experiment 33: Direct Projection Relations

## Purpose

Experiment 32 identified 30 projection events that directly replaced a
fallback state.

Experiment 33 extracts the exact pre-transition state for those 30 cases.

## Result

```text
Direct projection cases:            30
Candidate above current peak:         8
Candidate inside current peak range: 22
Immediate actions saved:             89
```

All six projection sources appeared:

```text
q1-2: 6
q1:   6
q1+2: 9
q2-2: 2
q2:   3
q2+2: 4
```

## Candidate position

The formula is not restricted to predicting beyond the current maximum.

```text
8 cases jumped above peak(PD)
22 cases selected a value already below peak(PD)
```

This means the projection is two-purpose:

1. direct future prediction;
2. hole selection inside a sparse peak region.

## Density gap

The direct states had density gaps ranging from:

```text
0
to
72734
```

Five cases had:

```text
density gap = 0
```

while several large cases had gaps in the tens of thousands.

Therefore directness is not restricted to:

- a dense PD;
- a sparse PD;
- or a small gap.

## Candidate-to-frontier distance

The selected candidate's distance from the dense frontier varied:

```text
minimum: 2
mean: approximately 90.27
maximum: 560
```

This shows the successful projection jumps are localized compared with the
possible peak gap, but they are not a single fixed offset.

## Modular observation

Most direct pairs had both values in the same ordinary prime class:

```text
(1,1): 17
(5,5): 10
```

The remaining pairs were:

```text
(5,3): 2
(1,5): 1
```

This is consistent with primes greater than 3 lying in `6k ± 1`, but it does
not select one projection branch.

## Multi-value relation

The expression behaves like an operator over several state scales:

```text
dense frontier
active pair
odd_part(IEN)
peak PD
```

No single subtraction:

```text
candidate - frontier
candidate - odd_part
candidate - active_pair
```

was constant across the direct cases.

## Meaning for the proof

The direct block is not a scalar formula. It is a small family of state
projections:

```text
frontier + sqrt(pair tension)
frontier + sqrt(odd-part scale)
```

The local ±2 choices permit landing on the required prime class.

## Strongest supported statement

```text
The six-point square-root operator can directly select a required prime pair
inside or beyond the current peak region.
```

That statement is supported by 30 direct cases.

The following statement is not supported:

```text
The six-point operator always produces such a pair.
```

## Next use

The direct operator is now specific enough to preserve as a transition:

```text
DIRECT_PROJECTION_BLOCK
```

Its next research question is not more offsets. It is a sufficient condition:

```text
What feature makes at least one of the six projected pairs prime?
```

## Mathematical status

Experiment 33 provides state-level evidence for a multi-branch direct
operator.

It does not establish:

- when the operator is available;
- why both values are prime;
- or universal pair existence.

## Raw files

```text
experiment_33_direct_projection_relations.py
test_experiment_33_direct_projection_relations.py
experiment_results/experiment_33/33_direct_projection_relations.csv
experiment_results/experiment_33/33_direct_projection_relations_summary.txt
```
