# Publishable Executive Summary (One Page)

## What was done

We developed and evaluated a deterministic state-machine workflow that attempts
to complete a prime pair for each even target (`IEN`) using a fixed transition
order:

```text
expression output -> known pair -> local repair -> fallback scan
```

We also tracked formal proof obligations (DQ1–DQ4) to separate computational
success from theorem-level claims.

## Main computational outcomes

1. **Million-scale completion**:
   - both causal and control modes completed every tested even `IEN` through
     1,000,000;
   - no blocked state in the final million-scale run.

2. **Efficiency gains**:
   - expression-first policy reduced actions versus control through 250,000;
   - six-point projection selector added further action and state reductions.

3. **Fallback audit**:
   - 1,641 genuine fallback states audited through 250,000;
   - zero finite-range counterexamples observed.

4. **Fallback stress diagnostics**:
   - certification latency max = 0 in audited fallback states;
   - structural-class stress (21 classes) showed zero positive-latency classes.

## Proof boundary (what is still open)

The universal theorem required for an unconditional proof remains open:

```text
For every valid fallback state, fallback must terminate with a prime pair.
```

Current theorem gate status:

```text
V1: partial
V2: open
V3: partial
```

Therefore:

```text
NO-GO for unconditional proof claim at this stage.
```

## What this package contributes

1. A reproducible finite computational verification result with explicit limits.
2. A transparent theorem-gap map with explicit conditional dependencies.
3. A clean separation between empirical evidence and proof claims.

## What this package does not claim

1. no proof of Goldbach's conjecture;
2. no universal fallback-completion theorem;
3. no unconditional discharge of O4.

## Reproducibility

Core commands are listed in:

```text
COMPUTATIONAL_RESULT_PACKAGE.md
```

Machine-readable claims are provided in:

```text
computational_claims.json
```
