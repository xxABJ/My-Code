# DQ4 Non-Circular Dependency Audit

## Purpose

Check whether the current O4 path avoids circularly assuming the same
pair-existence burden it tries to prove.

## Propositions

`O4`:

```text
For every valid fallback state at even IEN, fallback terminates with a prime
pair.
```

`A1`:

```text
For every fallback state, there exists a prime p in scan interval with
prime complement IEN-p.
```

`Cq-1`:

```text
If an odd prime q is within current scan frontier, machine state provides
admitted-or-immediately-certifiable readiness for q.
```

`T` (transition semantics):

```text
DQ1 scan order + DQ2 trigger correctness once certifiable state exists.
```

## Current implication chain

```text
A1 + Cq-1 + T => A1b => M1 => O4
```

This chain is structurally valid as a conditional theorem scaffold.

## Non-circular checks

### NC1: Does `Cq-1` directly assume pair existence?

Result:

```text
No (it is a readiness condition, not an existence condition).
```

Status: pass.

### NC2: Does `A1` carry substantive pair existence burden?

Result:

```text
Yes. A1 is a universal fallback-state existence assumption.
```

Status: external-strength dependency remains.

### NC3: Is external burden strictly weaker than O4 already proved?

Result:

```text
Not yet. We have not proved A1 is strictly weaker than O4/Goldbach-strength
requirements in this machine setting.
```

Status: open.

### NC4: Hidden bounded-range substitution?

Result:

```text
No in theorem statements. Finite experiments are cited as diagnostics only.
```

Status: pass.

## DQ4 verdict

```text
DQ4 = partial (not discharged)
```

Reason:

- chain is explicit and non-hidden,
- but strict-weakness of A1 external burden is still unproved.

## What would discharge DQ4

Need one of:

1. proof that `A1` is implied by a theorem strictly weaker than Goldbach; or
2. replacement of `A1` by a weaker assumption `Aw` with proof:
   - `Aw + T => O4`,
   - `Aw` demonstrably weaker than O4 burden.

Current Aw candidate and viability gate:

```text
AW_MINIMAL_VIABILITY_CHECK.md
```
