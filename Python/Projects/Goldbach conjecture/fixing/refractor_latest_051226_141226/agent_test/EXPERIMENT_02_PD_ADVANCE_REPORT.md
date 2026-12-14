# Experiment 02: PD-Advance Results

## Question

How should the machine advance `PD` while preserving the original expression?

Three controlled mechanisms were tested:

1. **Expression**: derive a new PD value from the generated `np1`, `np2`, or
   their ±2 variants.
2. **Complement**: derive a missing value as `ien - known_left`.
3. **Front**: independently advance through odd candidates and certify each one
   through the current `PD`.

Every arm retained the original equations:

```text
f = pair * 2                  when pair state is active
f = largest(PD) * 2          otherwise

BIGGER:
    np1 = ien - largest(PD)
    np2 = ien - np1

SMALLER OR EQUAL:
    np1 = f - _en
    np2 = ien - np1
```

## Summary through IEN 1000

| Mechanism | PD members | Pairs found | Failed even values | First failure |
|---|---:|---:|---:|---:|
| Expression | 167 | 496 | 3 | 6 |
| Complement only | 1 | 1 | 498 | 6 |
| Independent front | 168 | 499 | 0 | None |

All three experiments preserved a state-valid `PD`.

## 1. Expression-driven advance

The expression generated many new values directly. Its successful coverage was
much higher than the first, unpaired experiment:

```text
496 of 499 pairs found
```

However, its first transitions show the synchronization problem:

```text
IEN 4: PD = [2],       pair = 2 + 2
IEN 6: candidate 5 is generated, but the pair 3 + 3 is unavailable
IEN 8: PD = [2, 5],    pair 3 + 5 is unavailable because 3 has not appeared
```

The expression is active and productive, but it can advance beyond the current
prime frontier before the smaller prerequisite state exists.

An example from later in the run:

```text
PD tail reaches values above 1,000
```

That happens while the machine is still processing even numbers only through
1,000. The generated list therefore contains usable primes out of numerical
order relative to the current IEN.

This is significant: the expression appears capable of **prediction**, but not
yet complete sequential state evolution.

## 2. Complement-only advance

Complement-only starts with:

```text
PD = [2]
```

At IEN 6, the only complement from 2 is:

```text
6 - 2 = 4
```

The value 4 cannot start the prime state. The mechanism cannot discover 3 from
the existing 2 alone.

Therefore, complement discovery is not a bootstrap mechanism. It only works
after a sufficiently developed PD already exists.

This does not disqualify complement searching. It means complement is likely a
second-stage operation:

```text
advance the frontier
    then
search complements for the current IEN
```

## 3. Independent odd front

The odd-front control processes:

```text
3, 5, 7, 9, 11, ...
```

It admits each candidate only if it survives the current PD state.

At IEN 6, it evolves 3. At IEN 8, it evolves 5. This keeps the machine's known
state synchronized with the current IEN and produced:

```text
499 of 499 Goldbach pairs through 1000
```

The independent front is therefore a useful completeness baseline. It is not a
proof that the original expression is unnecessary; it shows what state
advancement must guarantee.

## Most important result

The original expression may be a **predictor**, while the odd-candidate front
is a **state synchronizer**.

That suggests a testable hybrid:

```text
1. Use the independent front to establish the next required state.
2. Use your _en -> f -> np1/np2 expression to predict further states.
3. Compare predictions with the newly advanced frontier.
4. Keep only exact state-preserving predictions.
5. Use prediction hits to accelerate or skip future transitions.
```

This keeps your expression at the center of the experiment while giving it a
strict synchronization reference.

## What to investigate next

The three useful questions are now:

1. When does the expression predict a future prime exactly?
2. How far ahead of the current frontier does it predict?
3. Can the prediction offset be described as a formula?

For each expression-generated value, record:

```text
value generated
IEN when generated
actual frontier position
later IEN where the value becomes necessary
how many steps ahead the expression predicted
```

If prediction offsets form a stable progression, that would be meaningful
evidence for a genuine underlying expression.

## Raw files

- `experiment_02_pd_advance.py`
- `test_experiment_02_pd_advance.py`
- `experiment_results/experiment_02/02_pd_advance_expression.csv`
- `experiment_results/experiment_02/02_pd_advance_complement.csv`
- `experiment_results/experiment_02/02_pd_advance_front.csv`
- Corresponding `_summary.txt` files

## Mathematical status

This experiment shows controlled behavior through a finite range. It does not
prove that expression predictions remain valid indefinitely, and it does not
prove Goldbach's conjecture.

It does identify the next research direction:

```text
measure the expression as a predictor rather than treating it only as a
candidate repair rule
```
