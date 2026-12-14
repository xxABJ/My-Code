# Lemma Candidate 01: Control `np1 - 2` Alignment

## Statement

Let the control state at an even IEN have:

```text
control_np1 = f - odd_part(IEN)
```

or, in the BIGGER branch:

```text
control_np1 = IEN - largest(PD)
```

Consider the historical correction:

```text
P = control_np1 - 2
Q = IEN - P
```

Candidate lemma:

```text
If:
1. P survives the current PD;
2. Q is already in PD;
3. P is exactly control_np1 - 2;

then:
4. selecting (P, Q) does not regress the next 100-IEN cloned trajectory;
5. for the observed aligned occurrences, it strictly reduces action work.
```

## Scope

Tested through IEN 250000.

Observed:

```text
np1 - 2 causal uses:              23
control-aligned occurrences:       4
aligned dominant outcomes:         4
aligned equivalent outcomes:       0
aligned control-dominant outcomes: 0
aligned tradeoffs:                 0
```

## Exact aligned instances

```text
IEN 28:
    control np1 = 19
    P = 17
    Q = 11
    action advantage = 1

IEN 56:
    control np1 = 39
    P = 37
    Q = 19
    action advantage = 1

IEN 76:
    control np1 = 55
    P = 53
    Q = 23
    action advantage = 5

IEN 80:
    control np1 = 69
    P = 67
    Q = 13
    action advantage = 5
```

## Selectivity

The lemma did not classify all `np1 - 2` uses.

```text
23 np1 - 2 uses total
4 aligned with control np1 - 2
19 not aligned
```

All 19 non-aligned cases were equivalent in the cloned 100-IEN comparison.

Thus the relation distinguishes:

```text
strict improvement:
    prediction = control np1 - 2

neutral correction:
    other np1 - 2 predictions
```

within the observed event set.

## Local proof obligation

The finite evidence suggests a lemma of the form:

```text
Alignment(S, P) ∧ ValidPair(S, P, Q)
    ⇒ Successor_P(S) is locally dominant or equivalent
```

To turn this into a mathematical proof, define:

1. a state transition \(T\);
2. an ordering on successor states;
3. why the ±2 alignment preserves every invariant;
4. why the successor requires no greater backfill;
5. why the relation remains valid at later states.

## What this lemma does not claim

It does not claim:

- that alignment occurs at every IEN;
- that it is the only dominant condition;
- that all `np1 - 2` uses improve work;
- that a 100-IEN cloned horizon proves an infinite horizon;
- that it proves Goldbach's conjecture.

## Current status

```text
Experimental support: strong
Counterexamples: none in aligned occurrences through 250000
Scope: narrow and local
Universality: unproved
```

This is the first preserved lemma candidate in the form:

```text
state condition -> transition consequence
```

## Source experiment

```text
EXPERIMENT_23_NP1_MINUS_2_LEMMA_REPORT.md
experiment_23_np1_minus_2_lemma.py
```
