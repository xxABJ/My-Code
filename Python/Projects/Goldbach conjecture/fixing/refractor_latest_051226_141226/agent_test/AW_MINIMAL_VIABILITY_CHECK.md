# Aw Minimal Viability Check

## Purpose

Define a smart candidate `Aw` and test whether it is genuinely weaker than O4
or just a disguised restatement.

## Candidate Aw

```text
Aw:
For every fallback state at even IEN, there exists at least one odd prime
p in the scan interval such that:
  1) q = IEN-p is prime, and
  2) q is not above the maximal scan frontier reached before exhaustion.
```

This removes immediate certification timing from the assumption and leaves
timing to transition semantics (`T` + Cq-side lemmas).

## Why this candidate is "smart"

1. It is the smallest existence-style assumption that still feeds witness-based
   fallback completion.
2. It avoids embedding per-iteration machine mechanics directly in the
   assumption text.
3. It cleanly separates:
   - arithmetic burden (Aw),
   - machine trigger burden (DQ1/DQ2 path).

## Viability tests (strict)

### V1: Sufficiency test

Need to show:

```text
Aw + T + (discharged DQ2 universal part) => O4
```

If this fails, Aw is unusable.

Current derivation draft:

```text
V1_SUFFICIENCY_DERIVATION_DRAFT.md
```

### V2: Strict-weakness test

Need to show:

```text
Aw does not already imply full Goldbach-strength pair-existence burden
for all even IEN in equivalent form.
```

If this fails, Aw is not progress.

Current strict-weakness attempt:

```text
V2_STRICT_WEAKNESS_ATTEMPT.md
```

### V3: Non-circularity test

Need to show:

```text
No theorem step uses O4 (or equivalent pair-existence) to prove Aw.
```

If this fails, Aw is circular.

## Current status

```text
V1: partial
V2: open
V3: partial
```

So Aw is currently a candidate, not an accepted weakening.

Current L0-specific non-circular audit:

```text
DQ4_L0_NON_CIRCULAR_AUDIT.md
```

## Decision rule

Only continue proof expansion with Aw if:

```text
V1 = pass
V2 = pass
V3 = pass
```

Else return to DQ4 verdict: external burden unresolved.
