# Experiment 32: Projection Attribution

## Purpose

Experiment 31 showed:

```text
373 projection actions
87 fewer fallback entries
425 fewer actions
```

Experiment 32 asks how the savings occurred:

1. direct replacement of a current fallback; or
2. later reduction through a changed trajectory.

## Result

```text
Projection events:                         373
Direct fallback removals:                   30
Events with positive 50-IEN effect:        145
Immediate action saving:                     89
Net 50-IEN fallback reduction:              177
```

## Direct effect

Thirty projection events occurred when the control selector was already in a
fallback state.

Direct source counts:

```text
q1+2: 9
q1-2: 6
q1:   6
q2+2: 4
q2:   3
q2-2: 2
```

Thus direct fallback solving is not confined to one offset or one branch.

The 30 direct removals explain only part of the total 87 fallback reduction.

## Indirect effect

```text
145 / 373 projection events
```

had a positive fallback reduction in the following 50-IEN window.

The net 50-IEN reduction across events was 177, including overlapping event
windows.

This means a projection often changes:

- the active pair;
- later `f`;
- later `np1` and `np2`;
- later expression opportunities;
- the location of the dense frontier.

## Principal interpretation

The six-point projection is primarily:

```text
a trajectory-shaping block
```

and secondarily:

```text
a direct fallback solver
```

It acts directly 30 times, but its larger benefit comes from redirecting later
state.

## Early direct examples

```text
IEN 8:  q1-2 -> 5
IEN 32: q2-2 -> 13
IEN 44: q1+2 -> 31
IEN 116:q1+2 -> 79
IEN 256:q1+2 -> 167
```

## State-growth warning

Some events reduce fallback while changing PD growth:

```text
positive or negative pd_growth_delta_50
```

Therefore lower action count alone does not mean every state dimension
improved. The total selector result did reduce final PD size, but individual
windows can trade one resource for another.

## Does this move toward a proof?

It clarifies what would need to be proved.

Direct projection:

```text
the projection itself produces a valid pair
```

Indirect projection:

```text
the chosen pair preserves or improves future completion capacity
```

The second is harder because it is a trajectory invariant, not a local pair
condition.

## Correct next target

Do not expand the projection shell.

Use the 30 direct removals to ask:

```text
What state relation caused the direct projection to succeed?
```

This is a cleaner proof target than the 343 nondirect uses.

## Mathematical status

Experiment 32 establishes:

- 30 direct fallback-removal transitions;
- 145 positive indirect trajectory windows;
- 89 immediate actions saved;
- a net 177 fallback reduction over overlapping 50-IEN windows.

It does not establish:

- universal projection availability;
- a universal future-capacity invariant;
- or Goldbach termination.

## Raw files

```text
experiment_32_projection_attribution.py
test_experiment_32_projection_attribution.py
experiment_results/experiment_32/32_projection_attribution.csv
experiment_results/experiment_32/32_projection_attribution_summary.txt
```
