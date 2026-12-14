# DQ1/DQ2 Transition Proof Draft

## Scope

This draft is theorem-first and code-semantic. It does not use bounded-range
results as proof steps.

## DQ1: Scan-order lemma

Target:

```text
Fallback visits odd candidates in nondecreasing order with no skipped odd in
the active scan interval.
```

### Derivation from transition rules

From fallback loop semantics:

1. `candidate` is set to current `odd_candidate`.
2. `odd_candidate` is incremented by exactly `+2` each loop.
3. If `candidate > IEN`, fallback exhausts and returns failure.

Therefore:

- every visited candidate is odd and strictly increasing;
- visited candidates form the arithmetic progression:
  `start_odd_candidate, start_odd_candidate+2, ...`;
- no odd value in this progression is skipped.

### DQ1 status

```text
DQ1 = pass (transition-rule derivation complete)
```

## DQ2: Admission/certification trigger lemma

Target:

```text
Whenever a needed prime q becomes scan-reachable, machine rules guarantee
either PD admission or immediate certifiable pair state.
```

### What is proved directly from rules

Per fallback iteration:

1. If `candidate` is state-prime and not in PD, it is appended to PD.
2. Immediately after that, `_known_pair()` is checked.
3. If not found, `_local_repair()` is checked.
4. If either succeeds, completion occurs in the same iteration.

So the trigger mechanism is immediate once required values are present in
certifiable form.

### Remaining universal gap

Not yet proved from transition rules alone:

```text
For every fallback state, every needed complement prime will reach
admitted-or-certifiable status without requiring an external pair-existence
assumption.
```

This is the same theorem-strength boundary previously isolated by Cq-1.

### DQ2 status

```text
DQ2 = partial
```

Passed sub-part:

```text
Immediate trigger correctness once certifiable state exists.
```

Open sub-part:

```text
Universal guarantee that certifiable state must occur in all fallback states.
```

## Combined status snapshot

```text
DQ1 = pass
DQ2 = partial
DQ3 = open
DQ4 = open
```

Hence Cq-1 is not discharged yet.

Non-circular dependency analysis for DQ4 is tracked in:

```text
DQ4_NON_CIRCULAR_AUDIT.md
```
