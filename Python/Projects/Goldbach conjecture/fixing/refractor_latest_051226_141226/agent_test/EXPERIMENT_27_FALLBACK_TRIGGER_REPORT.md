# Experiment 27: Genuine Fallback Trigger

## Purpose

Experiment 26 established the expression as a preferred transition policy.

Experiment 27 asks what happens when:

```text
no expression output forms a pair
no existing pair is available
no local repair completes the IEN
```

Those states are the true fallback boundary.

## Corrected result

An initial observer run was rejected because it mislabeled states that already
had a valid pair or local repair. The corrected observer records a fallback
only after both normal branches fail.

Through IEN 250000:

```text
Genuine fallback states:          1641
Expression completion after miss:    1
Maximum actions:                   474
Maximum candidates tested:          474
Blocked states:                      0
```

## Depth distribution

The fallback length varied substantially.

Common counts included:

```text
1 action
3 actions
5 actions
6 actions
9 actions
12 actions
15 actions
30 actions
42 actions
75 actions
```

Worst cases:

```text
IEN 160304: 474 candidates, dense advance 948, 86 primes admitted
IEN 247318: 332 candidates
IEN 164376: 289 candidates
IEN 192424: 281 candidates
IEN 210962: 276 candidates
```

There is no small fixed bound in the observed data.

## Expression recovery after fallback starts

Only one case completed by an expression output after the initial miss:

```text
IEN 6
```

Sequence:

```text
starting dense frontier: 1
insert 3
np1 + 2 becomes viable
pair: 3 + 3
```

For the remaining 1640 genuine fallback states, completion was not caused by
an expression output becoming valid.

## What actually completed fallback

Fallback completion came from:

```text
advancing the odd-candidate front
admitting state-prime values
forming a new pair from PD
```

or, occasionally, applying the local-repair branch after a new value entered
the state.

Therefore:

```text
expression policy handles preferred transitions
sequential dense-state advancement handles genuine missing-state cases
```

## Largest observed fallback

At IEN 160304:

```text
candidates tested: 474
odd numbers traversed: 948
primes admitted: 86
actions: 474
```

The result completed, but the expression did not remove the need to search
that interval.

## Proof boundary sharpened

The remaining universal claim is:

```text
For every state where no existing pair, local repair, or expression output
completes the IEN, sequential advancement reaches a completing pair in a
provably finite number of steps.
```

Experiment 27 shows:

- the claim is true for all genuine fallback states through 250000;
- the number of required steps is not visibly bounded by a small constant;
- the expression contributes almost nothing after a genuine miss.

## Important conclusion

The original expression is not the universal engine of completion in this
model.

It is a preferred transition policy that:

- sometimes completes IEN directly;
- often reduces work and PD size;
- fails to explain the genuine fallback intervals.

The finite completion mechanism is currently:

```text
dense prime-state advancement
```

To reach a proof, the fallback itself needs a theorem. It cannot be regarded as
an implementation detail.

## Does this invalidate the research path?

No.

It clarifies the role of each mechanism:

```text
expression:
    selects advantageous states and pairs

dense advancement:
    guarantees the tested synchronization
```

The next proof-oriented question is not which prediction to add.

It is:

```text
What mathematical statement proves that dense advancement must eventually
produce a complement for every even IEN?
```

That is essentially where the Goldbach difficulty reappears.

## Mathematical status

Experiment 27:

- found 1641 genuine fallback states;
- found no blocks through 250000;
- observed a maximum of 474 tested candidates;
- found no small fixed fallback bound;
- showed expression recovery after genuine miss is essentially absent.

It does not prove finite fallback for arbitrary IEN.

## Raw files

```text
experiment_27_fallback_trigger.py
test_experiment_27_fallback_trigger.py
experiment_results/experiment_27/27_fallback_triggers.csv
experiment_results/experiment_27/27_fallback_trigger_summary.txt
```
