# Experiment 11: Strong Family Extension

## Purpose

Experiment 10 identified three exact local families:

```text
Family A: np1 + 5 = ien
Family B: (np1 - 2) + 7 = ien
Family C: np1 + 13 = ien
```

Experiment 11 extends those families from IEN 1000 to IEN 100000 using the same
original-expression/missing-frontier state path as Experiments 06–10.

## Falsification targets

A family would be considered general frontier evidence if it:

1. continued occurring across the full range;
2. regularly produced a state-prime candidate;
3. repeatedly produced the **next** frontier prime;
4. did not stop at a fixed early boundary.

## Overall result

```text
Limit:                            100000
Total family occurrences:            23

partner 5 / np1:
    occurrences:                       7
    state-prime candidates:            4
    next-frontier occurrences:         1
    last occurrence:               12288

partner 7 / np1 - 2:
    occurrences:                       7
    state-prime candidates:            6
    next-frontier occurrences:         0
    last occurrence:               12288

partner 13 / np1:
    occurrences:                       9
    state-prime candidates:            6
    next-frontier occurrences:         0
    last occurrence:               57344
```

## Checkpoint survival

### Partner 5

```text
through 1,000:      6 occurrences
through 5,000:      6
through 10,000:     6
through 25,000:     7
through 100,000:    7
```

No occurrence appears after IEN 12288.

### Partner 7

```text
through 1,000:      6 occurrences
through 5,000:      6
through 10,000:     6
through 25,000:     7
through 100,000:    7
```

No occurrence appears after IEN 12288.

### Partner 13

```text
through 1,000:      4 occurrences
through 5,000:      6
through 10,000:     7
through 25,000:     7
through 50,000:     8
through 100,000:    9
```

The last occurrence is IEN 57344.

## Important occurrences

```text
IEN 12:      np1 + 5 = 7 + 5
             next-frontier occurrence: yes

IEN 24:      np1 + 5 = 19 + 5
             (np1 - 2) + 7 = 17 + 7

IEN 48:      np1 + 5 = 43 + 5
             (np1 - 2) + 7 = 41 + 7

IEN 96:      np1 + 5 = 91 + 5       (candidate not state-prime)
             (np1 - 2) + 7 = 89 + 7

IEN 224:     np1 + 13 = 211 + 13

IEN 384:     np1 + 5 = 379 + 5
             (np1 - 2) + 7 = 377 + 7

IEN 768:     np1 + 5 = 763 + 5
             (np1 - 2) + 7 = 761 + 7

IEN 12288:   np1 + 5 = 12283 + 5
             (np1 - 2) + 7 = 12281 + 7
```

The fact that partner 5 and partner 7 recur at the same IEN is algebraic:

```text
(np1 - 2) + 7 = np1 + 5
```

They are two spellings of the same `IEN` condition, not two independent
families.

## Strongest negative result

Only one of 23 occurrences produced the immediate next frontier prime:

```text
IEN 12 -> 7
```

The other 22 family occurrences either:

- produced a value below the current frontier;
- produced a future value but skipped the next required prime;
- or produced a non-prime candidate relative to the evolved state.

Therefore, the family equations can create candidates and sometimes valid
primes, but they do not function as a next-state or frontier-advance law.

## Why the families recur

The simultaneous partner-5 and partner-7 forms reduce to:

```text
IEN = np1 + 5
```

and:

```text
IEN = (np1 - 2) + 7 = np1 + 5
```

so those rows are not independent evidence.

The partner-13 family is distinct:

```text
IEN = np1 + 13
```

but its candidates also did not become the next frontier prime.

## Proper conclusion

The small-partner patterns do not survive as a general mechanism through the
100000 range.

They are:

- real in the historical expression;
- occasionally prime-producing;
- clustered around a small set of IEN values;
- unable to advance the frontier systematically.

The strong extension therefore falsifies:

```text
partner 5/7/13 + np1 form a complete frontier law
```

## What remains useful

The experiment does not erase the following observations:

1. The original expression preserves the IEN sum.
2. It occasionally generates a required or valid future prime.
3. Certain relationships recur at powers-of-two-like IEN values.
4. The `-2` operation and partner 7 reflect the same equation as partner 5.

But these observations are now best treated as local transition phenomena, not
a complete prime-front or proof mechanism.

## Recommended direction

Stop extending the same partner families.

Instead, return to the original script and test a broader but still controlled
rule:

```text
the transition may require choosing between:
1. advance PD frontier;
2. search a pair for current IEN;
3. preserve a future prediction.
```

In other words, the proof-oriented question should become:

> Is there a state condition deciding which of these three actions must happen?

That is different from repeatedly tuning partner offsets.

## Mathematical status

This strong-range experiment is finite evidence through 100000. It rejects
the proposed partner families as complete laws and preserves them only as
local historical behavior.

It does not prove Goldbach's conjecture and does not prove that no other
transition can be extracted from the original expression.

## Raw files

```text
experiment_11_family_extension.py
test_experiment_11_family_extension.py
experiment_results/experiment_11/11_family_extension.csv
experiment_results/experiment_11/11_family_extension_summary.txt
```
