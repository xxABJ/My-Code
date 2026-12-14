# Experiment 12: Lego-Block Selector

## Starting point

Checkpoint 2.1.1 established:

- the historical formulas can be treated as local blocks;
- no isolated partner or offset tested so far is a general frontier law;
- a useful next step is to determine which block is selected by the state.

## Blocks

The selector defines four action types:

```text
CURRENT_PAIR
LOCAL_REPAIR
FRONTIER_ADVANCE
FUTURE_PREDICTION
```

Selection order:

1. Use an existing pair from `PD`.
2. Try a pair made from `np1`, `np1 - 2`, or `np1 + 2`.
3. Advance the odd-candidate frontier through the evolved `PD`.
4. Preserve a future expression prediction while no frontier action is needed.

## Finite result

Through IEN 10000:

```text
completed pairs:         4999
blocked IEN:             none
PD values retained:       734
stored predictions:        60
total actions:           5712

CURRENT_PAIR:            4975
FRONTIER_ADVANCE:         713
LOCAL_REPAIR:              24
FUTURE_PREDICTION:          0 terminal actions
```

Every nonterminal frontier action extended `PD`.
Every terminal pair action completed the current IEN.

## Local-repair examples

The 24 local repairs included:

```text
12   -> 7 + 5
28   -> 17 + 11
56   -> 37 + 19
80   -> 67 + 13
224  -> 211 + 13
652  -> 461 + 191
848  -> 619 + 229
1084 -> 653 + 431
3088 -> 2111 + 977
4952 -> 4201 + 751
9908 -> 6367 + 3541
```

The local repair block remains useful well beyond the original small examples.
It is not called often because most IEN values already have a pair in PD.

## What the selector solved

The experiment demonstrates a finite, deterministic dispatch rule:

```text
known pair       -> finish current IEN
repair pair      -> extend state and finish IEN
neither          -> advance odd-candidate frontier
```

There were no blocked states in the measured range.

That is progress because the previous experiments each tested a particular
formula. Experiment 12 tests how several blocks cooperate.

## The proof boundary

The selector currently relies on:

```text
FRONTIER_ADVANCE
```

for 713 actions.

That block advances an odd candidate and accepts it only when it survives all
relevant members of the evolved `PD`.

This is the key place requiring a proof.

The finite run establishes:

```text
For this selector and through IEN 10000, enough frontier actions occur to
complete every IEN.
```

It does not establish:

```text
For every state, frontier advancement eventually creates a partner for the
current IEN.
```

That is the exact induction claim still missing.

## Future predictions

The selector stored 60 future predictions. They did not become terminal actions;
the frontier block completed the corresponding current state first.

This supports the interpretation:

```text
prediction is an advisory future-state block
frontier/current-pair work remains the progress block
```

## Progress invariant

Experiment 12 enforces:

```text
If CURRENT_PAIR is selected:
    IEN is completed

If LOCAL_REPAIR is selected:
    PD grows or completes the pair
    IEN is completed

If FRONTIER_ADVANCE is selected:
    the frontier strictly increases
```

This is a measurable progress invariant. No action in the trace silently
changes state without one of these effects.

## Required proof theorem

The next theorem candidate is:

```text
For every even IEN and valid evolved PD,
one of the following holds:
1. PD already contains a pair;
2. np1, np1 - 2, or np1 + 2 completes a pair;
3. finitely many FRONTIER_ADVANCE actions produce such a pair.
```

The difficult part is claim 3.

Without it, the selector is a complete finite experiment but not a proof.

## Next experiment

Experiment 13 should measure claim 3:

For each `FRONTIER_ADVANCE` sequence:

```text
starting IEN
frontier before
number of candidates tested
number of new primes discovered
resulting pair
whether prediction matched the discovered candidate
distance from IEN to frontier
```

Then ask:

> Does the number of required frontier actions have a finite bound expressible
> from `ien`, `f`, and the active pair?

That would target the actual missing proof obligation instead of testing another
partner offset.

## Mathematical status

Experiment 12 demonstrates deterministic, nonblocking cooperation of the
Lego blocks through IEN 10000.

It does not prove nonblocking behavior for all IEN values. The finite
frontier-advance sequences expose the next theorem to investigate.

## Raw files

```text
experiment_12_block_selector.py
test_experiment_12_block_selector.py
experiment_results/experiment_12/12_block_selector_actions.csv
experiment_results/experiment_12/12_block_selector_summary.txt
```
