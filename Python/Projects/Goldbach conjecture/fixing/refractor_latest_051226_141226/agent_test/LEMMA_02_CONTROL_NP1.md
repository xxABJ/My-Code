# Lemma Candidate 02: Control `np1` Alignment

## Statement

If a strict causal prediction equals the control state's `np1`, survives `PD`,
and has a known partner:

```text
P = control_np1
P + Q = IEN
Q in PD
```

then observed cloned successors were dominant or equivalent.

## Evidence

```text
Occurrences: 3
Dominant:    2
Equivalent:  1
Control-dominant: 0
Tradeoff: 0
Action advantage: 11
```

Instances:

```text
IEN 12:   P = 7
IEN 224:  P = 211
IEN 1016: P = 787
```

## Status

Local non-regression candidate. It is weaker than Lemma 01 because one aligned
case was equivalent rather than strictly dominant.
