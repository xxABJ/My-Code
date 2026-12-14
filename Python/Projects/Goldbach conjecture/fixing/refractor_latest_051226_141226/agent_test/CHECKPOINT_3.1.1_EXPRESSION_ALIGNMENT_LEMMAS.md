# Checkpoint 3.1.1: Expression-Alignment Lemma Path

## Branch identity

```text
3 = expression-alignment / local-lemma research direction
1 = first formal revision
1 = primary branch
```

## Core question

Does selecting a causal prediction that exactly matches an expression output of
the control state create a safe or improved transition?

## Preserved state

```text
Experiments 22-24
250000 future experiment limit
102 causal-use event set
Exact cloned-state comparison
```

## Findings

### Relational search

The strongest simple sufficient relation was:

```text
causal prediction = control np1 - 2
```

```text
4 true positives
0 false positives
30.8% recall
```

### Four-family validation

Exact control-state alignments through IEN 250000:

```text
np1:
    3 occurrences
    2 dominant
    1 equivalent

np1 - 2:
    4 occurrences
    4 dominant
    0 equivalent

np2:
    0 occurrences

np2 - 2:
    3 occurrences
    2 dominant
    1 equivalent
```

Combined:

```text
10 aligned uses
8 dominant
2 equivalent
0 control-dominant
0 tradeoff
```

### Meaning

The strict aligned prediction is not an arbitrary future value. It is an exact
expression output of the same control state:

```text
control np1
control np1 - 2
control np2 - 2
```

That gives this branch its conditional proof-oriented form:

```text
expression alignment
and valid pair
=> locally non-regressive transition
```

## Lemma candidates

```text
LEMMA_01_CONTROL_NP1_MINUS_2.md
LEMMA_02_CONTROL_NP1.md
LEMMA_03_CONTROL_NP2_MINUS_2.md
```

## Limits

```text
Only 10 of 102 causal uses align.
Five unaligned uses were also dominant.
The np2 family had no occurrence.
Cloned proof horizon was 100 IEN values.
```

Therefore the checkpoint preserves useful local lemmas, not a complete
transition system.

## Frozen data

```text
experiment_results/checkpoint_3.1.1_expression_alignment_lemmas/
```

Contents:

```text
3.1.1_relational_rules.csv
3.1.1_np1_minus_2_lemma.csv
3.1.1_alignment_lemmas.csv
3.1.1_summary.txt
```

## Reproduce

From `agent_test`:

```powershell
python .\experiment_22_relational_selector.py
python .\experiment_23_np1_minus_2_lemma.py
python .\experiment_24_alignment_lemmas.py
```

## Suggested continuation

Test the broader principle:

```text
prediction is an output of the control-state expression
```

including:

```text
np1
np1 ± 2
np2
np2 ± 2
```

Compare exact expression-output membership against all other causal
predictions.

## Status

```text
Local lemmas: supported experimentally
Completeness: unproved
Universality: unproved
Goldbach proof: not established
```
