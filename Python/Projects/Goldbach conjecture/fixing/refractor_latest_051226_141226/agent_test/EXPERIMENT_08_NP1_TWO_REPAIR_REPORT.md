# Experiment 08: `np1` versus `np1 - 2`

## Question

Experiment 07 reduced the successful repair family to:

```text
missing value = np1
missing value = np1 - 2
```

Experiment 08 tests the proposed decision rule:

```text
if np1 is accepted by current PD:
    select np1
elif np1 - 2 is accepted:
    select np1 - 2
else:
    unresolved
```

## Result

```text
Cases:                               404
Correct missing value is np1:          5
Correct missing value is np1 - 2:      2
Missing value is neither:            397

Rule selects the actual missing value: 7
Rule accuracy for missing value:        1.73%
False np1 selections:                  136
False np1 - 2 selections:              121
```

The rule can produce a state-valid prime, but it is not selective enough to
identify the prime required by the missing Goldbach pair.

## Difference between validity and relevance

The rule asks:

```text
Is this candidate prime relative to PD?
```

The missing-frontier question asks:

```text
Is this candidate the missing component of the current even number?
```

Those are different tests.

Experiment 08 shows that many `np1` and `np1 - 2` values survive divisibility
while not being the required component for the current IEN.

This is the reason the rule has a low selection accuracy:

```text
prime validity is insufficient
pair relevance is also required
```

## The two `np1 - 2` cases

Both observed `-2` corrections had the same compact signature:

```text
IEN 96:
    odd_part = 3
    np1 = 91
    np1 mod 6 = 1
    np1 - 2 = 89
    89 mod 6 = 5

IEN 768:
    odd_part = 3
    np1 = 763
    np1 mod 6 = 1
    np1 - 2 = 761
    761 mod 6 = 5
```

Thus:

```text
odd_part = 3
np1 mod 6 = 1
np1 - 2 mod 6 = 5
```

was shared by both successful `-2` corrections.

This signature is meaningful enough for a restricted follow-up, but two cases
are not enough for a general rule.

## Why `np1` can be wrong even when valid

For the nearest missing pair `(left, right)`, a candidate is relevant only if:

```text
candidate == left
or
candidate == right
```

The current `np1` formula creates many primes in the correct sum equation, but
the equation does not require either side to be the nearest missing pair.

Consequently:

```text
np1 + np2 = ien
```

guarantees only sum preservation. It does not identify which of the many
possible decompositions of `ien` contains the next frontier prime.

## Status of the repair idea

The repair idea has not been disproven entirely.

What was disproven is the simple rule:

```text
pick the first valid value among np1 and np1 - 2
```

That rule produces 257 prime selections that are not the missing component in
the tested cases.

A useful repair must include a relevance condition, for example:

```text
candidate + an existing PD value = ien
```

This turns the repair into:

```text
if np1 survives PD and ien - np1 is in PD:
    select np1
elif np1 - 2 survives and ien - (np1 - 2) is in PD:
    select np1 - 2
```

The pair test must precede acceptance.

## Next experiment

Experiment 09 should test:

```text
np1 repair state
np1 - 2 repair state
required partner = ien - candidate
partner in PD
```

This is the smallest addition that addresses why Experiment 08 failed:

```text
candidate validity + pair relevance
```

It will determine whether the constrained repair can complete a pair with the
existing state instead of merely producing another prime.

## Mathematical status

Experiment 08 establishes:

- a consistent `mod 6` signature for the two observed `-2` cases;
- no evidence that validity alone selects the needed frontier value;
- a specific requirement for the next state condition: the partner must
  already belong to `PD`.

It does not establish a proof or a globally valid repair rule.

## Raw files

```text
experiment_08_np1_two_repair.py
test_experiment_08_np1_two_repair.py
experiment_results/experiment_08/08_np1_two_repair.csv
experiment_results/experiment_08/08_np1_two_repair_summary.txt
```
