# Successful Mappings

## Purpose

This report records the useful mappings found from the original state-machine
idea through Experiment 12.

The word **successful** does not mean “Goldbach's conjecture is proved.” It
means:

```text
a finite observation was reproduced;
its mechanism was isolated;
its limits were recorded;
the result changed the next experiment.
```

This report connects the research path so it can be reviewed without assuming
that failed or local observations are universal laws.

## Executive conclusion

The research began with a large, branching implementation that mixed:

- state evolution;
- prime candidate discovery;
- pair construction;
- repair heuristics;
- temporary state insertion;
- interactive execution.

The early structured versions established that `PD` could be protected, but
they also replaced the original transition expression. That was useful for
verification but not sufficient for understanding the user's method.

The later experiments therefore returned to the original expression:

```text
f = active pair * 2
    or largest(PD) * 2

SMALLER:
    np1 = f - odd_part(ien)
    np2 = ien - np1

BIGGER:
    np1 = ien - largest(PD)
    np2 = ien - np1
```

The most important mapping was:

```text
original state expression
        +
historical local repair blocks
        +
frontier synchronization
        ->
deterministic block selector
```

Experiment 12 completed all 4,999 even values from 4 through 10,000 without a
blocked state.

That is a successful finite mapping. The universal termination and frontier
claims still need proof.

---

## 1. What the original method was trying to do

The original file was not merely a conventional prime checker.

Its state contained a running history:

```text
S = (ien, PD, pair state, active flags)
```

For each even number it:

1. derived `_en`;
2. selected a feedback value `f`;
3. generated `np1` and `np2`;
4. repaired failed candidates;
5. attempted to maintain a pair summing to the current `ien`.

The method therefore treated prime discovery and Goldbach-pair construction as
one feedback process.

The central research question became:

```text
Does the feedback expression itself contain a useful state transition, and
if so, when should each historical repair be selected?
```

---

## 2. Why the first implementation was not the answer

The first agent implementation protected `PD` using a conventional
certification loop.

It demonstrated:

- 1,229 primes through 10,000;
- 4,999 Goldbach pairs;
- correct finite results.

But it replaced the user's core expression with:

```text
test each candidate against known primes
then search for a pair
```

That approach was useful as a control, but it did not explain the original
machine.

The user correctly identified this distinction:

> a reliable computation is not the same as understanding or proving the
> proposed state-expression method.

The research then returned to the original equations.

---

## 3. Mapping 1: the original transition was formalized

The first successful mapping was explicit:

```text
State = (ien, PD, pairs, pair)
```

The principal equation was split from its repair history.

### Feedback value

```text
if pair state is active:
    f = pair * 2
else:
    f = largest(PD) * 2
```

### Primary candidates

```text
BIGGER:
    np1 = ien - largest(PD)
    np2 = ien - np1

SMALLER:
    np1 = f - _en
    np2 = ien - np1
```

### Historical correction blocks

```text
7-based patch
divisor reduction
mirrored f - np2
np1 - 2
np1 + 2
MC pair search
```

This mapping mattered because it separated:

- the original expression;
- the candidate repairs;
- the state used for future transitions.

Without that separation, a successful run could not reveal which mechanism
produced progress.

---

## 4. Mapping 2: the sum invariant was stable

### Experiment 01

Experiment 01 compared the original expression with and without historical
repairs.

Result for 499 transitions:

```text
np1 + np2 = ien
```

was preserved in every transition.

That was the first clear successful invariant.

However, preserving the sum was not sufficient:

```text
np1 + np2 = ien
```

does not imply:

```text
np1 in PD
np2 in PD
```

This created the key distinction between:

```text
sum preservation
state synchronization
```

---

## 5. Mapping 3: the missing-state problem was identified

The earliest representative case was IEN 8:

```text
PD = [2, 3]
required pair = 3 + 5
5 is not yet in PD
```

The formula could preserve the sum but did not necessarily synchronize the
prime state.

Experiment 02 compared three ways to advance `PD`:

| Mechanism | Pairs through 1000 | Result |
|---|---:|---|
| Original expression | 496/499 | highly productive, but unsynchronized |
| Complement only | 1/499 | cannot bootstrap |
| Independent odd front | 499/499 | complete finite control |

The useful mapping was:

```text
the original expression behaves partly as a predictor
the synchronized front behaves as a completeness control
```

This did not replace the original expression. It made its role measurable.

---

## 6. Mapping 4: `np2` carried a future-state signal

Experiment 03 measured values generated ahead of the current frontier.

Result:

```text
321 prediction records
241 future predictions
113 from np2
128 from np2 - 2
0 future predictions from np1
0 future predictions from np1 + 2
```

Examples:

```text
IEN 18 -> np2 - 2 = 19
IEN 34 -> np2 - 2 = 43
IEN 38 -> np2 = 47
IEN 46 -> np2 - 2 = 61
IEN 54 -> np2 = 71
```

The useful mapping was:

```text
np1 behaved more like a current-state/control side
np2 behaved more like a future/complement side
```

This was not accepted as a proof law. It became a separate research branch and
was saved as Checkpoint 1.1.1.

---

