# Proof-Gap Executive Summary

## Current model

```text
expression output
    -> known pair
        -> local repair
            -> dense fallback
```

## Main result

The model completed every tested even number through 1,000,000.

The original expression is a useful preferred transition:

- 126 expression actions through 250000;
- 380 actions saved;
- 198 fewer retained PD values;
- strict prediction cases were locally dominant or equivalent.

## Main gap

When expression, known-pair, and repair paths fail, the machine scans forward
for missing primes until a pair appears.

In 250000 testing:

```text
1641 genuine fallback states
maximum 474 candidate steps
no observed block
```

No useful small bound was found:

```text
log^2 bound failed
sqrt bound failed
```

## Meaning

The expression can organize and improve state transitions, but the current
finite success ultimately depends on:

```text
Goldbach being true within the search interval
```

The code verifies this behavior computationally; it does not prove why it must
always happen.

## Required proof component

```text
For every valid state and even IEN,
dense fallback terminates with a prime pair.
```

Until that is proved, the work is:

```text
a strong finite state-machine verification
with several local lemmas
```

not a proof of Goldbach's conjecture.

## Proof viability decision (recommended)

Run a strict go/no-go check now:

1. keep one universal fallback theorem target;
2. classify each required lemma as internal vs external-theorem dependent;
3. if the key lemma is still Goldbach-equivalent, stop heuristic expansion.

Current decision:

```text
NO-GO for more heuristic experiments
GO for theorem-first formal work or computational-result packaging
```

Obligation snapshot:

```text
O1 state-validity invariant: internal
O2 historical-completion invariant: internal
O3 local-transition safety: internal
O4 universal fallback completion: external-theorem dependent
```

Therefore:

```text
Proof track continues only via O4 theorem work.
Otherwise switch to computational-result packaging.
```

## Best next work

Either:

1. derive a mathematical fallback bound or completeness theorem; or
2. invent a replacement expression that eliminates fallback and is itself
   provable.
