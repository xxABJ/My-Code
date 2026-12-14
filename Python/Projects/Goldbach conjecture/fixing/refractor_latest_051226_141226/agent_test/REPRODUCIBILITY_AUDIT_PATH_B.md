# Reproducibility Audit (Path B)

## Run scope

The following command sequence was executed from `agent_test`:

```text
python experiment_17_million_scale.py
python experiment_26_expression_priority.py
python experiment_31_projection_selector.py
python experiment_37_fallback_termination_claim.py
python experiment_38_cq1_certification_latency.py
python experiment_39_cq1_quantifier_stress.py
python experiment_28_fallback_bound.py
```

## Observed outputs (high-level)

1. Experiment 17:
   - completed pairs matched causal/control at 499,999 each;
   - blocked states: 0 in both modes;
   - action reduction: 330.

2. Experiment 26:
   - control vs expression-first action delta: 380.

3. Experiment 31:
   - action reduction: 425;
   - PD-value reduction: 43.

4. Experiment 37:
   - fallback states checked: 1,641;
   - counterexamples: 0.

5. Experiment 38:
   - max certification latency: 0;
   - positive-latency states: 0.

6. Experiment 39:
   - structural classes: 21;
   - classes with positive latency: 0.

7. Experiment 28:
   - max dense advance: 948;
   - `log^2` and `sqrt` bounds failed;
   - half-interval bound held.

## Consistency result

Current publishable-package claim values are consistent with regenerated
summary outputs.
