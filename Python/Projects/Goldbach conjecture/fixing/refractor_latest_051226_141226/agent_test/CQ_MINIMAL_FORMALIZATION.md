# Cq Minimal Formalization

## Purpose

Refine condition `Cq` from `A1_TO_A1B_DERIVATION_DRAFT.md` into the weakest
machine-side form we can state cleanly, then classify strength.

## Context

Open step D3 requires:

```text
By index max(p, q), complement q is admitted or immediately certifiable.
```

where `q = IEN - p`.

## Candidate Cq-0 (too strong / circular)

```text
Whenever q is prime, q is admitted in time.
```

Problem:

- hides exactly the admission-order difficulty;
- risks being equivalent to the target completion claim.

## Candidate Cq-1 (operational monotonic form)

```text
During fallback, for any odd prime q <= current scan frontier,
either:
  (a) q has been admitted to PD, or
  (b) a known-pair/local-repair certification involving q is immediately
      available at that iteration.
```

This is machine-facing and checkable against step semantics.

## Candidate Cq-2 (bounded-lag form)

```text
There exists a fixed lag function L(IEN, state) such that if prime q is in scan
range, then within at most L additional scan steps after q is first reachable,
q becomes admitted or certifiable.
```

This is weaker than instant admission but introduces a new bound object.

## Strength classification (current)

Safest current reading:

```text
Cq-1 is the best minimal formal candidate.
```

But status remains:

```text
Whether Cq-1 is strictly weaker than Goldbach-equivalent completion is open.
```

Reason:

- Cq-1 may still encode exactly the mechanism needed to guarantee universal
  pair completion in every fallback state.

## Immediate theorem impact

Conditional path now:

```text
A1 + Cq-1 => A1b
A1b + O1/O2/O3 => M1
M1 supports O4 under the existing skeleton
```

Unconditional progress remains blocked until one of these is shown:

1. `Cq-1` derivable from existing machine invariants; or
2. `Cq-1` implied by a clearly weaker theorem than full Goldbach.

Computed dependency audit:

```text
CQ1_DEPENDENCY_AUDIT.md
```
