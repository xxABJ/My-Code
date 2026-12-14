# Experiment 35: Projection Prime-Gap Analysis

## Purpose

After residue admissibility failed as a sufficient condition, Experiment 35
tests whether neighboring prime gaps around the projection landing predict
success.

For each `q` and `IEN-q`, it records:

```text
distance to previous prime
distance to next prime
whether those gaps are symmetric
```

## Result

```text
Rows:       9846
Successes:   315
Failures:   9531
```

Symmetry:

```text
q symmetric:
    successes: 17
    failures: 862

complement symmetric:
    successes: 14
    failures: 831
```

Symmetry is therefore much more common among failures.

## Gap distribution

Common success gap pairs included:

```text
(6,6)
(4,6)
(2,4)
(10,2)
(2,10)
(4,2)
```

These same patterns also occurred frequently among failures:

```text
(2,4)
(4,2)
(2,2)
(4,6)
(6,4)
(6,6)
```

The distributions overlap too strongly to distinguish exact projection
success.

## Exact hit observation

No recorded row had zero-distance/zero-distance neighboring gaps in the way
the initial exact-hit test was defined, because the neighbor function reports
the previous and next distinct primes around a prime landing.

The meaningful condition remains exact membership:

```text
q in PD
IEN-q in PD
```

## What failed

The proposed idea:

```text
projection success occurs when it lands in a recognizable gap shape
```

is not supported.

Both success and failure land inside ordinary small-gap patterns.

The projection works when it exactly reaches prime values, not when a broad
gap geometry distinguishes the region.

## Correct interpretation

The formula controls the landing point.

Prime-gap statistics do not explain why the landing is prime. They describe the
prime neighborhood after the landing is fixed.

Thus:

```text
gap shape is a consequence
not a useful selector
```

## Next step

Do not continue refining gap heuristics.

The sqrt projection and its ±2 shell should be preserved as a bounded
transition block. The proof question remains:

```text
Why are both landing values prime?
```

That question has not been reduced by residues or gap geometry.

## Mathematical status

Experiment 35 rejects gap symmetry and common neighboring-gap patterns as
predictors of exact projection success.

It does not show the projection is random, and it does not invalidate the
finite selector. It shows that the tested prime-gap features do not provide
the missing sufficient condition.

## Raw files

```text
experiment_35_projection_prime_gaps.py
test_experiment_35_projection_prime_gaps.py
experiment_results/experiment_35/35_projection_prime_gaps.csv
experiment_results/experiment_35/35_projection_prime_gaps_summary.txt
```
