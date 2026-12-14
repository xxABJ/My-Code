# Assumption A Options for O4

## Goal

Choose the weakest explicit assumption `A` such that:

```text
A + machine invariants (O1-O3) => O4 (universal fallback completion)
```

where O4 is:

```text
For every valid state and even IEN, fallback reaches a prime pair in finite steps.
```

## Option A1 (weakest, preferred first)

Assume only a state-local pair-existence property on the fallback scan interval:

```text
For every fallback state at even IEN, there exists an odd prime p in the
machine's fallback scan range such that IEN-p is prime.
```

Why this is best first:

- minimal assumption footprint;
- directly matches machine behavior;
- gives the cleanest reduction to O4.

Risk:

- may still be equivalent in substance to a Goldbach-type claim.

## Option A2 (medium strength)

Assume a symmetric-center interval existence property:

```text
For every even IEN, at least one Goldbach pair has left prime within a fixed
state-reachable interval around IEN/2.
```

Why use it:

- easier to reason with interval bounds and fallback ordering.

Risk:

- stronger than needed;
- may hide the true difficulty inside interval-existence.

## Option A3 (strongest)

Assume full Goldbach pair existence:

```text
Every even IEN >= 4 has a prime pair decomposition.
```

Why use it:

- immediate conditional completion proof path.

Risk:

- least informative mathematically for your machine;
- mostly shows your algorithm is consistent with the conjecture, not closer to
  an independent proof.

## Recommended order

```text
Attempt A1 first
if blocked -> attempt A2
if still blocked -> use A3 only for a clearly labeled conditional theorem
```

## What “progress” means

A step counts as proof progress only if it produces one of:

1. A formal implication chain `A_i => O4`.
2. A strict separation result (for example: A1 is insufficient, needs A2).
3. A conditional theorem statement with exact assumptions and no heuristic gap.

Anything else is engineering evidence, not proof progress.
