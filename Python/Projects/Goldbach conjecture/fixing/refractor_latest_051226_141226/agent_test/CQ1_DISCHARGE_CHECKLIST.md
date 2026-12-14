# Cq-1 Discharge Checklist

## Purpose

Define objective pass/fail criteria for declaring Cq-1 discharged.

## Cq-1 target (reference)

```text
During fallback, for any odd prime q <= current scan frontier,
either:
  (a) q has been admitted to PD, or
  (b) known-pair/local-repair certification involving q is immediately
      available at that iteration.
```

## Required proof items

### Item DQ1: Scan-order lemma

Must prove:

```text
Fallback visits odd candidates in nondecreasing order with no skipped odd in
the active scan interval.
```

Pass condition:

```text
Formal argument tied to transition update rules (not experiment-only evidence).
```

### Item DQ2: Admission/certification trigger lemma

Must prove:

```text
Whenever a needed prime q becomes scan-reachable, machine rules guarantee
either PD admission or immediate certifiable pair state.
```

Pass condition:

```text
Derivation from known_pair/local_repair checks and PD update semantics.
```

### Item DQ3: Universal quantifier closure

Must prove:

```text
DQ1 and DQ2 hold for all valid fallback states, not only observed traces.
```

Pass condition:

```text
No finite-range restriction remains in the statement.
```

### Item DQ4: Non-circular dependency check

Must prove:

```text
The argument does not assume the full pair-existence claim it is trying to
derive.
```

Pass condition:

```text
Dependencies are explicitly listed and are strictly weaker than O4.
```

## Failure triggers

Any one of the following is a fail:

1. A step relies only on empirical range evidence.
2. A step introduces hidden Goldbach-equivalent assumptions.
3. Universal quantifier is replaced by bounded-N language.
4. Certification timing is asserted without transition-rule derivation.

## Acceptance decision rule

Declare Cq-1 discharged only if:

```text
DQ1 = pass
DQ2 = pass
DQ3 = pass
DQ4 = pass
```

Else:

```text
Cq-1 remains conditional, and O4 remains open.
```

Current transition-proof draft:

```text
DQ1_DQ2_TRANSITION_PROOF_DRAFT.md
```

Current non-circular dependency audit:

```text
DQ4_NON_CIRCULAR_AUDIT.md
```

Current universal DQ2 candidate:

```text
DQ2U_UNIVERSAL_LEMMA_CANDIDATE.md
```
