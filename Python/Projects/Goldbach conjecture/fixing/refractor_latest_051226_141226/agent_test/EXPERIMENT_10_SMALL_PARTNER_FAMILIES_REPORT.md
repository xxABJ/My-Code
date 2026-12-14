# Experiment 10: Small-Partner Families

## Question

Can the original expression's successful repairs be explained by recurring
small partners?

For each missing-frontier case, the experiment tested:

```text
partner = a known small prime in PD
candidate = ien - partner
candidate ?= np1, np1 - 2, or np1 + 2
```

## Result

```text
Missing-state cases:                 404
Small-partner rows:                 4361
Cases with an identified partner:    401
Exact np1-family relations:            7
```

The 401 identified missing values were distributed across partners:

| Partner | Missing-value cases |
|---:|---:|
| 3 | 122 |
| 5 | 113 |
| 7 | 75 |
| 11 | 40 |
| 13 | 24 |
| 19 | 14 |
| 17 | 5 |
| 31 | 5 |
| 23 | 3 |

This shows that partner `3` is the most common producer of the nearest missing
pair overall, while the exact expression successes concentrate elsewhere.

## Exact expression-family cases

Only seven cases aligned with `np1`, `np1 - 2`, or `np1 + 2`:

| IEN | Partner | Complement | Relation |
|---:|---:|---:|---|
| 12 | 5 | 7 | `np1` |
| 24 | 5 | 19 | `np1` |
| 48 | 5 | 43 | `np1` |
| 96 | 7 | 89 | `np1 - 2` |
| 224 | 13 | 211 | `np1` |
| 384 | 5 | 379 | `np1` |
| 768 | 7 | 761 | `np1 - 2` |

The exact groups were:

```text
partner 5  + np1       : 4 cases
partner 7  + np1 - 2   : 2 cases
partner 13 + np1       : 1 case
```

No exact `np1 + 2` case occurred.

## Interpretation

The exact successes are more organized than arbitrary repairs:

```text
partner 5  -> use np1
partner 7  -> use np1 - 2
partner 13 -> use np1
```

The `7 / np1 - 2` pair is especially stable:

```text
96  - 7 = 89  = 91 - 2
768 - 7 = 761 = 763 - 2
```

However, this is a **conditional pattern**, not a complete partner law:

- partner 3 accounts for 122 missing cases;
- no exact expression recovery used partner 3;
- 394 missing-state cases do not have an exact relation to the restricted
  `np1 ± 2` family.

## Why this experiment matters

It converts two previous observations into a more precise hypothesis:

```text
The original expression may predict a frontier prime through a preferred
small-partner family, rather than by directly generating the next prime.
```

For the exact successes:

```text
np1 = ien - partner
```

or:

```text
np1 - 2 = ien - partner
```

The partner is not random in the observed exact set. It is 5, 7, or 13.

## Rejection boundary

This hypothesis should be rejected if extended ranges do not preserve one of
these partner-relation families.

It should also not be used to claim that 3, 11, 19, and other partners are
explained by the same rule.

## Best next experiment

Extend only the exact successful families, rather than adding another general
repair:

### Family A

```text
partner = 5
condition: np1 + 5 = ien
```

### Family B

```text
partner = 7
condition: (np1 - 2) + 7 = ien
```

### Family C

```text
partner = 13
condition: np1 + 13 = ien
```

Run these families through a larger IEN limit and record:

```text
number of occurrences
whether candidate is prime
whether candidate is the next frontier prime
whether the family is eventually followed by failure
```

This preserves the observed historical structure while imposing a clear
falsification test.

## Mathematical status

Experiment 10 found seven exact examples of partner-conditioned repair:

```text
partner 5  / np1
partner 7  / np1 - 2
partner 13 / np1
```

It does not establish that these families continue indefinitely, nor that
they generate every missing prime.

The result is specific enough to extend but not broad enough to claim a proof.

## Raw files

```text
experiment_10_small_partner_families.py
test_experiment_10_small_partner_families.py
experiment_results/experiment_10/10_small_partner_families.csv
experiment_results/experiment_10/10_small_partner_families_summary.txt
```
