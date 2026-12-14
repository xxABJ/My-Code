# A1b Bridge Candidate

## Purpose

Define a weaker bridge assumption than A1r, then target:

```text
A1 => A1b
and
A1b + O1/O2/O3 => M1
```

This is the next required reduction step.

## A1 (reference)

```text
For every fallback state at even IEN, there exists an odd prime p in the
fallback scan interval such that IEN-p is prime.
```

## Proposed weaker bridge A1b

```text
For every fallback state at even IEN, there exists a witness prime p in the
fallback scan interval with prime complement q = IEN-p, and:

1) fallback scan reaches p before exhaustion; and
2) by the time scan reaches max(p, q), both p and q have been admitted or
   are immediately certifiable by known-pair/local-repair checks.
```

Notes:

- A1b removes A1r's stronger timing wording tied to "already in PD at p-step".
- A1b keeps only what the machine needs for eventual certification.

## Why A1b is plausibly weaker than A1r

A1r requires pair readiness at the witness step or guaranteed readiness before
exhaustion through stronger per-step timing language.

A1b requires only eventual readiness by `max(p, q)` under scan monotonicity.

## Proof obligations opened by A1b

To establish reduction progress, prove:

1. `A1 => A1b` using scan fairness and admission monotonicity.
2. `A1b + O1/O2/O3 => M1` using immediate post-admission certification checks.

Current derivation draft for (1):

```text
A1_TO_A1B_DERIVATION_DRAFT.md
```

Current minimal Cq formalization:

```text
CQ_MINIMAL_FORMALIZATION.md
```

## Failure condition

If `A1 => A1b` cannot be shown without importing a Goldbach-equivalent claim,
then A1b is not a true weakening and theorem progress is still blocked at O4.
