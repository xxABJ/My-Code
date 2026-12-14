# Experiment 31: Six-Point Projection Selector

## Purpose

Experiment 30 showed that:

```text
q1 - 2, q1, q1 + 2
q2 - 2, q2, q2 + 2
```

solved 284 genuine fallback states.

Experiment 31 makes that six-point shell a real selector block and compares the
full evolved trajectory against expression-priority control.

## Selector order

Projection mode:

```text
1. Existing pair
2. Six-point projection pair
3. Original expression/local-repair
4. Dense fallback
```

Control mode:

```text
1. Existing pair
2. Original expression/local-repair
3. Dense fallback
```

## Result through IEN 250000

| Metric | Control | Projection |
|---|---:|---:|
| Completed IEN values | 124999 | 124999 |
| Actions | 136564 | 136139 |
| Expression actions | 126 | 130 |
| Projection actions | 0 | 373 |
| PD values | 11817 | 11774 |
| Fallback occurrences | 1767 | 1680 |
| Blocked states | 0 | 0 |

## Improvement

```text
Actions saved:              425
PD values avoided:            43
Fallback occurrences removed: 87
Projection actions:          373
```

The 373 projection actions do not map one-to-one to 87 fewer fallback entries.
Selecting a projection can change later state and avoid additional fallbacks
indirectly.

## Why expression actions increased

Control had:

```text
126 expression actions
```

Projection mode had:

```text
130 expression actions
```

The projection selected different valid pairs and changed future active-pair
state. Therefore later original-expression opportunities also changed.

The pair traces were not identical.

## Strong result

The six-point projection block:

```text
completed valid pairs
reduced action work
reduced retained PD state
reduced fallback occurrences
introduced no observed block
```

This makes it a real transition block, not only an after-the-fact observation.

## Critical limitation

The selector still required:

```text
1680 genuine fallback occurrences
```

So the projection does not replace fallback.

It is a stronger preferred transition:

```text
Expression
-> six-point projection
-> fallback
```

## Proof status

This result supports a new policy but not a universal theorem.

It does not establish:

```text
a projection exists when fallback would occur
every accepted projection is always globally preferable
the remaining 1680 fallbacks are universally bounded
```

## Recommended next step

Preserve the six-point projection as a transition block.

Next, analyze the 87 fallback entries removed by trajectory:

```text
which projection caused removal
how many steps were avoided
whether the same state relation recurs
```

Do not expand the shell to more offsets without first understanding those
removed fallbacks.

## Raw files

```text
experiment_31_projection_selector.py
test_experiment_31_projection_selector.py
experiment_results/experiment_31/31_projection_selector.csv
experiment_results/experiment_31/31_projection_selector_summary.txt
```
