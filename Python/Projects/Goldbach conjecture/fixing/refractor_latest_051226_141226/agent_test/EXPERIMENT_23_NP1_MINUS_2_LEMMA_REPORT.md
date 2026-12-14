# Experiment 23: `control np1 - 2` Lemma Test

## Question

Experiment 22 identified:

```text
causal prediction = control_state.np1 - 2
```

as an exact condition covering four dominant cases.

Experiment 23 tests every causal `np1 - 2` occurrence through IEN 250000 and
compares each occurrence with a cloned control state.

## Result

```text
Causal np1 - 2 uses:              23
Control-aligned occurrences:       4

Aligned dominant:                  4
Aligned equivalent:                0
Aligned control-dominant:          0
Aligned tradeoffs:                 0
```

Every aligned occurrence was dominant over 100 cloned IEN values.

## Aligned cases

```text
IEN 28:  P = 17, Q = 11, action advantage 1
IEN 56:  P = 37, Q = 19, action advantage 1
IEN 76:  P = 53, Q = 23, action advantage 5
IEN 80:  P = 67, Q = 13, action advantage 5
```

The strict pair condition held:

```text
P survives PD
Q in PD
P + Q = IEN
```

## Non-aligned `np1 - 2`

```text
19 cases
```

All 19 were equivalent rather than dominant.

This means the alignment relation is selective:

```text
np1 - 2 alone: may be equivalent
control np1 - 2 alignment: dominant in every observed occurrence
```

## Why this is progress toward proof

The result has the shape of an implication:

```text
Alignment + valid pair
    =>
locally dominant successor
```

This is much narrower and more testable than:

```text
predictions are useful
```

It could support a formal transition lemma if the conclusion can be derived
from state invariants rather than merely observed.

## What remains unproved

1. Why alignment implies lower future work.
2. Whether the 100-IEN horizon can be extended inductively.
3. Why the aligned condition guarantees no blocked state.
4. How often the condition occurs.
5. Which lemmas cover states where alignment does not occur.

## Recommended next step

Preserve this as Lemma Candidate 01 and do not broaden it.

The next proof attempt should derive its conclusion directly from:

```text
control np1
IEN - (control np1 - 2)
the current PD
the next expression f
```

Then identify whether an analogous alignment exists for:

```text
control np1
control np2
control np2 - 2
```

## Mathematical status

Finite local support:

```text
4 / 4 aligned occurrences dominant
0 control-dominant counterexamples
```

This is a promising lemma candidate, not a proven or complete theorem.

## Raw files

```text
experiment_23_np1_minus_2_lemma.py
test_experiment_23_np1_minus_2_lemma.py
experiment_results/experiment_23/23_np1_minus_2_lemma.csv
experiment_results/experiment_23/23_np1_minus_2_lemma_summary.txt
```
