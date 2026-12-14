# Theorem Track O4: Universal Fallback Completion

## Scope

This file is the theorem-first track only. It does not propose new heuristic
selectors.

## Universal target theorem

```text
For every even IEN >= 4, the state-machine process terminates at IEN
with a valid prime pair (p, IEN-p).
```

Equivalent machine form:

```text
For every valid evolved state S at current IEN,
if expression, known-pair, and local-repair paths fail,
dense fallback terminates with a prime pair.
```

## State and invariants

Let:

```text
S = (IEN, PD, active_pair, dense_frontier, completed_pairs)
```

Internal invariants:

1. PD-membership validity for accepted values.
2. Historical completion for prior even IEN values.
3. Transition safety for expression/known-pair/local-repair when accepted.

These are machine obligations O1-O3 and are treated as internal.

## Blocking obligation O4

```text
O4: Universal fallback completion
For every valid S and even IEN, fallback reaches a prime pair in finite steps.
```

Dependency classification:

```text
external-theorem dependent (Goldbach-substantive)
```

## Finite evidence boundary

Evidence through IEN 250000:

```text
fallback states checked: 1641
counterexamples: 0
maximum scan actions: 474
```

This evidence is finite-range verification, not a universal theorem.

Detailed computed quantities are in:

```text
THEOREM_NUMERICAL_APPENDIX.md
```

## Allowed next steps on theorem track

Only steps that directly attack O4:

1. Formal reduction proving O4 from an explicit external theorem assumption.
2. Formal reduction proving why such an assumption is strictly necessary.
3. Proof attempt under a named theorem hypothesis (clearly labeled conditional).

Use the assumption ladder in `ASSUMPTION_A_OPTIONS_O4.md` (A1 -> A2 -> A3).
Start with `A1_PROOF_SKELETON_O4.md`.

## Disallowed next steps on theorem track

1. New selector heuristics.
2. Wider projection shells.
3. Scale-only runs without new theorem content.

## Go / No-Go rule

Continue proof track only if a concrete theorem-level move is made on O4.

If O4 remains external with no new reduction progress, switch to
computational-result packaging as the primary output.
