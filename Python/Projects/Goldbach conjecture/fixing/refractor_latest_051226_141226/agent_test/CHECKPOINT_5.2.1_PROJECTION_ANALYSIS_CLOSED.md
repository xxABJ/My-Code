# Checkpoint 5.2.1: Projection Analysis Closed

## Branch identity

```text
5 = frontier-projection research direction
2 = second formal revision
1 = primary branch
```

This checkpoint extends Checkpoint 5.1.1. It does not replace it.

## Experiments added

```text
32: direct vs indirect projection attribution
33: direct state relations
34: small-prime residue admissibility
35: neighboring prime-gap geometry
```

## Main transition block

```text
q1 = dense_frontier + 2 * ceil(sqrt(abs(IEN - 2 * active_pair)))
q2 = dense_frontier + 2 * ceil(sqrt(odd_part(IEN)))

six candidates:
q1 - 2, q1, q1 + 2
q2 - 2, q2, q2 + 2
```

## Selector result retained from 5.1.1

```text
373 projection actions
425 actions saved
43 fewer PD values
87 fewer fallback entries
1680 fallback occurrences remaining
```

## Experiment 32 conclusion

```text
Projection events:              373
Direct fallback removals:        30
Positive indirect windows:      145
```

The block is primarily trajectory-shaping and secondarily a direct fallback
solver.

## Experiment 33 conclusion

The 30 direct removals used every projection branch:

```text
q1-2: 6
q1:   6
q1+2: 9
q2-2: 2
q2:   3
q2+2: 4
```

The direct states did not reduce to one scalar relation:

```text
8 candidates above peak(PD)
22 below peak(PD)
density gaps from 0 to 72734
```

## Experiment 34 conclusion

Small-prime residue filtering is necessary but not sufficient:

```text
391 projected rows avoided primes 3 through 31
and still failed exact state primality
```

No residue-only proof or selector follows.

## Experiment 35 conclusion

Neighboring-prime gap geometry did not distinguish exact success:

```text
successful and failed projections shared common gap patterns
symmetry was much more common among failures
```

The branch is closed as a classification route.

## Preserve as

```text
Six-point projection block
```

Do not continue with:

```text
more ±2 expansion
more modular filters
more prime-gap heuristics
larger limit-only runs
```

## Frozen data

```text
experiment_results/checkpoint_5.2.1_projection_analysis_closed/
```

Contents:

```text
5.2.1_projection_attribution.csv
5.2.1_direct_projection_relations.csv
5.2.1_projection_residues.csv
5.2.1_projection_prime_gaps.csv
5.2.1_summary.txt
```

## Next branch requirement

Any future expression must provide a structural explanation for:

```text
why the first landing value is prime
why IEN - landing is prime
why the condition occurs when needed
```

Performance or larger-range success is not enough.

## Status

```text
Projection branch: useful and preserved
Projection selector: demonstrated
Projection universal availability: unproved
Residue explanation: rejected as sufficient
Prime-gap explanation: rejected
Goldbach proof: not established
```
