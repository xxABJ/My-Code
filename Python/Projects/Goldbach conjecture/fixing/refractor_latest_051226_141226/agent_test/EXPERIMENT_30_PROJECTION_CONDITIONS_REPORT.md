# Experiment 30: Projection Conditions

## Purpose

Experiment 29 produced two direct projection values:

```text
q1
q2
```

Experiment 30 tests the smallest neighboring corrections:

```text
q1 - 2, q1, q1 + 2
q2 - 2, q2, q2 + 2
```

for every genuine fallback state.

## Result

```text
Fallback states:                    1641
Condition rows:                    9846
Original projection successes:     104
Unique IENs solved by neighbors:    284
```

The neighbor shell increases unique coverage by:

```text
284 - 104 = 180 additional IEN states
```

## Branch/correction counts

| Branch | -2 | 0 | +2 |
|---|---:|---:|---:|
| q1 | 50 | 49 | 49 |
| q2 | 57 | 56 | 55 |

The successes are balanced across all three corrections. None dominates.

## Overlap

```text
252 IENs had exactly one successful branch/correction
32 IENs had two successful branch/correction options
```

No observed IEN required more than two successful options.

This means the added coverage is not merely duplicate counting:

```text
252 / 284 = 88.7%
```

of solved IEN values have one specific successful route.

## Modular pattern

Most successful pairs had both sides in:

```text
6k ± 1
```

Frequently:

```text
(q mod 6, complement mod 6) = (5, 5)
or
(1, 1)
```

This is expected for primes greater than 3 and does not, by itself, choose
which of `-2, 0, +2` will succeed.

## What improved

The projection can now be treated as a six-value shell:

```text
q1 - 2, q1, q1 + 2
q2 - 2, q2, q2 + 2
```

That covers:

```text
284 / 1641 = 17.3%
```

of genuine fallback states.

## What did not improve

The formula still fails on:

```text
1641 - 284 = 1357
```

genuine fallback states.

The neighbor conditions provide no simple rule distinguishing:

- `-2`;
- `0`;
- `+2`.

They are selected by primality testing rather than predicted by a state
invariant.

## Proof interpretation

The larger shell strengthens the conditional block:

```text
If any of the six projected values and its complement survives PD,
the fallback can be skipped.
```

It does not strengthen the availability claim:

```text
one of the six projections will always survive
```

That claim is false in the tested range because 1357 states are not solved by
the shell.

## Correct next direction

Do not continue adding `±4`, `±6`, and so on.

That would recreate sequential search around a projected location and would
no longer be a new expression.

Preserve this shell as:

```text
six-point projection block
```

and move analysis to why 17.3% of states become direct while 82.7% remain
fallback-dependent.

## Mathematical status

The projection shell is a useful, bounded pre-fallback policy.

It is:

- wider than the original square-root projection;
- materially more successful;
- still incomplete;
- still dependent on local prime survival.

## Raw files

```text
experiment_30_projection_conditions.py
test_experiment_30_projection_conditions.py
experiment_results/experiment_30/30_projection_conditions.csv
experiment_results/experiment_30/30_projection_conditions_summary.txt
```
