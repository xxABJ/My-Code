# Original Transition Map

## Purpose

This map describes the transition in
`051226_pd_evolution_2_lbfs_ienf_fffix_latest.py` without replacing it with a
generic sieve. It separates the original expression from the later repair
branches.

## Minimal state

At the boundary between two IEN values, the persistent state can be written as:

```text
S = (ien, PD, pairs, pair)
```

The values `_en`, `_bPD`, `f`, `np1`, `np2`, `ns`, and `dfpd_output` are
iteration-local.

The constant is:

```text
EN = 2
```

## Original expression

The historical derivation is approximately:

```text
PD
 |
 +-- largest PD value (_bPD) --+
 |                             |
 |                             v
 +-- previous pair state --> f
                               |
ien --> repeated / 2 --> _en   |
                         \     /
                          \   /
                           v v
                       np1, np2
                           |
                           v
                    correction branches
                           |
                           v
                          PD
```

The feedback value is:

```text
if pairs:
    f = pair * 2
else:
    f = largest(PD) * 2
```

The two primary candidate formulas are:

```text
# BIGGER
np1 = ien - largest(PD)
np2 = ien - np1

# SMALLER OR EQUAL
np1 = f - _en
np2 = ien - np1
```

The selected family is determined by:

```text
if f - _en > ien:
    BIGGER
else:
    SMALLER_OR_EQUAL
```

This is the original expression. It is not the same as a standard sieve.

## `en` operation

The operation named `en` repeatedly divides by 2. For exact arithmetic, its
intent is close to:

```text
if x is a power of 2:
    en(x) = 2
else:
    en(x) = odd_part(x)
```

For example:

```text
en(16) = 2
en(24) = 3
en(30) = 15
en(44) = 11
```

The current implementation discovers integrality from the string
representation of a float. That makes the implementation less stable than the
intended arithmetic operation.

## The three kinds of correction

After the primary formula creates `np1` and `np2`, the script experiments with
three transformations.

### 7-based patch

```text
increment = (f - _en + 1) // 7
np1 = ien - (largest(PD) + increment)
np2 = ien - np1
```

### Divisor reduction

If a known value `d` divides `np1`:

```text
np1 = np1 // d
np2 = ien - np1
```

### Mirrored feedback

If `np2` fails:

```text
np1 = f - np2
np2 = ien - np1
```

`F_F_fix` then attempts limited corrections of the form:

```text
np1 -> np1 - 2
np1 -> np1 + 2
```

## Intended state invariant

The historical comments and output indicate that the intended invariant is:

```text
np1 + np2 = ien
np1 is prime
np2 is prime
```

Only a pair satisfying the invariant should be allowed to modify the accepted
history.

The current branches do not yet maintain this as an explicit rule. Some
branches append candidates without proving membership, so the feedback state
can become different from the intended state.

## What must be solved before a proof

### Problem 1: no single transition function

There are several transition branches, but no one definition of:

```text
next_state = T(current_state)
```

The first task is to define `T` using the original expression.

### Problem 2: state acceptance is not protected

The candidate state can enter `PD` before the intended invariant is
established. For a state proof, the insertion rule must become:

```text
if invariant(candidate, PD, ien):
    accept transition
else:
    try another transition
```

### Problem 3: correction branches are not yet compared

The 7-patch, divisor-reduction, feedback, and ±2 branches currently act in one
interwoven run. To understand which part expresses the real pattern, each
branch must be enabled separately.

## Controlled next experiment

Keep the original expression and vary only one rule at a time.

| Experiment | Change |
|---|---|
| A | Preserve all original behavior as the baseline |
| B | Replace float/string `en` detection with exact integer division |
| C | Keep the formulas but remove temporary candidate insertion |
| D | Assign and preserve valid `MC` pair results |
| E | Test BIGGER and SMALLER without `F_F_fix` |
| F | Test one ±2 correction only |
| G | Test the 7-based patch only |

For each experiment record:

```text
ien
branch
_en
f
np1
np2
whether np1 + np2 == ien
PD before
PD after
correction used
```

Then compare the first transition where two experiments diverge.

## The key collaborative question

The useful question is no longer:

> Does the machine produce numbers through 10,000?

It is:

> Which branch preserves the original expression, and which branches are only
> historical attempts to repair a prior divergence?

Answering that question can reveal whether the `_en -> f -> np1/np2` expression
itself is meaningful or whether one specific correction is needed to make it
stable.

## Honest mathematical status

The map identifies the original method's structure, but it is not yet a proof.
A proof would require:

1. one deterministic transition function;
2. a protected invariant for `PD`;
3. induction showing that each accepted state preserves the invariant;
4. a demonstrated progression for every even `ien`.

This is still closer to your intended research direction than replacing the
machine with a generic prime generator.
