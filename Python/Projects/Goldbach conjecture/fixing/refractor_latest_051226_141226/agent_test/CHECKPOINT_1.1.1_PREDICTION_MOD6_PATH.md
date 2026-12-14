# Checkpoint 1.1.1: Prediction and Mod-6 Path

## Branch identity

```text
1 = prediction/residual research direction
1 = first formal revision
1 = primary branch
```

## Path question

Do future `np2` predictions or their distance residuals have a stable modular-6
relationship?

## Preserved findings

- Experiment 03 produced 321 prediction records.
- 241 were ahead of the current frontier.
- Future predictions came from `np2` (113) or `np2 - 2` (128).
- Experiment 04 rejected:

```text
distance_ahead = next_prime_gap + stable_branch_term
```

- Only 7 of 241 predictions matched the immediate next-prime gap.
- 133 of 241 residuals were divisible by 3 and 6.
- 108 residuals were not divisible by 3.

## Status

Preserved for possible modular investigation.

This branch is not evidence for a general proof law. The mod-6 observation may
inherit from the natural `6k ± 1` form of primes greater than 3.

## Frozen reproduction data

```text
experiment_results/checkpoint_1.1.1_prediction_mod6_path/
    1.1.1_predictions.csv
    1.1.1_prediction_law.csv
    1.1.1_prediction_summary.txt
    1.1.1_prediction_law_summary.txt
```

## Source experiments

```text
experiment_03_expression_prediction.py
experiment_04_prediction_law.py
EXPERIMENT_03_EXPRESSION_PREDICTION_REPORT.md
EXPERIMENT_04_PREDICTION_LAW_REPORT.md
```

## Resume command

From `agent_test`:

```powershell
python .\experiment_03_expression_prediction.py
python .\experiment_04_prediction_law.py
```

## Do not confuse with

Checkpoint 2.1.1 studies local repair blocks and state selection. It does not
claim that the mod-6 observation is the transition rule.
