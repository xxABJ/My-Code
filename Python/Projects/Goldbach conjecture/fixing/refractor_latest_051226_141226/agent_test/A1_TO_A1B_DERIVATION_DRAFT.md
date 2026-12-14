# A1 => A1b Derivation Draft

## Purpose

Attempt a direct derivation of:

```text
A1 => A1b
```

with each step labeled as proved, conditional, or open.

## Statements

A1:

```text
For every fallback state at even IEN, there exists an odd prime p in the
fallback scan interval such that q = IEN-p is prime.
```

A1b:

```text
There exists witness prime p in scan interval with prime q = IEN-p, and:
1) scan reaches p before exhaustion;
2) by scan index max(p, q), both p and q are admitted or immediately
   certifiable by known-pair/local-repair checks.
```

## Derivation attempt

### D1. Existence of witness pair

From A1:

```text
There exists p in scan interval, and q = IEN-p is prime.
```

Status: **proved from assumption A1**.

### D2. Reachability of witness p

From fallback scan fairness (machine semantics):

```text
odd_candidate increases by 2 and visits each odd candidate in interval at most
once before exhaustion.
```

Therefore witness p is reached in finite steps.

Status: **proved (machine-level)**.

### D3. Eventual readiness of q by max(p, q)

Desired:

```text
By the time scan reaches max(p, q), q is admitted or immediately certifiable.
```

What we have:

- q is prime (from A1),
- scan monotonicity over odd candidates (from machine semantics).

Gap:

```text
Prime truth of q does not automatically imply machine-time admission/certifiable
state by that exact index without additional admission-order conditions.
```

Status: **open**.

### D4. Conclude A1b

D4 requires D1 + D2 + D3.

Because D3 is open, full `A1 => A1b` is not yet established.

Status: **not proved**.

## Minimal extra condition candidate

To close D3, add condition Cq:

```text
If q is prime and q <= max(p, q), then machine admission/certification logic
makes q available by the time scan reaches max(p, q).
```

Then:

```text
A1 + Cq => A1b
```

Refined Cq candidates and current minimal form:

```text
CQ_MINIMAL_FORMALIZATION.md
```

## Current conclusion

Safe classification at this stage:

```text
A1 => A1b : open
A1 + Cq-1 => A1b : conditional
```

So this draft improves clarity, but does not yet complete the reduction.