## 7. Mapping 5: simple explanations were rejected

### Next-prime-gap explanation

Experiment 04 tested:

```text
prediction distance = next-prime gap + branch term
```

Only 7 of 241 future predictions matched the immediate next-prime gap.

The residuals varied widely. A modular observation was noted:

```text
133 of 241 residuals were divisible by 6
```

but 108 were not. The residual therefore did not form the claimed simple law.

This branch was preserved as:

```text
Checkpoint 1.1.1: prediction/mod-6 path
```

It remains useful for future modular exploration but is not the current proof
direction.

### First-difference explanation

Experiment 05 tested whether consecutive states repeated a compact difference
signature.

Result:

```text
498 transitions
462 unique full signatures
```

A simple first-difference transition law was rejected for the tested path.

---

## 8. Mapping 6: IEN 8 was a general class, not a single exception

Experiment 06 studied all IEN values whose current `PD` lacked a valid pair
component.

Through 1000:

```text
404 missing-frontier cases
```

The local original operations resolved:

```text
9 of 404 cases
```

Direct `np1` or `np2` resolved:

```text
6 of 404 cases
```

The exact successful IEN values were:

```text
8, 12, 18, 24, 48, 96, 224, 384, 768
```

This established:

- IEN 8 was representative, not isolated;
- the original expression could find a missing state;
- it did not do so consistently without another mechanism.

---

## 9. Mapping 7: repairs were reclassified as Lego blocks

Originally, repairs were treated as patches that might hide a bad formula.

The user raised the correct concern:

```text
the repairs may be part of the discovery method
```

Experiment 07 therefore tested whether successful repairs had a consistent
condition.

The strongest observation was:

```text
8 of the 9 successful local cases involved the np1 side
```

Successful transformations included:

```text
np1
np1 - 2
f - odd_part
```

This mapped repairs into explicit blocks rather than arbitrary branches:

```text
current-pair block
np1 block
np1 - 2 block
future-prediction block
frontier-advance block
```

---

## 10. Mapping 8: validity and relevance were separated

Experiment 08 tested:

```text
choose np1 if valid
otherwise choose np1 - 2
```

It failed as a selection rule:

```text
7 correct missing-value selections
136 false np1 selections
121 false np1 - 2 selections
```

This produced an important distinction:

```text
A candidate can be prime and still be irrelevant.
```

The stronger condition was:

```text
candidate survives PD
and
ien - candidate is already in PD
```

Experiment 09 tested that pair-relevance rule:

```text
108 relevant pairs
7 exact frontier repairs
101 relevant pairs that were not the missing frontier pair
```

The next distinction was:

```text
valid Goldbach pair
≠
required state-advance pair
```

Both are meaningful, but only the second advances the missing frontier.

---

## 11. Mapping 9: the exact small-partner patterns

Experiment 10 classified the seven exact repairs by small partner:

```text
partner 5  + np1       : 4 cases
partner 7  + np1 - 2   : 2 cases
partner 13 + np1       : 1 case
```

Exact examples:

```text
12  = 7   + 5
24  = 19  + 5
48  = 43  + 5
96  = 89  + 7
224 = 211 + 13
384 = 379 + 5
768 = 761 + 7
```

These were useful Lego examples, but Experiment 11 strongly extended the range
to IEN 100000 to test them as possible laws.

Results:

```text
partner 5 family:  7 occurrences, last IEN 12288
partner 7 family:  7 occurrences, last IEN 12288
partner 13 family: 9 occurrences, last IEN 57344
only 1 occurrence produced the immediate next frontier prime
```

The conclusion was not that the blocks were useless. It was:

```text
they are conditional local blocks
not complete frontier laws
```

Also:

```text
(np1 - 2) + 7 = np1 + 5
```

so those two apparent families are one algebraic relation.

These findings were preserved as:

```text
Checkpoint 2.1.1: Lego-block selector path
```

---

## 12. Mapping 10: the selector architecture

The major successful integration occurred in Experiment 12.

The selector tries:

```text
1. CURRENT_PAIR
2. LOCAL_REPAIR
3. FRONTIER_ADVANCE
4. FUTURE_PREDICTION
```

The exact priority is:

```text
If PD already has a Goldbach pair:
    complete IEN.

Else if np1, np1 - 2, or np1 + 2 forms a pair with PD:
    extend PD and complete IEN.

Else:
    advance the odd-candidate frontier.
```

An expression result may be stored as a future prediction, but it is not
allowed to replace a state-changing frontier action.

This is the first complete cooperation model for the historical blocks.

---

## 13. Experiment 12 result

Through IEN 10000:

```text
completed pairs:         4999
blocked states:             0
PD values:                734
future predictions:        60
total actions:           5712
```

Block usage:

```text
CURRENT_PAIR:            4975
FRONTIER_ADVANCE:         713
LOCAL_REPAIR:              24
```

Every recorded action made measurable progress:

```text
CURRENT_PAIR      -> completed the current IEN
LOCAL_REPAIR      -> extended state and completed the IEN
FRONTIER_ADVANCE  -> strictly increased the frontier
```

Examples of local repairs included:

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

