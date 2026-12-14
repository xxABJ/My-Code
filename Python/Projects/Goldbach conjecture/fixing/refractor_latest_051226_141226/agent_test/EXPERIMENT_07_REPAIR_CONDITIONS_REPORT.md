# Experiment 07: Repair-Condition Analysis

## Why this experiment was needed

Earlier experiments treated arbitrary repairs as possibly masking a bad formula.
The user's objection was valid:

> Repairs may be part of the discovery method, not defects added afterward.

Experiment 07 therefore asks:

```text
Under what conditions do historical repairs actually produce the required
missing value?
```

## Result

```text
Missing-state cases:                 404
Cases resolved locally:                9
Cases unresolved locally:            395

Successful expression side:
    np1-side:                          8
    state equation:                    1
    np2-side alone:                    0
```

The result does not prove that arbitrary repairs are the answer. It gives a
specific reason to investigate one repair family:

```text
the np1-side expression
```

Eight of the nine successful cases involved `np1`, including equivalent forms
such as:

```text
f - odd_part
ien - np2
np1 - 2
```

## Successful IEN values

```text
8, 12, 18, 24, 48, 96, 224, 384, 768
```

Their powers-of-two valuations were:

```text
3, 2, 1, 3, 4, 5, 5, 7, 8
```

Failures occurred at every corresponding valuation:

```text
1, 2, 3, 4, 5, 6, 7, 8, 9
```

Therefore, power-of-two valuation is not alone a reliable separator.

It may still be part of the condition, but it is insufficient.

## Detailed successful cases

| IEN | Missing | `np1` | Missing - `np1` | Operation |
|---:|---:|---:|---:|---|
| 8 | 5 | 4 | 1 | `ien - largest(PD)` |
| 12 | 7 | 7 | 0 | `np1` / `f - odd` |
| 18 | 13 | 5 | 8 | `np2` |
| 24 | 19 | 19 | 0 | `np1` / `f - odd` |
| 48 | 43 | 43 | 0 | `np1` / `f - odd` |
| 96 | 89 | 91 | -2 | `np1 - 2` |
| 224 | 211 | 211 | 0 | `np1` / `f - odd` |
| 384 | 379 | 379 | 0 | `np1` / `f - odd` |
| 768 | 761 | 763 | -2 | `np1 - 2` |

The important pattern is:

```text
missing prime = np1          in 5 cases
missing prime = np1 - 2      in 2 cases
```

There are only two observed correction distances on the `np1` side:

```text
0
-2
```

## What this means

The justified repair hypothesis is no longer:

```text
try arbitrary transformations until one works
```

It is:

```text
For some states, np1 is the missing prime.
For another family of states, np1 - 2 is the missing prime.
```

That is a concrete transition hypothesis:

```text
missing prime = np1 - delta
```

where the observed deltas are:

```text
delta ∈ {0, 2}
```

The next task is to determine the condition that selects delta 0 or delta 2.

## Candidate conditions for the `np1 - delta` branch

The two `np1 - 2` cases were:

```text
IEN 96:
    odd_part = 3
    np1 = 91
    missing = 89

IEN 768:
    odd_part = 3
    np1 = 763
    missing = 761
```

This is a promising restricted observation:

```text
odd_part = 3
power-of-two valuation = 5 or 8
np1 itself is composite
np1 - 2 is prime
```

The `delta = 0` examples include:

```text
odd_part = 3 at IEN 12, 24, 48, 384
odd_part = 7 at IEN 224
```

Therefore, `odd_part = 3` is not enough to select `-2`.

## Correct next experiment

Experiment 08 should focus only on:

```text
missing = np1 - delta
delta ∈ {0, 2}
```

For every missing-state case, record:

1. whether `np1` is certified;
2. whether `np1 - 2` is certified;
3. `odd_part(ien)`;
4. `v2(ien)`;
5. `np1 mod 6`;
6. `largest(PD) mod 6`;
7. `f mod 6`;
8. the previous successful IEN;
9. whether delta 0 or delta 2 creates the required Goldbach component.

The intended branch becomes:

```text
if np1 is accepted:
    use np1
elif np1 - 2 is accepted:
    use np1 - 2
else:
    another historical repair is required
```

That is a constrained repair state, not arbitrary guessing.

## Mathematical status

Experiment 07 supports continuing repair exploration.

It does not establish a proof, but it reduces the broad repair space to one
observable family:

```text
np1 -> np1 - 2
```

The next evidence required is a rule that determines when `-2` is correct and
whether that rule continues beyond the tested range.

## Raw files

```text
experiment_07_repair_conditions.py
test_experiment_07_repair_conditions.py
experiment_results/experiment_07/07_repair_conditions.csv
experiment_results/experiment_07/07_repair_conditions_summary.txt
```
