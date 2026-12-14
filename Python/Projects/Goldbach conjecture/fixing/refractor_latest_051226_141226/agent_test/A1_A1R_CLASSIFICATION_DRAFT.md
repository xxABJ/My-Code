# A1 vs A1r Classification Draft

## Purpose

Classify whether the refined bridge assumption `A1r` is:

1. implied by `A1`,
2. strictly stronger than `A1`, or
3. effectively equivalent in this machine setting.

## Definitions

A1:

```text
For every fallback state at even IEN, there exists an odd prime p in the
fallback scan interval such that IEN-p is prime.
```

A1r:

```text
For every fallback state at even IEN, there exists witness pair (p, q),
q = IEN-p, such that:
  (i) p and q are prime,
  (ii) at least one of {p, q} is in the fallback scan interval,
  (iii) when scanned, the other member is already in PD or becomes scanned
        before interval exhaustion.
```

## Direct relation check

### A1 => A1r (unproved)

A1 provides arithmetic witness existence, but does not by itself state machine
timing/certification alignment (A1r-iii).

So this implication is not established yet.

### A1r => A1 (yes)

A1r includes a prime witness pair with one member in scan interval, which is
enough to satisfy A1's existence form.

So A1r logically implies A1.

## Classification status

Current safest classification:

```text
A1r is at least as strong as A1.
A1 => A1r is open.
```

This means A1r is currently a stronger bridge assumption, not yet a reduction
from A1.

## Consequence for proof progress

Using A1r gives a clean conditional machine theorem path:

```text
A1r + O1/O2/O3 => M1 => O4
```

But unless `A1 => A1r` is proved (or replaced with a weaker bridge), this is
not yet evidence that the assumption burden decreased.

## Next strict target

Prove one of:

1. `A1 => A1r` under explicit machine-side conditions; or
2. a weaker bridge `A1b` with `A1 => A1b` and `A1b + O1/O2/O3 => M1`.

If neither succeeds, treat A1r as a conditional theorem scaffold, not a proof
advance on Goldbach itself.

Current A1b candidate draft:

```text
A1B_BRIDGE_CANDIDATE.md
```
