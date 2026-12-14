# Theorem Numerical Appendix

## Why this exists

This appendix gives explicit computed quantities from existing experiment CSV
files, so theorem-track discussion is anchored to concrete calculations.

## Source files

- `experiment_results/experiment_37/37_fallback_termination_records.csv`
- `experiment_results/experiment_31/31_projection_selector.csv`
- `experiment_results/experiment_26/26_expression_priority.csv`

## Calculations

### Fallback scan profile (Experiment 37)

Given `N = 1641` fallback states:

```text
mean(scan_actions_required)   = 38.297380
median(scan_actions_required) = 24
max(scan_actions_required)    = 474

mean(candidates_tested)       = 38.297380
mean(primes_admitted)         = 7.124314
```

Termination-mode counts:

```text
known_pair   = 1641
local_repair = 0
```

Tail counts:

```text
scan_actions_required >= 100 : 135
scan_actions_required >= 200 : 12
scan_actions_required >= 300 : 2
scan_actions_required >= 400 : 1
```

### Projection selector impact (Experiment 31)

Control vs projection:

```text
action_delta = 136564 - 136139 = 425
action_delta_percent = 425 / 136564 * 100 = 0.311209%

fallback_delta = 1767 - 1680 = 87
fallback_delta_percent = 87 / 1767 * 100 = 4.923599%
```

### Expression-first impact (Experiment 26)

Control vs expression-first:

```text
action_delta = 136944 - 136564 = 380
action_delta_percent = 380 / 136944 * 100 = 0.277486%
```

## Interpretation boundary

These are finite-range computed quantities. They support model diagnostics and
conditional theorem discussions, but they are not universal proof steps.
