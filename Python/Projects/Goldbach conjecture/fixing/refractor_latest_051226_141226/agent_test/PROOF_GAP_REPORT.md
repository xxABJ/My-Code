# Proof-Gap Report

## Purpose

This report states what has been established, what has only been tested, and
what remains unproved after Experiments 1–37.

It is deliberately stricter than a success report.

## The machine as currently modeled

At each even IEN, the selector follows:

```text
1. Use an expression output that completes a valid pair, if available.
2. Use a known Goldbach pair from PD.
3. Use a local repair.
4. Advance the dense odd-candidate front until a pair is found.
```

The first three paths use the original evolutionary expression and its
historical corrections. The fourth path is fallback synchronization.

## What was established experimentally

### Finite completion

The selector completed:

```text
every tested even IEN through 1,000,000
```

with no blocked state in the final scale run.

This is a finite computational result.

### Expression as preferred transition

Through IEN 250000, explicit expression output:

```text
np1
np1 ± 2
np2
np2 ± 2
```

was used to complete pairs and reduced:

```text
actions
retained PD state
```

Expression-priority and expression-only paths produced the same tested result.

### Local lemmas

The strongest preserved local alignment was:

```text
prediction = control np1 - 2
```

with four occurrences:

```text
4 dominant
0 equivalent
0 control-dominant
```

Additional exact alignments with:

```text
control np1
control np2 - 2
```

were locally dominant or equivalent.

These are candidate lemmas, not universal theorems.

### Strict-pair prediction

The condition:

```text
prediction survives PD
and
IEN - prediction is in PD
```

produced no locally regressive cloned transition in the observed causal event
set.

This is evidence for a safe local transition rule.

## What fallback actually is

Genuine fallback does not mean the largest prime prediction advances.

It means:

```text
the dense odd-candidate frontier fills missing smaller primes
until PD contains a pair for IEN
```

The state can have:

```text
peak(PD) far ahead
but holes below peak(PD)
```

The fallback fills those holes.

## Fallback evidence

Through IEN 250000:

```text
1641 genuine fallback states
0 blocks
maximum 474 candidate tests
maximum dense advance 948
```

Only one fallback later became expressible through an expression output; that
case was IEN 6.

Experiment 37 formalized this as a machine-checkable claim audit:

```text
1641 genuine fallback states checked
0 finite-range counterexamples through IEN 250000
```

This strengthens finite evidence only. It is not a universal proof.

## Bounds that failed

The measured dense advance was not bounded in every tested state by:

```text
log(IEN)^2
sqrt(IEN)
```

Violations:

```text
41 log-squared violations
69 square-root violations
```

Only the trivial exhaustive half-interval bound held.

This means the experiments did not discover a simple termination bound.

## The exact unproved claim

The universal claim still required is:

```text
For every even IEN ≥ 4 and every valid evolved state S:

if no expression output, known pair, or local repair completes IEN,
then finitely many dense-advancement steps produce p and IEN-p in PD.
```

Equivalently:

```text
Fallback(S, IEN) terminates
```

and a more complete version:

```text
Fallback(S, IEN) produces a prime pair for IEN.
```

## Why this is difficult

This fallback claim is close to the substantive Goldbach question.

The machine advances through candidate primes and asks whether:

```text
IEN - p
```

is also prime.

Finite execution demonstrates that this happens in the tested range. A proof
must show it for every even IEN, not merely continue the search for larger
examples.

## What the expression contributes

The expression provides:

- preferred pair construction;
- state-dependent repair;
- occasional future values;
- a few provably useful transition alignments;
- reduced work and smaller retained state in the tested range.

It does not currently provide a universal proof that fallback will terminate.

## What the work has accomplished

The research reduced a large heuristic script to:

```text
one state model
several explicit Lego blocks
one expression-priority rule
one fallback condition
several tested local lemmas
one exact proof obstruction
```

That is substantial progress in clarity and experimental mathematics.

It has not yet changed the universal mathematical status of Goldbach's
conjecture.

## Candidate formalization

Let:

```text
S_n = (IEN_n, PD_n, active_pair_n, dense_frontier_n)
```

The desired theorem would contain:

```text
Invariant I(S_n):
    all accepted PD values are valid
    all earlier IEN values have pairs

Transition:
    S_{n+1} = T(S_n)
```

Then prove:

```text
I(S_n) -> I(S_{n+1})
```

and:

```text
T advances IEN or the dense frontier
```

The missing proof component is:

```text
∀n, after finitely many dense-frontier advances,
a pair for IEN_n enters PD.
```

## Bottom line

We have:

```text
a deterministic finite selector
reproducible experiments
candidate local transition lemmas
a complete action trace for tested ranges
```

We do not yet have:

```text
a universal termination argument
an all-state progress theorem
a proof of Goldbach's conjecture
```

## Responsible next direction

Stop adding scale runs or speculative corrections.

Future work should have one of two goals:

1. **Prove the fallback claim** from a mathematically established property.
2. **Replace fallback** with another expression whose termination and pair
   availability can be proved.

Any future code should explicitly identify which of those two goals it serves.

## Proof viability gate (single-pass decision)

Use this gate before any new heuristic experiment:

1. **Formal target fixed:** exact universal statement is unchanged.
2. **Lemma decomposition fixed:** each lemma is tagged as:
   - internal to the state machine, or
   - dependent on an external number-theory theorem.
3. **Failure criterion fixed:** if the universal fallback lemma still depends on
   an unproved Goldbach-equivalent property, stop heuristic expansion.

Current gate outcome:

```text
Internal finite evidence: strong
Standalone universal lemma from current mechanism: absent
Recommendation: no further heuristic-variation runs
```

Proceed only with:

- theorem-first work on the universal fallback claim; or
- packaging this as a computational verification/result, not a proof.

## Minimal lemma-obligation matrix

Universal target theorem:

```text
For every even IEN ≥ 4, the state-machine process terminates at IEN
with a valid prime pair (p, IEN-p).
```

Required obligations:

### O1. State validity invariant

Claim:

```text
Every PD insertion is prime-valid under the machine's primality rule.
```

Type:

```text
Internal (machine-level)
```

Status:

```text
Operationally established by construction and finite tests.
```

### O2. Historical completion invariant

Claim:

```text
If all earlier even values are completed, transition rules preserve
completion records for later steps.
```

Type:

```text
Internal (machine-level)
```

Status:

```text
Operationally established by deterministic transition structure.
```

### O3. Local transition safety

Claim:

```text
Expression/known-pair/local-repair transitions are non-regressive when
their acceptance conditions hold.
```

Type:

```text
Internal (machine-level)
```

Status:

```text
Supported by cloned/causal experiments; not the blocking step.
```

### O4. Universal fallback completion

Claim:

```text
For every valid state where O1-O3 do not complete current IEN,
finite dense fallback necessarily reaches a prime pair.
```

Type:

```text
External-theorem dependent (Goldbach-substantive)
```

Status:

```text
Finite evidence strong (through tested range), universal proof absent.
```

Decision rule:

```text
If O4 remains external-theorem dependent, stop heuristic expansion and
either:
1) do theorem-first mathematics for O4, or
2) publish as computational verification, not proof.
```
