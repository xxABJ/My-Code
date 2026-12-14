# Experiment 24: Four Alignment Lemmas

## Purpose

After Lemma 01 for control `np1 - 2`, Experiment 24 tests the other exact
control-state alignments:

```text
np1
np1 - 2
np2
np2 - 2
```

All occurrences must already satisfy the strict valid-pair condition.

## Results

| Family | Occurrences | Dominant | Equivalent | Control-dominant | Advantage |
|---|---:|---:|---:|---:|---:|
| `np1` | 3 | 2 | 1 | 0 | 11 |
| `np1 - 2` | 4 | 4 | 0 | 0 | 12 |
| `np2` | 0 | 0 | 0 | 0 | 0 |
| `np2 - 2` | 3 | 2 | 1 | 0 | 16 |

```text
Aligned causal uses:   10
Unaligned causal uses: 92
```

## Exact aligned cases

```text
np1:
    IEN 12   -> 7
    IEN 224  -> 211
    IEN 1016 -> 787

np1 - 2:
    IEN 28 -> 17
    IEN 56 -> 37
    IEN 76 -> 53
    IEN 80 -> 67

np2 - 2:
    IEN 88  -> 59
    IEN 260 -> 229
    IEN 334 -> 293
```

## No `np2` occurrence

The exact causal alignment:

```text
P = control np2
```

did not occur in the 102 causal-use event set.

Therefore no lemma candidate is created for `np2` yet.

## Local non-regression

All 10 aligned occurrences were:

```text
dominant or equivalent
```

No aligned transition was:

```text
control-dominant
or a tradeoff
```

## Relative strength

### Strongest

```text
control np1 - 2
```

Reason:

```text
4/4 dominant
```

### Supported non-regressive

```text
control np1
control np2 - 2
```

Reason:

```text
2/3 dominant
1/3 equivalent
```

### Not observed

```text
control np2
```

## Proof-oriented interpretation

The three observed families support a narrow conditional transition set:

```text
If strict causal prediction aligns with:
    control np1
    control np1 - 2
    control np2 - 2
and it completes the pair,
then local non-regression was observed.
```

The set is still incomplete:

```text
10 aligned / 102 causal uses
```

Five unaligned uses were dominant, so the alignment set explains only part of
the productive behavior.

## Correct next target

Before adding more families, derive why these alignments are safe from the
transition equations.

The key relation is:

```text
prediction is an exact expression value of the control state
```

That avoids introducing a trajectory-foreign value.

Experiment 25 should test a broader principle:

```text
any causal prediction equal to a control-state expression output
```

where the known outputs are:

```text
np1
np1 ± 2
np2
np2 ± 2
f - odd_part
```

and compare it with causal predictions that are not control-state outputs.

## Mathematical status

This experiment supports three local lemma candidates, none of which is yet a
proof:

- Lemma 01: control `np1 - 2`
- Lemma 02: control `np1`
- Lemma 03: control `np2 - 2`

All 10 aligned observations were locally non-regressive.

## Raw files

```text
experiment_24_alignment_lemmas.py
test_experiment_24_alignment_lemmas.py
experiment_results/experiment_24/24_alignment_lemmas.csv
experiment_results/experiment_24/24_alignment_lemmas_summary.txt
```
