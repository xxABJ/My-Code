# Agent Synthesis: Expression Candidate vs. Proof Obstruction

## Why multiple agents were used

Two independent read-only agents examined Checkpoint 4.1.1:

1. **Expression agent:** derive a possible replacement for dense fallback.
2. **Proof agent:** formalize the missing universal claim.

Their conclusions agree at the central boundary.

## Expression candidate

Using:

```text
np1, np1 - 2, np1 + 2
np2, np2 - 2, np2 + 2
```

the proposed transition is:

```text
For each expression output P:
    require P to survive current PD
    require IEN - P to survive current PD
    select (P, IEN - P)
```

Properties:

```text
sum is preserved automatically
at most six candidates are tested
no accepted value bypasses PD certification
```

This is a valid bounded expression transition.

## Where the expression works

The expression provides:

- strict pair completions;
- historical `np1`, `np1 - 2`, `np2 - 2` alignments;
- reduced work in priority experiments;
- exactly one genuine post-miss recovery in Experiment 27 at IEN 6.

## Where the expression fails as a fallback replacement

Experiment 27 found:

```text
1641 genuine fallback states
1 later expression completion
1640 completed only through dense advancement or another state action
```

Concrete deep misses include:

```text
160304
164376
192424
210962
247318
```

The bounded six-output expression did not remove the need for fallback in
those states.

Therefore the candidate is:

```text
a valid preferred transition
but not a complete transition system
```

## Formal proof obstruction

For a valid evolved state:

```text
S = (IEN, PD, active_pair, dense_frontier, completed_pairs)
```

the desired invariant includes:

1. every accepted member of `PD` is prime;
2. every earlier even number has a recorded pair;
3. dense frontier semantics account for every tested smaller odd candidate.

The missing universal statement is:

```text
For every even IEN and valid state S,
finite dense advancement eventually yields
prime p and prime IEN-p.
```

The proof agent concluded:

- proving that universal fallback property implies the desired Goldbach
  pair-existence claim;
- assuming the Goldbach property plus the state invariant would allow the
  fallback scan to terminate.

Thus:

```text
fallback termination here is not a smaller technical theorem
it is essentially the central mathematical problem
```

## Comparison of conclusions

### Expression agent

```text
The six-output transition is deterministic and safe.
It is too sparse to replace fallback.
```

### Proof agent

```text
A universal fallback proof would already establish the missing pair
existence for all tested transitions.
```

### Combined conclusion

```text
The original expression is valuable as a policy.
The remaining universal completion step is not explained by the expression
alone.
```

## Recommended next action

Do not continue scale testing.

Choose between:

1. Find a genuinely new expression with a larger, provable completion
   structure.
2. Attempt a proof of prime-pair existence for the fallback interval.

The current six-output family should be preserved as Lemma/Policy Block:

```text
safe, bounded, non-regressive when applicable
```

It should no longer be tested as a complete fallback replacement unless its
candidate set is materially changed.

## State of the proof attempt

```text
Finite selector: verified
Preferred expression: identified
Local lemmas: supported
Complete expression fallback: not found
Universal termination: equivalent in substance to the missing theorem
Goldbach proof: not established
```
