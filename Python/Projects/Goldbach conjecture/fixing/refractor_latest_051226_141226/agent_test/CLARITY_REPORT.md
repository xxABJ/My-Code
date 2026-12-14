# Clarity Report: Original Algorithm vs. New State-Machine Versions

## Purpose

This report explains how the original Goldbach script differs from:

- `state_machine.py`
- `state_machine_step_by_step.py`

It focuses on how each file expresses its logic, rather than claiming that
one style has no value. The original file contains the research history;
the new files attempt to preserve the core idea in two clearer forms.

## 1. Core idea

All three versions share the same broad experiment:

1. Start with `2`.
2. Build a list called `PD`.
3. Use discovered values to evaluate later candidates.
4. Search for two prime values whose sum is an even number.
5. Use the result of one iteration to affect later iterations.

The major difference is the rule used before a value becomes part of `PD`.

### Original file

The original generally follows:

```text
construct candidate
       |
       v
attempt repair
       |
       v
check or modify result
       |
       v
possibly add to PD
```

This can be summarized as:

```text
guess -> repair -> accept
```

### New files

The new files follow:

```text
select candidate
       |
       v
test against certified PD values
       |
       v
reject if a divisor is found
       |
       v
accept only if no divisor is found
```

This can be summarized as:

```text
candidate -> certify -> accept
```

That difference is the main reason the new files are easier to reason about:
there is one clear point at which a value becomes trusted.

## 2. How the original file expresses the machine

The original file is a record of many discoveries and attempted fixes. It
contains concepts such as:

- repeated division to produce `_en`;
- the largest known value `_bPD`;
- the state-dependent multiplier `f`;
- `np1` and `np2`;
- `BIGGER` and `SMALLER OR EQUAL` branches;
- `F_F_fix()` and ±2 corrections;
- `MC()` pair fallback;
- `shape_checker()`;
- the `pairs`, `ns`, and `dfpd_output` flags;
- temporary insertion and later removal from `PD`.

These features make the code faithful to a long experimental process. Each
branch represents something that was observed or suspected while investigating
the behavior.

The cost is that the complete path is difficult to follow. For one value of
`ien`, the reader may need to track:

```text
global state
  -> local state
    -> a guessed pair
      -> divisibility result
        -> correction function
          -> recursive correction
            -> fallback search
              -> insertion into PD
```

The same conceptual action, such as rejecting or adding a candidate, also
appears in several different parts of the file.

## 3. What `state_machine.py` changes

`state_machine.py` is the structured version. It represents the machine with a
small set of named phases:

```text
SEED
  -> CLASSIFY
  -> SEARCH_PAIR
  -> ADVANCE
  -> COMPLETE
```

The phases are intended to answer separate questions.

| Phase | Question |
|---|---|
| `SEED` | What initial trusted state does the machine need? |
| `CLASSIFY` | Is the current number certified by the evolved `PD` state? |
| `SEARCH_PAIR` | Can the current even number be made from two certified values? |
| `ADVANCE` | What candidate should be processed next? |
| `BLOCKED` | Did the machine encounter an unresolved even number? |
| `COMPLETE` | Has the chosen finite limit been reached? |

The implementation also creates certificates:

- a `DivisibilityCertificate` records the candidate, the divisor if found,
  and the divisors tested;
- a `GoldbachCertificate` records the even number and its accepted pair.

This version is clearer mathematically because a future reader can locate the
prime-acceptance rule and pair-acceptance rule independently:

```text
_classify_candidate()  -> decides whether a candidate survives
_search_pair()         -> decides whether an even number has a pair
step()                 -> selects the next phase
```

Its disadvantage is that it uses more programming structure—classes, enums,
dataclasses, snapshots, and private helper methods. Someone learning from the
original script may need to learn these Python concepts before following the
number pathway.

## 4. What `state_machine_step_by_step.py` changes

`state_machine_step_by_step.py` deliberately resembles the original style more
closely.

It has global values:

```python
PD = []
IEN_notskipped = []
IEN_skipped = []
ien = 4
candidate = 2
state = "START"
```

It also uses one visible function for each action:

