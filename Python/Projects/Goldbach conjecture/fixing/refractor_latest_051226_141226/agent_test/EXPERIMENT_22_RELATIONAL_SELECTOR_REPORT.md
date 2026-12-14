# Experiment 22: Relational State Selector

## Purpose

Experiment 21 rejected single scalar features as a complete selector.

Experiment 22 searches constrained conjunctions of at most three relational
conditions and evaluates:

```text
true positives
false positives
precision
recall
false negatives
```

The goal is not curve fitting. It is to find a small relation that is:

```text
exact on the tested states
simple enough to state
and theoretically meaningful
```

## Search space

The search used 2,429 combinations of one to three predicates involving:

```text
source family
density gap
prediction-hole index
prediction/frontier position
active pair position
f relative to IEN
np1/np2 positivity
mod-6 positions
prediction equality with np1, np1 - 2, np2, np2 - 2
```

## Best non-overfitting relation

The strongest simple sufficient condition was:

```text
prediction = control-state np1 - 2
```

Result:

```text
true positives:   4
false positives:  0
precision:        1.0
recall:           4 / 13 = 30.8%
missed dominant:  9
```

The four cases were:

```text
IEN 28:  prediction 17 = control np1 19 - 2
IEN 56:  prediction 37 = control np1 39 - 2
IEN 76:  prediction 53 = control np1 55 - 2
IEN 80:  prediction 67 = control np1 69 - 2
```

The same relation is associated with the causal `np1 - 2` source, but it is
evaluated using the **control state's** `np1`.

That is a cross-state alignment:

```text
prediction from the causal trajectory
    =
np1 - 2 from the control trajectory at the same IEN
```

## Why this is more meaningful than a source label

The statement:

```text
source = np1 - 2
```

only says how the causal trajectory computed a value.

The stronger relation:

```text
causal prediction = control_state.np1 - 2
```

says that the prediction is already a recognizable local transition of the
counterfactual state.

In other words, the prediction is not introducing an unrelated prime. It is
the exact ±2 correction that the control state can use next.

## Limits of the relation

The condition covers only 4 of 13 dominant cases.

Nine dominant cases involve other relations, including:

```text
prediction = np1
prediction = np2
prediction = np2 - 2
```

Therefore:

```text
control_state.np1 - 2
```

is a sufficient condition in the tested event set, not a necessary condition.

## Reliable-rule warning

The search found 283 combinations with zero false positives. Many are
redundant refinements of the same four events, for example:

```text
prediction = np1 - 2
source = np1 - 2 AND prediction = np1 - 2
hole <= 1 AND prediction = np1 - 2
partner below dense AND prediction = np1 - 2
```

These are not independent discoveries. They are overfit descriptions of the
same small subset.

The useful rule remains the simplest one:

```text
prediction = control np1 - 2
```

## Proof-oriented interpretation

This provides a candidate local lemma:

```text
If a strict causal prediction P satisfies:

    P = np1_control - 2

and

    P + partner = IEN
    partner is in PD
    P survives PD

then the prediction transition matches the control state's own first ±2
correction.
```

Such a lemma is conceptually stronger than an arbitrary prediction because it
states an alignment condition between two trajectories.

It would still need:

1. proof that the aligned state remains valid;
2. proof that it does not worsen the successor state;
3. proof that this condition can eventually be selected when progress is
   required.

## Why recall remains important

Precision of 1.0 is not a universal selector if recall is only 30.8%.

The machine can still contain nine other dominant opportunities not described
by this relation. A proof of the whole selector would need additional lemmas or
a different global condition.

## Correct next direction

Test this relation forward, without broadening the rule:

```text
P = control np1 - 2
```

Experiment 23 should:

1. identify every occurrence through the 250000 default range;
2. test whether it always yields the locally dominant/equivalent clone result;
3. compare it with all `np1 - 2` source cases;
4. verify that the relation predicts the transition before either trajectory
   is allowed to proceed.

If it fails, reject it.

If it remains exact, preserve it as a lemma candidate and then separately
search for the remaining `np1`, `np2`, and `np2 - 2` families.

## Mathematical status

Experiment 22 discovers a small exact relation:

```text
4 dominant
0 false positives
9 dominant cases not covered
```

It is a promising local sufficient condition, not a complete selector and not
a proof.

## Raw files

```text
experiment_22_relational_selector.py
test_experiment_22_relational_selector.py
experiment_results/experiment_22/22_relational_rules.csv
experiment_results/experiment_22/22_reliable_rules.csv
experiment_results/experiment_22/22_balanced_rules.csv
experiment_results/experiment_22/22_relational_selector_summary.txt
```
