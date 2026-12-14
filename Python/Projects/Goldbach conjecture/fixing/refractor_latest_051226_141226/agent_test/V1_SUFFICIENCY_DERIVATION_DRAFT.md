# V1 Sufficiency Derivation Draft

## Goal

Attempt:

```text
Aw + T + DQ2u => O4
```

where:

- `Aw` = witness-pair existence candidate from `AW_MINIMAL_VIABILITY_CHECK.md`;
- `T` = transition semantics (scan order + trigger logic);
- `DQ2u` = universal form of DQ2 admission/certification guarantee.

## Formal chain

### S1. Witness existence from Aw

For any fallback state at even `IEN`, Aw gives at least one witness pair
`(p, q)` with:

```text
p odd prime in scan interval
q = IEN - p prime
q not above maximal pre-exhaust frontier
```

Status: assumed (Aw).

### S2. Reachability from T (DQ1 part)

From scan monotonicity and no-skips:

```text
scan reaches p and all odd candidates up to frontier in finite steps
unless completion occurs earlier.
```

Status: proved from transition semantics.

### S3. Certifiable-state emergence from DQ2u

Using universal DQ2 form:

```text
when needed prime components become scan-reachable, state guarantees
admitted-or-immediately-certifiable readiness.
```

Status: conditional on DQ2u (not yet discharged).

### S4. Immediate completion trigger from T

From trigger logic:

```text
once certifiable state holds, known_pair/local_repair completes in the same
iteration.
```

Status: proved from transition semantics.

### S5. Conclude O4

From S1+S2+S3+S4:

```text
fallback cannot exhaust without pair completion for any valid fallback state.
Therefore O4 holds.
```

Status: conditional on Aw and discharged DQ2u.

## First exact failure point

The first unclosed step is:

```text
S3 (DQ2u universal form not yet proved).
```

Current universal-lemma candidate for S3:

```text
DQ2U_UNIVERSAL_LEMMA_CANDIDATE.md
```

Weaker S3 candidate under evaluation:

```text
DQ2U_L0_WEAKER_VARIANT.md
```

So V1 is not fully passed yet.

## V1 status

```text
V1 = partial
```

Conditional theorem obtained:

```text
If DQ2u is discharged, then Aw + T implies O4.
```
