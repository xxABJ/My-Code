# M1 Draft: Certification Bridge

## Goal

Discharge M1 from `A1_PROOF_SKELETON_O4.md` without overclaiming.

M1 target:

```text
If fallback has a true witness pair (p, IEN-p), the machine certifies
a pair before scan exhaustion.
```

## What is already formalized from machine semantics

### Lemma M1a (scan fairness)

In fallback mode, `odd_candidate` increases by `+2` each scan action and each
odd candidate in the scan interval is visited at most once.

Consequence:

```text
If a witness candidate lies in the scan interval, it is reached in finite steps.
```

This follows directly from the fallback loop structure used in
`experiment_37_fallback_termination_claim.py`.

### Lemma M1b (recognition trigger)

After each candidate admission step, the machine immediately checks:

1. `_known_pair()`
2. `_local_repair()`

So whenever state conditions for either checker become true, completion happens
in that same iteration.

## Remaining bridge gap

What is **not** yet proved from O1-O3 alone:

```text
A purely arithmetic witness pair (p, IEN-p) being prime implies
the machine has both values in certifiable state form in time.
```

This is exactly where assumption strength matters.

## Refined assumption for a clean bridge

Use the following A1-refined form for M1:

```text
A1r:
For every fallback state at even IEN, there exists a witness pair (p, q),
q = IEN-p, such that:
  (i) p and q are prime,
  (ii) at least one of {p, q} is in the fallback scan interval,
  (iii) when scanned, the other member is already in PD or becomes scanned
        before interval exhaustion.
```

Under A1r + M1a + M1b, machine-level pair certification follows.

## Conditional conclusion

```text
A1r + O1/O2/O3 => M1
```

This is a conditional machine theorem draft, not an unconditional theorem.

## Next strict action

Classify relation between A1 and A1r:

1. `A1 => A1r` (ideal), or
2. `A1r` is strictly stronger than `A1`, or
3. `A1r` is Goldbach-equivalent in this setting.

That classification determines whether proof progress is genuine reduction or
just assumption re-labeling.

Current classification draft:

```text
A1_A1R_CLASSIFICATION_DRAFT.md
```
