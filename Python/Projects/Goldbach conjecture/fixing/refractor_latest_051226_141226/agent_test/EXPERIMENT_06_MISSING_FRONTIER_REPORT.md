# Experiment 06: Missing-Frontier Cases Similar to IEN 8

## Question

IEN 8 creates the earliest missing-state case:

```text
PD = [2, 3]
required pair = 3 + 5
5 is not yet in PD
```

This experiment asks two questions:

1. Is IEN 8 isolated?
2. Can the original local expression operations repeatedly generate the
   missing value in similar cases?

## Method

The harness preserves the original half-prime behavior:

```text
if odd_part(ien) == ien / 2
and odd_part(ien) survives PD:
    add odd_part(ien) to PD
```

At every other IEN, it records:

- the current `PD`;
- the original `_en`, `f`, `np1`, and `np2`;
- a valid Goldbach pair whose required value is missing from `PD`;
- whether one of the original local operations produces that missing value.

The local operations tested were:

```text
np1
np2
np1 - 2
np1 + 2
np2 - 2
np2 + 2
f - odd_part
ien - largest(PD)
ien - np1
ien - np2
odd_part(ien)
ien / 2
```

## Result through IEN 1000

```text
Missing-frontier cases studied:          404
Resolved by a local original operation:    9
Resolved directly by np1 or np2:           6
Unresolved cases:                        395
```

IEN 8 is therefore not isolated. It is the first instance of a large class of
missing-state cases.

## Cases resolved by the local expression

```text
IEN   missing value   example resolution
8     5               ien - largest(PD) = 5
12    7               np1 = 7
18    13              np2 = 13
24    19              np1 = 19
48    43              np1 = 43
96    89              np1 - 2 = 89
224   211             np1 = 211
384   379             np1 = 379
768   761             np1 - 2 = 761
```

The direct `np1`/`np2` cases were:

```text
12, 18, 24, 48, 224, 384
```

The two `np1 - 2` cases were:

```text
96, 768
```

This confirms that the original formula can generate the required missing value
in selected states. It does not do so consistently.

## IEN 8 and IEN-like cases

The early unresolved sequence begins:

```text
16, 20, 28, 30, 32, 36, 40, 42, 44, 50, ...
```

Examples:

```text
IEN 16:
    PD = [2, 3, 5, 7]
    missing pair: 3 + 13
    np1 = 12, np2 = 4

IEN 20:
    PD = [2, 3, 5, 7]
    missing pair: 3 + 17
    np1 = 9, np2 = 11

IEN 28:
    PD = [2, 3, 5, 7, 11, 13]
    missing pair: 5 + 23
    np1 = 19, np2 = 9

IEN 32:
    PD = [2, 3, 5, 7, 11, 13]
    missing pair: 3 + 29
    np1 = 24, np2 = 8
```

The expressions continue to preserve:

```text
np1 + np2 = ien
```

but neither side equals the missing prime needed by the nearest valid pair.

## Interpretation

The original local expression is capable of producing missing frontier values,
but it behaves as an occasional discovery mechanism rather than a complete
frontier rule.

More precisely:

```text
Original expression:
    sum-preserving
    occasionally prime-producing
    not consistently synchronized with the next missing prime
```

The 9 successful cases are important because they are genuine examples where
the original expression found a needed state value without an external prime
checker.

The 395 unresolved cases are equally important because they prevent the
expression, by itself, from serving as an induction rule over every even IEN.

## A pattern worth investigating

The resolved values include:

```text
8, 12, 18, 24, 48, 96, 224, 384, 768
```

Several are powers or multiples of powers:

```text
8
12 = 8 + 4
24 = 3 × 8
48 = 6 × 8
96 = 12 × 8
384 = 48 × 8
768 = 96 × 8
```

This may reflect the use of `odd_part(ien)` and the repeated division-by-2
operation. It is not enough repetition to assert a law, but it is a specific
feature to examine later.

## Most important conclusion

The missing `5` at IEN 8 is not an accidental one-off. Similar missing-state
cases continue throughout the tested range.

The original expression can sometimes discover the required missing prime, but
an additional state-advance rule is required for 395 of 404 tested cases.

## Next useful experiment

Do not search random repairs.

Compare the 9 successful cases with neighboring failures by recording:

```text
odd_part(ien)
valuation by powers of 2
active pair
f
largest PD
which side produced the missing value
```

The successful IEN sequence may reveal a condition under which the original
expression is exact. If that condition can be enlarged, the machine could
become an expression-plus-synchronization system rather than a collection of
repairs.

## Mathematical status

This experiment is finite evidence through IEN 1000. It does not prove the
Goldbach conjecture and does not prove the original expression is generally
complete.

It does answer the immediate question:

```text
IEN 8 is representative, not isolated.
```

## Raw files

```text
experiment_06_missing_frontier.py
test_experiment_06_missing_frontier.py
experiment_results/experiment_06/06_missing_frontier.csv
experiment_results/experiment_06/06_missing_frontier_summary.txt
```
