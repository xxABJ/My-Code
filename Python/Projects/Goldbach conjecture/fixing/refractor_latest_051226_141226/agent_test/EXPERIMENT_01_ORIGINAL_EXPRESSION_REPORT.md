# Experiment 01: Original Expression with Isolated Repairs

## Question

The experiment asks whether the historical correction branches improve the
original `_en -> f -> np1/np2` transition when the core expression is left
unchanged.

Two controlled arms were run:

1. `baseline`: use the primary BIGGER/SMALLER expression without correction.
2. `repairs_enabled`: apply the historical 7, divisor, mirror, and limited ±2
   ideas after the primary expression.

Both arms processed every even number from 4 through 1000.

## Preserved original expression

```text
f = pair * 2                  when a pair state is active
f = largest(PD) * 2          otherwise

BIGGER:
    np1 = ien - largest(PD)
    np2 = ien - np1

SMALLER OR EQUAL:
    np1 = f - _en
    np2 = ien - np1
```

`en` was implemented as exact integer division by 2 so floating-point string
formatting could not introduce an unrelated difference.

## Results

| Metric | Baseline | Repairs enabled |
|---|---:|---:|
| Transitions | 499 | 499 |
| Even numbers with a pair found in current `PD` | 95 | 95 |
| Sum failures (`np1 + np2 != ien`) | 0 | 0 |
| `np1` not in `PD` | 426 | 113 |
| `np2` not in `PD` | 357 | 445 |
| Divisor repairs | 0 | 341 |
| Mirror repairs | 0 | 86 |
| Limited ±2 repairs | 0 | 286 |
| 7-based repairs | 0 | 0 |

The first divergence occurs at IEN 8:

```text
Baseline:
    np1 = 4
    np2 = 4

Repairs enabled:
    divide np1 by 2
    np1 = 2
    np2 = 6
```

Neither candidate pair is present as two accepted primes in `PD`, so this
repair changes the arithmetic path but does not solve the IEN 8 state.

At this point, `PD` is `[2, 3]`, while IEN 8 requires the pair:

```text
3 + 5 = 8
```

The machine has not yet evolved `5` into the active state.

## Main observation

The original expression preserved the sum identity in every transition:

```text
np1 + np2 = ien
```

This was true for all 499 IEN values in both arms.

However, preserving the sum is not enough. The important missing invariant is:

```text
np1 in PD
np2 in PD
```

The enabled repairs made `np1` resemble a known PD member more often, but did
not improve `np2` or the total number of accepted pairs. The repairs therefore
changed the expression's trajectory without producing a better pair state in
this isolated experiment.

## What this says about the original method

1. The `_en -> f -> np1/np2` expression is real and deterministic once the
   arithmetic is made exact.
2. Its first problem is not losing the sum. The pair always sums to the current
   IEN.
3. Its problem is synchronization between the generated pair and the evolved
   `PD` state.
4. Divisor and ±2 repairs change candidate values, but in this isolated run they
   did not bring the pair and `PD` into a better common state.
5. The first important failure is early: IEN 8 lacks `5` in `PD`.

## Limitations

This is a controlled transition experiment, not a full recreation of the
1,248-line original.

The experiment deliberately:

- removed interactive `input()` pauses;
- made `en` exact;
- separated pair search from insertion;
- did not permit arbitrary repaired values to contaminate `PD`;
- did not reproduce every recursive `F_F_fix` and `MC` fallback.

Consequently, the result does **not** say that the repairs are useless in the
full historical script. It says that these repairs did not improve the
isolated expression over the tested 4–1000 range.

## Files

- `experiment_01_original_expression.py`
- `test_experiment_01_original_expression.py`
- `experiment_results/experiment_01/01_baseline_transitions.csv`
- `experiment_results/experiment_01/01_repairs_enabled_transitions.csv`
- `experiment_results/baseline_summary.txt`
- `experiment_results/repairs_enabled_summary.txt`

## Recommended next experiment

Keep the same expression but change how one newly generated `5` can enter the
state.

The next comparison should answer:

> At IEN 8, should `5` be derived from `PD`, generated from the complement
> operation, or supplied by advancing the odd-candidate front independently?

That distinction is important. It changes whether the machine is:

1. a formula-only system;
2. a complement-pair system; or
3. an expression plus evolving candidate-front system.