The experiment demonstrates that the blocks can cooperate deterministically
over the tested finite range.

---

## 14. What has actually been proved by Experiment 12

Experiment 12 proves, within its executable model:

```text
for every even IEN from 4 through 10000:
the selector found a valid pair;
PD did not enter an invalid state;
the action trace advanced.
```

It proves this by finite computation and recorded transition invariants.

It does **not** prove:

```text
for every possible even IEN;
the frontier block always terminates with a pair;
the original unmodified script has this property;
Goldbach's conjecture.
```

That distinction is central to honest progress.

---

## 15. The exact proof boundary after Experiment 12

The only major progress block not yet formalized is:

```text
FRONTIER_ADVANCE
```

The theorem needed is:

```text
For every even IEN and valid evolved PD,
one of the following eventually holds:

1. PD already has a pair for IEN;
2. a local repair creates a pair for IEN;
3. finitely many frontier advances produce such a pair.
```

Parts 1 and 2 are directly testable at a state.

Part 3 requires an argument about:

- the number of frontier candidates;
- how far the frontier must advance;
- why a partner is guaranteed to appear;
- why the process cannot cycle or become permanently blocked.

This is where the proof attempt now begins in a meaningful sense.

---

## 16. What remains useful from every major branch

### Original expression

```text
Generates sum-preserving np1/np2 candidates.
```

### `np2` prediction path

```text
May store future frontier candidates.
```

Preserved by Checkpoint 1.1.1.

### `np1` repair path

```text
Sometimes completes an IEN with an existing PD partner.
```

Preserved inside Checkpoint 2.1.1.

### Odd frontier

```text
Provides synchronization and measurable progress.
```

### Pair search

```text
Finishes an IEN once state contains the required components.
```

### Selector

```text
Chooses the next measured action.
```

---

## 17. Why this path was taken

The progression followed a necessary sequence:

1. **Reliable control:** determine that a clean state can compute the task.
2. **Return to the original method:** isolate `_en -> f -> np1/np2`.
3. **Find the first invariant:** sum preservation.
4. **Find the first failure:** state synchronization at IEN 8.
5. **Test possible repairs:** distinguish prediction, frontier advance, and
   pair repair.
6. **Reject simple explanations:** no next-gap law, no simple delta law.
7. **Preserve useful local behavior:** `np2` predictions and `np1` repairs.
8. **Falsify local laws over a long range:** partner families do not remain
   complete.
9. **Combine blocks:** let a selector choose among them.
10. **Expose the remaining proof obligation:** bound frontier advancement.

This is positive progress because the research moved from:

```text
"the machine behaves interestingly"
```

to:

```text
"these blocks cooperate;
this invariant is preserved;
this exact frontier claim remains unproved"
```

---

## 18. Checkpoints and review order

### Checkpoint 1.1.1

Prediction and mod-6 path:

```text
CHECKPOINT_1.1.1_PREDICTION_MOD6_PATH.md
```

Use it when investigating future-oriented `np2` behavior or residual structure.

### Checkpoint 2.1.1

Lego-block selector path:

```text
CHECKPOINT_2.1.1_LEGO_BLOCK_SELECTOR_PATH.md
```

Use it for Experiments 06–11 and the historical local repair path.

### Experiment 12

Current integrated selector:

```text
EXPERIMENT_12_BLOCK_SELECTOR_REPORT.md
```

### Recommended review order

```text
1. ORIGINAL_TRANSITION_MAP.md
2. EXPERIMENT_01_ORIGINAL_EXPRESSION_REPORT.md
3. EXPERIMENT_02_PD_ADVANCE_REPORT.md
4. EXPERIMENT_06_MISSING_FRONTIER_REPORT.md
5. EXPERIMENT_07_REPAIR_CONDITIONS_REPORT.md
6. EXPERIMENT_11_FAMILY_EXTENSION_REPORT.md
7. EXPERIMENT_12_BLOCK_SELECTOR_REPORT.md
8. this report
```

---

## 19. What should happen next

The next experiment should not search for another arbitrary offset.

It should measure:

```text
FRONTIER_ADVANCE sequence
    -> candidates tested
    -> primes admitted
    -> pair eventually found
    -> number of actions required
```

For every frontier sequence, record:

```text
starting IEN
starting frontier
required prime
number of tested odd candidates
distance from starting frontier
which prediction matched, if any
```

The target theorem is:

```text
The number of frontier actions before pair completion is finite and bounded by
a state-expressible quantity.
```

If a bound appears, it may become an induction step.

If no bound appears, Experiment 12 remains a successful finite selector, but
not a proof.

---

## 20. Honest final status

We have reached a useful proof-oriented model:

```text
PD state + original expression + local blocks + frontier selector
```

The machine has a deterministic selector that completed 4,999 IEN values
without blocking through 10,000.

The successful mappings are real:

- sum preservation;
- future prediction;
- local `np1` repair;
- frontier synchronization;
- pair relevance;
- block selection;
- measurable progress.

None of them alone is a proof.

Together, they reduce the unsolved problem to one specific claim:

```text
bounded frontier completion for every valid state
```

That is where the next proof attempt should continue.
