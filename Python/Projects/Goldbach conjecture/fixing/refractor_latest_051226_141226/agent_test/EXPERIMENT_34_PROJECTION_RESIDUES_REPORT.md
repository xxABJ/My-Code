# Experiment 34: Projection Residue Analysis

## Purpose

Experiment 30 showed 284 unique IEN values solved by the six-point
projection shell.

Experiment 34 asks:

```text
Does avoiding small prime divisors predict whether both projected values are
state-prime?
```

The tested small-prime set was:

```text
3, 5, 7, 11, 13, 17, 19, 23, 29, 31
```

## Result

```text
Projection rows:             9846
Exact pair successes:         316
Failures:                    9530
Fully admissible failures:     391
```

A fully admissible row avoided both sides being divisible by every tested small
prime through 31.

It could still fail exact state primality.

## Admissibility distributions

Exact successes:

```text
303 rows survived all 11 tested residue filters
10 rows survived 9
3 rows survived 10
```

Failures:

```text
391 survived all 11
2530 survived 10
3334 survived 9
2156 survived 8
...
```

The minimum success count was 9 because small values 3 and 5 can themselves be
prime while violating a divisibility filter by equality.

## Common failure mechanism

The most common first small divisor among failures:

```text
3:  6482
5:  1266
7:   528
11:  274
13:  202
17:  112
19:  93
23:  76
29:  56
31:  34
```

There were also 407 failures with no divisor among the listed primes.

## The decisive counterexample class

391 rows were fully admissible but still failed.

Examples:

```text
IEN 2420, q = 1369, complement = 1051
IEN 3104, q = 1681, complement = 1423
IEN 4652, q = 2491, complement = 2161
IEN 5618, q = 2911, complement = 2707
```

These values avoid divisibility by 3 through 31, but at least one later factor
or exact-state failure remains.

## What residue filtering can do

It can remove many impossible cases quickly:

```text
if q or IEN-q is divisible by a small prime
reject the projection
```

That is a valid optimization.

## What residue filtering cannot do

It cannot predict exact success.

The 391 fully admissible failures prove:

```text
small-prime admissibility
does not imply
both values are prime
```

Continuing to more primes would simply approach the original full
state-primality test.

## Implication for proof

Residue classes explain many rejections, but they do not provide a
constructive projection theorem.

At most, they support a necessary condition:

```text
q and IEN-q must avoid every known small divisor
```

They do not supply a sufficient condition:

```text
avoiding those divisors guarantees a prime pair
```

## Correct next direction

Do not continue from residue testing toward another local approximation.

Preserve residue screening as an implementation optimization, but the
proof-oriented question remains:

```text
what guarantees a later-prime-free pair?
```

That is the same availability problem already identified at the
proof-gap checkpoint.

## Mathematical status

Experiment 34 proves a negative classification result:

```text
avoidance through 31 is not sufficient
```

It strengthens the explanation of failures but does not yield a new universal
expression.

## Raw files

```text
experiment_34_projection_residues.py
test_experiment_34_projection_residues.py
experiment_results/experiment_34/34_projection_residues.csv
experiment_results/experiment_34/34_projection_residues_summary.txt
```
