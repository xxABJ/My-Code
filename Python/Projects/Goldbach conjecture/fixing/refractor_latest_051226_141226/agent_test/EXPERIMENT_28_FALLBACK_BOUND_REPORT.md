# Experiment 28: Fallback-Bound Analysis

## Purpose

Experiment 27 established that genuine fallback is responsible for universal
completion in the tested selector.

Experiment 28 asks whether the observed fallback distance satisfies a simple
sublinear bound:

```text
dense advance <= log(IEN)^2
dense advance <= sqrt(IEN)
dense advance <= IEN / 2
```

These are empirical comparisons only. Passing one would not prove it for all
integers.

## Result

```text
Fallback states:                    1641
Maximum dense advance:               948
Maximum at IEN:                    160304
Maximum advance / IEN:             0.375
```

## Bound checks

### `log(IEN)^2`

```text
All states bounded: no
Violations: 41
```

The fallback therefore cannot be summarized by a log-squared bound in the
tested range.

### `sqrt(IEN)`

```text
All states bounded: no
Violations: 69
```

The fallback also cannot be summarized by a square-root bound in the tested
range.

### `IEN / 2`

```text
All states bounded: yes
```

This is essentially the trivial search range for an odd candidate below the
half interval. It is not a useful proof improvement.

## Worst measured case

At IEN 160304:

```text
dense frontier advance: 948
474 odd candidates tested
86 primes admitted
```

The ratio:

```text
948 / 160304 = approximately 0.0059
```

Although the absolute worst ratio elsewhere reached:

```text
0.375
```

that largest ratio came from a smaller range and is not representative of the
absolute largest interval.

## Meaning

No strong simple bound was recovered.

In particular, the experiment does not justify:

```text
the gap is polynomially small
the gap is logarithmically small
the gap has a theorem-derived square-root bound
```

The observed state remains much weaker:

```text
fallback searches within the ordinary odd interval
and it completed in every measured state
```

## Why this is important

The proof obstruction is now explicit.

The expression provides preferred transitions, but when it misses, the system
relies on exhaustive dense-state search. A proof of the full method would need
an independent theorem explaining termination of that search.

That theorem would be close to the original difficulty of proving a Goldbach
representation: the machine must guarantee that scanning eventually reaches
a prime whose complement is also prime.

## Do not infer

Do not infer from this experiment that:

- a Goldbach counterexample exists;
- fallback is unbounded;
- the fallback has no mathematical structure;
- Bertrand/postulate-like reasoning is invalid.

The experiment only shows that the tested simple bounds do not dominate the
observed search interval.

## Correct next direction

Stop using empirical fallback bounds as if they were proof steps.

The next responsible milestone is a proof-gap report that distinguishes:

1. what the expression has been shown to do;
2. what the finite selector has verified;
3. which conditional lemmas are supported;
4. the exact unproved universal fallback claim.

After that, research should focus on deriving or discovering a new bound, not
running more scale variants with the same mechanism.

## Mathematical status

Experiment 28 found:

```text
41 violations of log^2 bound
69 violations of sqrt bound
0 violations of the half-interval bound
```

Only the trivial exhaustive bound survived.

## Raw files

```text
experiment_28_fallback_bound.py
test_experiment_28_fallback_bound.py
experiment_results/experiment_28/28_fallback_bounds.csv
experiment_results/experiment_28/28_fallback_bound_summary.txt
```
