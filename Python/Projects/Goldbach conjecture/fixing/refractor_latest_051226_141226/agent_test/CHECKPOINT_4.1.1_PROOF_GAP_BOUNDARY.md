# Checkpoint 4.1.1: Proof-Gap Boundary

## Branch identity

```text
4 = universal proof-boundary research direction
1 = first formal revision
1 = primary branch
```

## State of the research

The research now has a precise division:

```text
expression policy
    -> tested preferred transition

dense fallback
    -> tested finite completion

unproved claim
    -> fallback must complete for every even IEN
```

## Included experiments

```text
Experiment 25: control-expression membership
Experiment 26: expression-priority policy
Experiment 27: genuine fallback trigger
Experiment 28: fallback-bound comparison
```

## Verified experimental results

### Expression membership

Through IEN 250000:

```text
10 control-expression members
8 dominant
2 equivalent
0 control-dominant
```

### Expression priority

Expression-priority and expression-only modes completed:

```text
124999 IEN values
0 blocked states
380 fewer actions than control
```

### Genuine fallback

After existing pair, expression, and local repair paths failed:

```text
1641 genuine fallback states
0 blocked states
maximum 474 candidate tests
```

### Fallback bounds

```text
log^2 bound: 41 violations
sqrt bound:  69 violations
half interval: 0 violations
```

No useful small universal bound was recovered.

## Exact proof gap

The following statement remains unproved:

```text
For every even IEN and valid evolved state S,
finite dense advancement produces p and IEN-p in PD.
```

Equivalently:

```text
Fallback(S, IEN) terminates with a prime pair.
```

## What must happen next

### Direction A: Prove fallback

Derive a mathematical theorem establishing:

```text
finite dense advancement
always reaches a prime p
such that IEN-p is prime
```

This is the direct route and is essentially the Goldbach difficulty.

### Direction B: Replace fallback

Find another expression or state transition \(T\) such that:

```text
T(S) produces the next required pair
T(S) preserves valid PD
T(S) always advances
T(S) requires no open-ended search
```

This direction preserves the original expression-driven goal.

## Do not continue with

```text
larger limit-only experiments
new arbitrary partner offsets
more heuristic backfill
```

These can produce data, but they do not address the missing universal claim.

## Frozen data

```text
experiment_results/checkpoint_4.1.1_proof_gap_boundary/
```

Contents include:

```text
4.1.1_control_expression_membership.csv
4.1.1_expression_priority.csv
4.1.1_fallback_triggers.csv
4.1.1_fallback_bounds.csv
4.1.1_summary.txt
```

## Reports

```text
PROOF_GAP_EXECUTIVE_SUMMARY.md
PROOF_GAP_REPORT.md
SUCCESSFUL_MAPPINGS.md
```

## Status

```text
Finite machine: strongly verified
Expression preference: experimentally supported
Local lemmas: preserved
Universal fallback: unproved
Goldbach conjecture: not proved
```

## Resume question

When resuming this checkpoint, choose exactly one of:

```text
Prove or bound fallback.
Replace fallback with a provable expression.
```

Do not resume by merely increasing the IEN limit.
