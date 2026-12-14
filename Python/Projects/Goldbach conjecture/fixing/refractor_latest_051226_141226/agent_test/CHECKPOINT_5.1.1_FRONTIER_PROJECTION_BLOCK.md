# Checkpoint 5.1.1: Frontier Projection Block

## Branch identity

```text
5 = materially new frontier-expression research direction
1 = first formal revision
1 = primary branch
```

## New expression

```text
F = dense frontier
f = 2 * active_pair

q1 = F + 2 * ceil(sqrt(abs(IEN - f)))
q2 = F + 2 * ceil(sqrt(odd_part(IEN)))
```

The tested block considers:

```text
q1 - 2, q1, q1 + 2
q2 - 2, q2, q2 + 2
```

For each candidate `q`, accept:

```text
(q, IEN - q)
```

only if both values survive the evolved `PD`.

## Purpose

This branch extends the original expression family with a direct jump from
the dense frontier.

It differs from normal backfill:

```text
backfill: test F+2, F+4, F+6, ...
projection: calculate a distant landing point directly
```

## Included experiments

```text
Experiment 29: original square-root projection
Experiment 30: q1/q2 neighboring conditions
Experiment 31: full six-point projection selector
```

## Frozen results

### Experiment 29

```text
Genuine fallback states: 1641
Projection successes:     104
q1 successes:              49
q2 successes:              55
Estimated actions saved: 3319
```

### Experiment 30

```text
Six-point unique IEN coverage: 284
Coverage of fallback states: 17.3%
Single successful route:      252
Two successful routes:          32
```

### Experiment 31

```text
Completed IEN values:        124999
Blocked states:                   0
Projection actions:             373
Action reduction:               425
PD-value reduction:              43
Fallback entries removed:        87
Remaining fallbacks:           1680
```

## Selector policy

```text
existing pair
    -> original expression
    -> six-point projection
    -> local repair/backfill
```

The projection is now a real transition block, not only an after-the-fact
analysis.

## Strength

- materially different expression shape;
- bounded six-candidate decision;
- direct jumps into difficult ranges;
- reduced work and retained state;
- successful through the full 250000 default run;
- no observed block.

## Limitation

The projection remains incomplete:

```text
1357 fallback states were not solved by the six-point shell
1680 fallback occurrences remained in the full selector
```

No universal availability theorem has been established.

## Do not resume by

```text
blindly adding q ± 4, q ± 6, ...
```

That would turn the expression block back into local exhaustive search.

## Suggested continuation

Analyze the 87 fallback entries removed by the full selector:

```text
which projection selected them
what state relation triggered them
how much future work changed
```

Then either:

1. derive a projection-availability condition; or
2. preserve the block and stop expanding it.

## Frozen data

```text
experiment_results/checkpoint_5.1.1_frontier_projection/
```

Contents:

```text
5.1.1_original_projection.csv
5.1.1_projection_conditions.csv
5.1.1_projection_selector.csv
5.1.1_summary.txt
```

## Mathematical status

```text
Finite selector improvement: demonstrated
New expression block: demonstrated
Universal projection availability: unproved
Fallback replacement: not achieved
Goldbach proof: not established
```
