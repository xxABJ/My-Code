# Experiment 29: Frontier-Anchored Square-Root Projection

## Origin

This experiment tests a materially new expression proposed independently by
the expression-research agent.

It is not a ±2 repair of the existing `np1/np2` family.

## Formula

Let:

```text
F = dense frontier
f = 2 * active_pair
odd = odd_part(IEN)
```

Compute:

```text
q1 = F + 2 * ceil(sqrt(abs(IEN - f)))
q2 = F + 2 * ceil(sqrt(odd))
```

Then test:

```text
(IEN - q1, q1)
(IEN - q2, q2)
```

Both values in a pair must survive the current `PD` state.

## Reproduced result

Through IEN 250000:

```text
Genuine fallback states: 1641
Projection successes:     104
q1 successes:              49
q2 successes:              55
Estimated actions saved: 3319
Largest single saving:    281
Blocked states:             0
```

The recorded 104 successes exactly reproduced the agent proposal.

## Hard-state test

Five difficult genuine-fallback states were inspected:

```text
160304: fail
164376: fail
192424: success by q1
210962: fail
247318: fail
```

Thus:

```text
1 / 5 hardest examples succeeded
```

The failure rate is too high for a complete fallback replacement.

## The successful hard case

At IEN 192424:

```text
q1 = 96821
complement = 95603
```

Both values survived the current `PD` state.

This is a materially new successful transition; neither number is merely the
old `np1 ± 2` or `np2 ± 2` output.

## Examples of early success

```text
IEN 40  -> q1 = 23, complement = 17
IEN 44  -> q2 = 31, complement = 13
IEN 110 -> q1 = 73, complement = 37
IEN 180 -> q1 = 83, complement = 97
```

## Useful scale

Some successes avoided many fallback candidates:

```text
up to 281 actions
```

The 3319 estimated action reduction is larger than the historical small-partner
effects, but it is still an estimate rather than a full alternate-selector
run.

## Correct role

The formula is best classified as:

```text
pre-fallback expression block
```

not:

```text
complete fallback replacement
```

Transition policy:

```text
Try original six-output expression.
Try frontier-square-root projection.
If neither completes a pair, use dense fallback.
```

## Why it is new

The square-root projection:

- is anchored to dense frontier;
- uses the active-pair tension `abs(IEN - f)`;
- uses the odd-part scale;
- can jump directly into a far-ahead pair;
- does not simply enumerate each value in between.

## Limitation

It still depends on the empirical fact that the generated values are prime.

The formula does not prove:

```text
ceil(sqrt(...)) produces a prime state
```

and the hard-state failures show that this relationship is conditional rather
than universal.

## Proof-oriented value

The useful lemma would be:

```text
If either square-root projection pair survives PD,
it can replace that fallback sequence safely.
```

That lemma is conditional and easy to state, but it does not prove availability
of a surviving projection.

## Next step

Before expanding this formula:

1. classify the 104 successes by `q1` versus `q2`;
2. compare projection landing position to prime gaps;
3. test whether a small second transformation can recover the 1537 failures
   without turning back into exhaustive search.

## Mathematical status

Experiment 29 is the first materially new expression experiment in the
research path.

It discovers 104 genuine fallback shortcuts through 250000, including a deep
hard case, but fails at 1537 genuine fallback states.

It is evidence for a useful new block, not a proof or complete replacement.

## Raw files

```text
experiment_29_frontier_sqrt_projection.py
test_experiment_29_frontier_sqrt_projection.py
experiment_results/experiment_29/29_frontier_sqrt_projection.csv
experiment_results/experiment_29/29_frontier_sqrt_projection_summary.txt
```
