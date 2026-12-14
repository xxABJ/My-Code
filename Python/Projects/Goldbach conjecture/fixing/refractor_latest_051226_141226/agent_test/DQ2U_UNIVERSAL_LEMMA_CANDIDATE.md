# DQ2u Universal Lemma Candidate

## Purpose

Propose the weakest universal lemma that can close S3 in
`V1_SUFFICIENCY_DERIVATION_DRAFT.md`.

## Target gap (S3)

Need a universal statement ensuring:

```text
when required prime components are scan-reachable,
machine state reaches admitted-or-certifiable readiness.
```

## Candidate DQ2u-L1

```text
For every valid fallback state S at even IEN, and every odd prime q
in the active scan interval, if q is needed as a complement in at least one
prime witness pair for IEN, then by or before the scan step that reaches q,
either:
  (a) q is admitted in PD, or
  (b) known_pair/local_repair certifies a pair containing q.
```

## Why L1 is near-minimal

1. Quantifies only over primes in active scan interval.
2. Requires relevance to at least one witness pair (not all primes).
3. Uses machine-native outcomes only (PD admission or immediate certification).

## Sufficiency role

If DQ2u-L1 holds, then S3 is discharged, and V1 chain becomes:

```text
Aw + T + DQ2u-L1 => O4
```

## Collapse-risk check

Potential collapse point:

```text
Universal witness-pair relevance + guaranteed readiness for all needed q
may still encode full pair-existence burden in machine form.
```

Current classification:

```text
DQ2u-L1 strength vs Goldbach-equivalent burden: open
```

## What would count as real progress

Need one of:

1. derive DQ2u-L1 from strictly machine-side invariants plus a weaker external
   theorem than Goldbach; or
2. prove a strictly weaker variant DQ2u-L0 such that:
   - DQ2u-L0 => S3,
   - DQ2u-L0 is demonstrably weaker than DQ2u-L1.

Without one of these, DQ2u remains a conditional placeholder.

Current L0 variant test:

```text
DQ2U_L0_WEAKER_VARIANT.md
```
