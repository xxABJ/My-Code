# DQ4-L0 Non-Circular Audit

## Purpose

Run DQ4 specifically against `DQ2u-L0` to check whether the weaker S3 bridge
is genuinely non-circular.

## Inputs

- `Aw` from `AW_MINIMAL_VIABILITY_CHECK.md`
- `T` transition semantics (DQ1 + trigger logic)
- `DQ2u-L0` from `DQ2U_L0_WEAKER_VARIANT.md`

## Chain under test

```text
Aw + T + DQ2u-L0 => O4
```

## Non-circular checks

### L0-NC1: Does DQ2u-L0 assume O4 directly?

Result:

```text
No direct O4 statement appears in L0.
```

Status: pass.

### L0-NC2: Does DQ2u-L0 encode pair existence burden anyway?

Observation:

```text
L0 requires, for every fallback state, existence of a witness prime pair path
that remains scan-usable before exhaustion.
```

This is weaker syntactically than universal all-q readiness, but still carries
statewise pair-existence content.

Status: partial/open.

### L0-NC3: Is L0 demonstrably weaker than O4-level burden?

Result:

```text
Not yet proved.
```

Reason:

- We have not shown a strict separation theorem:
  - cases where O4-level burden fails but L0 still holds, or
  - a theorem implying L0 that is strictly weaker than Goldbach-strength form.

Status: open.

### L0-NC4: Hidden bounded-range substitution?

Result:

```text
No in theorem text. Empirical results are used as diagnostics only.
```

Status: pass.

## DQ4-L0 verdict

```text
DQ4(L0) = partial
```

Interpretation:

- L0 improves structural minimality for S3.
- It does not yet discharge non-circular strict-weakness burden.

## What would upgrade DQ4(L0) to pass

Need one of:

1. a strict theorem showing `L0` follows from an assumption weaker than
   Goldbach-level pair existence; or
2. a formal separation argument proving `L0` < O4 burden in strength.
