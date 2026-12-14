# Experiment 36: Structural Odd-Lattice Expression

## Purpose

After closing the square-root projection branch, a structural-expression agent
proposed a materially different transition:

```text
delta = abs(IEN - f)
omega = odd_part(IEN)
d = dense frontier
m = peak(PD)

k = ceil(sqrt((delta * omega) / (m + d)))
Q = 2k + 1
P = IEN - Q
```

The formula does not use ±2 around an existing projected landing. It derives an
odd index from the ratio of active-pair tension and odd-part scale to the
state's frontiers.

## Corrected live-state result

The agent's initial reconstruction used a different fallback-state
snapshot and counted 106 hits.

The experiment was corrected to evaluate the formula at the actual live
fallback state of the six-point selector.

Verified result:

```text
Genuine fallback states: 1550
P state-prime:            244
Q in PD:                  668
Exact hits:                94
Coverage:               6.06%
```

## State interpretation

The expression forces:

```text
Q = 2k + 1
```

onto the odd lattice. It then uses:

```text
P = IEN - Q
```

This is structurally different from:

```text
q = dense frontier + sqrt-scale
```

because the projected pair is determined by a ratio of state tensions, then
encoded through an odd-indexed complement.

## Exact successes

Examples:

```text
IEN 16:  P=13, Q=3
IEN 40:  P=37, Q=3
IEN 64:  P=61, Q=3
IEN 86:  P=79, Q=7
```

The `q` values in PD were generally in prime residue classes:

```text
339 mod 6 = 1
320 mod 6 = 5
9 mod 6 = 3
```

## Hard counterexamples

The three proposed hard small cases were reproduced:

```text
IEN 148: P=143=11*13, Q=5
IEN 292: P=277 prime, Q=15 not in PD
IEN 322: P=301, Q=21; both fail
```

These distinguish:

```text
P-side primality failure
Q-side compatibility failure
joint failure
```

## What is new

The formula derives one state lattice index:

```text
k = ceil(sqrt((delta * odd_part) / (peak + dense)))
```

Then uses:

```text
Q = odd lattice value
P = complement
```

This is not:

- a ±2 repair;
- a local q±2 shell;
- a residue filter;
- a prime-gap heuristic;
- an exhaustive scan.

It is a genuinely new state expression.

## What failed

```text
1456 / 1550 states did not produce an exact pair
```

The formula:

- often chooses a valid `P` or valid `Q`;
- rarely chooses both simultaneously;
- does not eliminate the need for fallback.

## Why this does not approach a proof

The formula gives an invariant-preserving proposal:

```text
if P is state-prime
and Q is in PD
then pair is valid
```

But it does not explain:

```text
why P is state-prime
why Q is in PD
why at least one will hold
```

for all states.

It has the same logical issue as previous projection blocks, in a new
mathematical form.

## Correct classification

Preserve as:

```text
structural odd-lattice candidate block
```

Do not classify as:

```text
fallback replacement
proof-producing expression
```

## Recommended decision

Stop adding transformations to this formula unless a new theorem explains one
side of the implication.

The meaningful next branch would need to derive:

```text
Q is necessarily certified
or
P is necessarily prime
```

from the ratio expression.

## Mathematical status

Experiment 36 establishes a reproducible new expression:

```text
94 exact hits
244 P-side successes
668 Q-side compatibility hits
```

It does not establish universal availability and therefore does not close the
proof gap.

## Raw files

```text
experiment_36_structural_odd_lattice.py
test_experiment_36_structural_odd_lattice.py
experiment_results/experiment_36/36_structural_odd_lattice.csv
experiment_results/experiment_36/36_structural_odd_lattice_summary.txt
```