```text
START
  -> NEXT_CANDIDATE
  -> CHECK_CANDIDATE
  -> ADVANCE_CANDIDATE
  -> CHECK_GOLDBACH_PAIR
  -> NEXT_IEN
```

During execution, it prints what it is doing:

```text
Checking candidate 7 using only the evolved PD list.
Does 2 divide 7?
Does 3 divide 7?
7 is certified and added to PD.
```

This is the easier new file for tracing the experiment line by line. Its main
path can be read like a set of numbered instructions.

It is less abstract than `state_machine.py`, but it uses the same central
invariant: an unverified value is never inserted into `PD`.

## 5. The most important difference: `PD`

In the original file, `PD` is both:

- the source of known state; and
- a place where experimental candidates are inserted.

That means the reader must determine whether a member of `PD` is:

- a genuine discovered prime;
- a temporary candidate;
- a repaired value;
- or a value waiting to be removed.

In the new files, `PD` has one meaning:

> It contains only values accepted by the machine's divisibility process.

There are no temporary insertions, quotient insertions, or repair insertions.

This does not make the underlying idea less evolutionary. It makes the state
more trustworthy, because later calculations depend only on accepted history.

## 6. Pair-search comparison

In the original file, pair search is mixed into the same branches that generate
and repair candidates.

The new step-by-step pathway separates it:

```text
Once the machine has classified candidates up to the current IEN:
    for np1 in PD:
        np2 = IEN - np1
        if np2 is in PD:
            record the pair
```

This means there are two distinct operations:

1. Decide which values belong in `PD`.
2. Use those values to search for a Goldbach pair.

Separating those operations makes it easier to identify the source of a wrong
result.

## 7. Side-by-side comparison

| Question | Original file | `state_machine.py` | Step-by-step version |
|---|---|---|---|
| Main style | Long research script | Structured state machine | Visible procedural state machine |
| Candidate generation | Many arithmetic and repair paths | Sequential candidate processing | Sequential printed pathway |
| Prime acceptance | Distributed across branches | One classification gate | One `check_candidate()` function |
| Pair search | Interwoven with repairs | Separate `_search_pair()` function | Separate `check_goldbach_pair()` function |
| State storage | Multiple flags and global values | Machine fields and named phases | Global variables and string phases |
| Temporary `PD` members | Possible | No | No |
| Tracing | Extensive but branching output | Snapshot/certificate oriented | Most literal printed trace |
| Best use | Preserving experiments and observations | Long-term implementation | Learning and following the pathway |
| External prime checker | No | No | No |

## 8. Which version should be used for what?

### Use the original file when:

- recording research ideas;
- preserving every attempted correction;
- comparing old branches;
- investigating why a particular heuristic was introduced.

### Use `state_machine_step_by_step.py` when:

- following the machine by hand;
- explaining each transition aloud;
- experimenting with the historical naming;
- learning how `PD` evolves.

### Use `state_machine.py` when:

- adding automated tests;
- extending the state machine;
- producing certificates;
- preventing one bug from reappearing through another branch;
- turning an experiment into a maintainable implementation.

## 9. What was preserved

The new versions preserve the central experimental identity:

- `2` is the seed;
- `PD` evolves over time;
- discovered values test later candidates;
- each even number is searched using the current state;
- no external prime checker is used;
- the result depends on the machine's own accumulated information.

What was removed was the repair network and temporary use of `PD`. The new
versions do not reproduce every historical mechanism, but they isolate the
principle that the project now needs to prove dependable:

> The state must not become contaminated by a value that has not passed the
> machine's own acceptance rule.

## 10. Conclusion

The original file is a detailed map of how the idea was discovered. Its
branching structure records the experiments, failed assumptions, and attempted
repairs.

`state_machine.py` is a consolidated implementation of the same broad idea.
It gives each mathematical responsibility a named location and protects the
state with a single acceptance rule.

`state_machine_step_by_step.py` is the bridge between them. It keeps the same
state protection as the structured version, but exposes the pathway using a
style closer to the original script.

The most useful development method is therefore:

```text
experiment in the original style
        |
        v
extract the dependable rule
        |
        v
place the rule in an explicit state
        |
        v
test it independently
```
