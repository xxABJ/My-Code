# Experiment 20: Cloned State Evolution

## Purpose

Experiment 19 used static future-pair capacity and failed to distinguish useful
states.

Experiment 20 fixes that by cloning the exact control state immediately before
each causal prediction:

```text
state S
 ├── control transition
 └── strict causal-prediction transition
```

Both clones then evolve for 100 IEN values using their own resulting state.

## Why cloning matters

Earlier comparisons used two full trajectories that had already diverged at
previous prediction uses. That made a later benefit or cost a mixture of:

- the current decision;
- every earlier trajectory difference.

Cloning isolates one decision:

```text
same starting PD
same dense frontier
same pair
same IEN
different first transition
```

## Result

```text
Scale limit:                         250000
Causal event states cloned:             102
Horizon:                            100 IEN

Causal dominant:                         13
Control dominant:                         0
Equivalent:                              89
Tradeoff:                                 0
Blocked clones:                           0

Total action advantage:                 117
```

“Causal dominant” means:

```text
fewer actions
and
no greater PD growth
```

## Main result

In this local, exact-state comparison:

```text
prediction-selected transition never performed worse
than the control transition
```

The result was either:

- exactly equivalent: 89 cases;
- strictly dominant: 13 cases.

This changes the interpretation of Experiment 18. The earlier harmful
downstream states were caused by accumulated path divergence, not necessarily
by the single current prediction choice.

## Causal-dominant cases

The 13 locally dominant events were:

```text
IEN 12, 28, 56, 76, 80, 88, 224, 260, 718,
2518, 5576, 8030, 172342
```

Examples:

```text
IEN 76:
    control actions: 124
    causal actions:  119
    advantage: 5

IEN 224:
    control actions: 136
    causal actions:  126
    advantage: 10

IEN 260:
    control actions: 131
    causal actions:  121
    advantage: 10

IEN 2518:
    control actions: 124
    causal actions:  101
    advantage: 23

IEN 5576:
    control actions: 128
    causal actions:  104
    advantage: 24
```

The largest observed local action advantage was 24.

## PD-growth result

The causal branch either:

- used the same number of newly retained values;
- or required fewer new values.

It never won actions by inserting more state in the measured dominant cases.

This makes the dominant examples stronger than a simple shortcut: they reduce
work without expanding `PD` as much as control.

## What happened at IEN 7210?

Experiment 18 labeled IEN 7210 harmful in the globally diverged trajectory.

Experiment 20 tested that event from an exact local control state:

```text
neither branch was blocked
their 100-IEN future work was equivalent at this horizon
```

The earlier -31 effect therefore came from accumulated previous path choices,
not from this single cloned transition being intrinsically harmful.

## Important selector implication

The strict condition:

```text
prediction survives PD
and
ien - prediction is in PD
```

is locally safe in all 102 tested decision points:

- 89 equivalent future evolutions;
- 13 improved evolutions;
- no control-dominant evolutions;
- no blocked clone.

This is the strongest experimental condition found so far.

## Why this is closer to a proof

The condition now has a local transition form:

```text
State S
Prediction P
P survives
IEN - P is present

Tprediction(S)
```

The experiment shows over 102 cloned cases:

```text
Tprediction(S)
does not perform worse than Tcontrol(S)
over the tested 100-IEN horizon
```

That is still a finite statement, but it is closer to a useful proof obligation:

```text
If a strict prediction pair exists, choosing it preserves progress and local
state quality.
```

The next proof-oriented task is to determine the exact class of states in
which this condition appears.

## What still prevents a theorem

Three issues remain:

1. The 13 improvements are sparse.
2. 89 cases have no improvement despite prediction.
3. The finite 100-IEN horizon does not prove an infinite trajectory property.

The result establishes local non-regression under the tested rules; it does not
yet establish existence of such a prediction at every state.

## Next experiment

Experiment 21 should classify the 13 dominant states and test:

```text
what state condition separates
CAUSAL_DOMINANT
from
EQUIVALENT
```

Compare:

- dense-frontier gap;
- peak/dense ratio;
- pair used by control;
- prediction source;
- `f`, `odd_part`, `np1`, `np2`;
- amount of immediately avoided backfill;
- whether the prediction is a future hole below peak(PD).

The target is a sufficient condition, not merely another correlation:

```text
state condition C
=> strict prediction is locally dominant
```

## Mathematical status

Experiment 20 provides 102 exact cloned-state comparisons:

```text
13 strict improvements
89 exact/effective equivalents
0 control-dominant cases
0 blocked clones
```

This is strong finite evidence for local non-regression of the strict
prediction block.

It is not yet a proof of universal transition availability or Goldbach's
conjecture.

## Raw files

```text
experiment_20_cloned_state_evolution.py
test_experiment_20_cloned_state_evolution.py
experiment_results/experiment_20/20_cloned_state_evolution.csv
experiment_results/experiment_20/20_cloned_state_evolution_summary.txt
```
