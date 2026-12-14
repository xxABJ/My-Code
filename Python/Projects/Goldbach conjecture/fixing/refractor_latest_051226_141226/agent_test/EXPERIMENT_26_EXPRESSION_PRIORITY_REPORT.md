# Experiment 26: Expression-Priority Policy

## Purpose

Experiments 23–25 identified three useful ideas:

```text
exact control-expression alignment
strict valid-pair prediction
sequential fallback/backfill
```

Experiment 26 tests a deterministic ordering:

```text
1. Use an exact control-expression output when it completes a pair.
2. Otherwise continue the established selector.
```

Three modes were compared:

1. control;
2. expression only;
3. expression first.

## Result through IEN 250000

| Mode | Completed IENs | Actions | Expression actions | PD values |
|---|---:|---:|---:|---:|
| control | 124999 | 136944 | 0 | 12015 |
| expression only | 124999 | 136564 | 126 | 11817 |
| expression first | 124999 | 136564 | 126 | 11817 |

```text
Blocked states in all modes: 0
Action reduction:              380
```

## Important equality

The expression-only and expression-first trajectories were identical.

That means the tested fallback did not add any different causal use beyond the
six explicit expression outputs:

```text
np1
np1 - 2
np1 + 2
np2
np2 - 2
np2 + 2
```

At this selector boundary, the causal prediction set was already contained in
the expression-output set.

## Expression policy

The resulting tested transition policy is:

```text
Compute control-state expression outputs.

If an output P satisfies:
    P survives PD
    IEN - P is in PD
    P is not merely the existing-pair branch

select P.

Otherwise:
    use existing pair, local repair, or backfill.
```

This policy completed every tested IEN.

## Why this is closer to the original goal

Earlier experiments focused on arbitrary patterns:

```text
small partners
modular residues
future prediction distance
```

Experiment 26 tests a compact expression-driven transition policy.

```text
Expression output -> valid pair -> state transition
```

is now the preferred branch of the machine.

## Measured gains

Expression actions:

```text
126
```

Action reduction:

```text
380
```

PD reduction:

```text
12015 - 11817 = 198
```

The expression path does not only save time. It also reduces retained state in
the tested model.

## What remains

This still depends on fallback. The finite result does not show:

```text
expression outputs always exist
expression outputs always complete a pair
fallback/backfill terminates for every state
```

The remaining proof target is now more precise:

```text
When no expression output completes the current IEN,
why is the required fallback finite and sufficient?
```

## Strongest result

The expression output itself can be used as a deterministic preferred
transition rather than as an observation.

It preserved:

```text
all 124999 completed IEN values
all pair validity
all progress invariants tested
```

and reduced work and state.

## Next experiment

Experiment 27 should analyze the **fallback trigger**:

```text
no expression output forms a pair
```

For each trigger, record:

```text
distance from IEN to dense frontier
number of backfill actions
which output first becomes valid
whether one finite arithmetic relation predicts termination
```

That is now directly on the proof boundary.

## Mathematical status

Experiment 26 supports the expression as a preferred transition policy for a
finite range.

It does not eliminate fallback and does not prove universal termination.

## Raw files

```text
experiment_26_expression_priority.py
test_experiment_26_expression_priority.py
experiment_results/experiment_26/26_expression_priority.csv
experiment_results/experiment_26/26_expression_priority_summary.txt
```
