# DQ2u-L0 Weaker Variant Test

## Purpose

Propose a strictly weaker candidate than DQ2u-L1 and test whether it still
closes S3.

## Candidate DQ2u-L0

```text
For every valid fallback state and even IEN, there exists at least one witness
pair (p, q) with p+q=IEN such that:
  1) p is in the active scan interval,
  2) q is prime,
  3) when scan reaches p, either q is already admitted in PD or q itself
     is scan-reachable before exhaustion.
```

Compared to L1, L0 does not quantify over all needed q in the interval; it
requires only one witness path per fallback state.

## S3 closure test

S3 needs certifiable readiness emergence for the witness route used in V1.

From L0:

1. witness path exists by assumption;
2. if q already in PD at p-step, certification can trigger immediately;
3. if q scan-reachable before exhaustion, DQ1 + trigger logic gives eventual
   admission/certifiable state along that same path.

Therefore:

```text
L0 is sufficient to close S3 for witness-path arguments.
```

## Strength comparison (L0 vs L1)

```text
L0 appears weaker than L1 (existential witness route vs universal needed-q).
```

Open point:

```text
Whether L0 is still Goldbach-equivalent in burden is unresolved.
```

## Current conclusion

```text
DQ2u-L0 is a viable weaker replacement candidate for S3.
```

Next required proof check:

1. non-circularity under DQ4;
2. strict-weakness test against O4-level burden.

Current DQ4 check for L0:

```text
DQ4_L0_NON_CIRCULAR_AUDIT.md
```
