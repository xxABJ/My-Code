# Experiment 13: Frontier-Advance / State-Backfill Bound

## Purpose

Experiment 12 completed through IEN 10000, but part of its progress came from a
block named `FRONTIER_ADVANCE`.

Experiment 13 asks:

```text
How many advance actions are required before the current IEN gets a pair?
```

and whether that number appears bounded.

## Strong-range result

```text
Limit:                            100000
Completed IEN values:              49999
Blocked IEN:                        none
Sequences requiring >1 action:       990
Prediction matches:                  10

Maximum actions:                     35
Maximum-actions IEN:              70664
Maximum odd candidates tested:      204
Maximum candidates IEN:           70664
```

Worst maximum-action values by checkpoint:

```text
1000:    7
5000:   18
10000:  21
25000:  23
50000:  33
100000: 35
```

The observed maximum continued to increase. No constant bound is supported by
the tested range.

## Critical terminology correction

The detailed trace revealed that the action called `FRONTIER_ADVANCE` does not
always move the maximum element of `PD`.

At IEN 70664:

```text
PD maximum before sequence: 51109
PD maximum after sequence:  51109
```

The selector performed 34 discovery actions before finding the pair:

```text
34687 + 35977 = 70664
```

The newly admitted values were:

```text
35573, 35591, 35593, ..., 35977
```

All were below 51109.

Therefore the action is more accurately named:

```text
PD BACKFILL
```

The expression had already placed values far ahead in `PD`, but earlier primes
were missing between the ordinary odd candidate and the largest `PD` value.

The selector was filling holes in the state.

## What was actually measured

The 990 long sequences measure:

```text
how many missing primes must be backfilled
before an IEN partner becomes available
```

They do not measure:

```text
how far the maximum prime must advance
```

This is a significant distinction:

```text
large maximum PD value
does not imply dense PD state
```

## Worst sequence

The worst observed sequence was IEN 70664:

```text
Starting maximum PD:       51109
Final maximum PD:          51109
Candidates tested:           204
Primes backfilled:            34
Actions required:             35
Resulting pair:        34687 + 35977
```

The final pair used a backfilled prime, `35977`, below the previously known
maximum.

This directly shows why a proof based only on the largest PD value is
insufficient.

## Prediction result

Only 10 sequences matched a stored expression prediction.

Examples included:

```text
IEN 8    -> 5
IEN 44   -> 31
IEN 122  -> 103
IEN 362  -> 283
IEN 1964 -> 1087
```

Predictions occasionally identify a backfilled value, but they did not
usually eliminate the sequence.

## Bound conclusion

A constant bound is not supported.

```text
Maximum actions increased:
7 -> 18 -> 21 -> 23 -> 33 -> 35
```

This could continue growing. A finite computation cannot prove or disprove
unbounded growth from these checkpoints alone.

The 100000 run establishes:

```text
Every tested sequence was finite.
```

It does not establish:

```text
Every possible sequence is finite.
Every sequence is bounded by a fixed constant.
The density gap has a theorem-derived bound.
```

## Why the selector still completes

The selector succeeds because the independent odd candidate eventually
encounters missing primes and inserts them.

That is a completeness mechanism:

```text
scan low state forward
fill missing primes
retry the current IEN
```

It is not yet a proof obtained from the original `_en -> f -> np1/np2`
expression.

It is evidence that a synchronization block is sufficient in the tested range.

## New state model

Experiment 13 suggests two separate PD measures:

```text
peak(PD)   = largest generated value
dense(PD)  = how far the ordinary odd front has been completed
```

The original state can have:

```text
dense(PD) < peak(PD)
```

Backfill actions reduce that gap.

The important next quantity is not:

```text
peak - IEN
```

but:

```text
peak(PD) - dense_frontier(PD)
```

## Correct next target

The missing theorem is now more precise:

```text
Does the original expression predict or bound the number of holes before the
next required pair?
```

Record:

```text
peak(PD)
dense_frontier(PD)
density_gap
number of backfilled primes
number of tested odd candidates
whether prediction matched a hole
whether pair completion followed from a backfilled value
```

The proposed proof-oriented question becomes:

> Is there a state-expressible bound on the density gap, or must the machine
> perform ordinary sequential advancement?

## Mathematical status

Experiment 13 demonstrates:

- finite completion through 100000;
- no observed blocked IEN;
- no constant action bound in the tested checkpoints;
- a meaningful distinction between peak prediction and dense state;
- weak prediction-match contribution (10 sequences).

It does not prove an unbounded-action claim and does not prove Goldbach's
conjecture.

It does identify the strongest remaining obstacle:

```text
sparse far-ahead predictions do not replace dense prime-state
completion
```

## Raw files

```text
experiment_13_frontier_bound.py
test_experiment_13_frontier_bound.py
experiment_results/experiment_13/13_frontier_sequences.csv
experiment_results/experiment_13/13_frontier_bound_summary.txt
```
