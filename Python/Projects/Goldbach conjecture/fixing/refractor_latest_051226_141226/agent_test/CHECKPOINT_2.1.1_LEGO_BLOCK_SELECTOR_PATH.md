# Checkpoint 2.1.1: Lego-Block Selector Path

## Branch identity

```text
2 = Lego-block/state-selector research direction
1 = first formal revision
1 = primary branch
```

## Core idea

Historical corrections should not be assumed either universally valid or
arbitrary. They can be treated as local transition blocks:

```text
advance frontier block
current-pair block
np1 block
np1 - 2 block
np2 / np2 - 2 prediction block
future-state storage block
```

The proof-oriented question is:

```text
Does the current machine state determine which block is required?
```

## Intended state choice

```text
If frontier state is missing:
    use a frontier-advance block

If current IEN already has a usable known pair:
    use the current-pair block

If a local np1 repair completes the required state:
    use the repair block

If no current action is complete:
    preserve the future prediction
```

The desired invariant is:

```text
accepted PD state remains valid
each earlier even IEN retains a certified pair
the selected block changes state or advances the frontier
```

## Evidence preserved

### Missing-frontier scale

Experiment 06 found 404 IEN states similar to IEN 8 through IEN 1000.

### Successful local blocks

The original `np1` family resolved seven cases:

```text
np1 + 5 = IEN
(np1 - 2) + 7 = IEN
np1 + 13 = IEN
```

Specific examples:

```text
12  = 7   + 5
24  = 19  + 5
48  = 43  + 5
96  = 89  + 7
224 = 211 + 13
384 = 379 + 5
768 = 761 + 7
```

### Strong-range falsification

Experiment 11 extended the families to IEN 100000.

```text
partner 5 family: 7 occurrences, last IEN 12288
partner 7 family: 7 occurrences, last IEN 12288
partner 13 family: 9 occurrences, last IEN 57344
only one occurrence produced the next frontier prime
```

The two equations:

```text
np1 + 5 = IEN
(np1 - 2) + 7 = IEN
```

are algebraically identical, so they are one block family, not independent
evidence.

## Branch conclusion

The local blocks are useful but not complete laws.

They should be preserved as conditional actions. The next research question is
the selector:

```text
Which state property chooses the block, and how do we prove one selected block
always advances the invariant?
```

## Frozen reproduction data

```text
experiment_results/checkpoint_2.1.1_lego_blocks_selector_path/
    2.1.1_missing_frontier.csv
    2.1.1_repair_conditions.csv
    2.1.1_np1_two_repair.csv
    2.1.1_pair_relevant_repair.csv
    2.1.1_small_partner_families.csv
    2.1.1_family_extension.csv
    2.1.1_summary.txt
```

## Source experiments

```text
experiment_06_missing_frontier.py
experiment_07_repair_conditions.py
experiment_08_np1_two_repair.py
experiment_09_pair_relevant_repair.py
experiment_10_small_partner_families.py
experiment_11_family_extension.py
```

## Suggested continuation

Do not extend the same partner offsets.

Next define candidate selector actions:

```text
FRONTIER_ADVANCE
CURRENT_PAIR
LOCAL_REPAIR
FUTURE_PREDICTION
```

For each IEN state, record:

```text
available blocks
selected block
state before
state after
progress measure
failure condition
```

Then attempt to prove:

```text
for every state, at least one block is available
and
every selected block preserves the invariant
```

## Mathematical status

Checkpoint 2.1.1 records a finite experimental path. It is not a proof and does
not claim the listed blocks complete all states.
