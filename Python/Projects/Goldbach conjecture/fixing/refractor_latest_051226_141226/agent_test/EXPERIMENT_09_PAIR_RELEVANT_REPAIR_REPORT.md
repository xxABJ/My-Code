# Experiment 09: Pair-Relevant `np1` Repair

## Question

Experiment 08 showed that valid `np1` candidates were often irrelevant to the
missing Goldbach pair.

Experiment 09 therefore added the pair condition:

```text
candidate survives PD
and
ien - candidate is already in PD
```

The candidate sources were restricted to:

```text
np1
np1 - 2
np1 + 2
```

## Result

```text
Missing-state cases:                 404
Candidate rows tested:              1212
Relevant pairs found:                108
Exact missing-frontier pairs:          7
False relevant pairs:                101
Cases unresolved:                    397
```

The complement condition improved meaningfully over prime-validity alone:

```text
257 false prime selections in Experiment 08
101 false relevant-pair selections in Experiment 09
```

However, “forms any Goldbach pair” still does not mean “adds the required next
state.”

## Exact repairs

The seven exact missing-frontier recoveries were:

```text
IEN 12:  np1       = 7   + 5
IEN 24:  np1       = 19  + 5
IEN 48:  np1       = 43  + 5
IEN 96:  np1 - 2   = 89  + 7
IEN 224: np1       = 211 + 13
IEN 384: np1       = 379 + 5
IEN 768: np1 - 2   = 761 + 7
```

The `np1 + 2` source produced no exact missing-frontier pair in this range.

## Why there are still false relevant pairs

An IEN can have several valid Goldbach pairs.

The machine may find:

```text
candidate + known_PD_value = ien
```

while the missing frontier pair is:

```text
another_prime + missing_prime = ien
```

The generated pair is valid, but it does not necessarily introduce the
particular value that advances the known state.

Thus:

```text
valid Goldbach pair
≠
required state-advance pair
```

## Two conditions now separated

### Pair condition

```text
candidate is valid
ien - candidate is in PD
```

This is a statement about the current IEN.

### Frontier condition

```text
candidate extends the known PD frontier
or fills the next missing prime state
```

This is a statement about future PD progression.

Experiment 09 satisfies the first condition in 108 rows but only the second in
7 rows.

## The meaningful surviving pattern

The two corrected `-2` cases remain:

```text
IEN 96:  91 - 2 = 89, partner 7
IEN 768: 763 - 2 = 761, partner 7
```

Both use the same small known partner:

```text
7
```

The direct `np1` cases used partners:

```text
5, 5, 5, 13, 5
```

This creates a narrow hypothesis:

```text
frontier recovery may be driven by a small fixed partner
```

rather than by the arbitrary value of the larger `candidate`.

## Next experiment

Experiment 10 should test the small-partner view:

```text
for each known small prime in PD:
    candidate = ien - partner
    apply the np1, np1 ± 2 relationship
```

Group by partner:

```text
3, 5, 7, 11, 13, ...
```

The question becomes:

> Is the missing value produced when `np1` or `np1 - 2` aligns with one of a
> small recurring partner family?

## Proof status

Experiment 09 did not produce an induction rule, but it removed another
unsupported condition.

```text
candidate must be prime
candidate's complement must be in PD
candidate must also equal the required frontier advance
```

Only seven cases passed all three conditions through IEN 1000.

## Raw files

```text
experiment_09_pair_relevant_repair.py
test_experiment_09_pair_relevant_repair.py
experiment_results/experiment_09/09_pair_relevant_repair.csv
experiment_results/experiment_09/09_pair_relevant_repair_summary.txt
```
