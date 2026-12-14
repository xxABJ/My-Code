# A1 Proof Skeleton for O4

## Purpose

Provide a theorem-first structure for:

```text
A1 + O1/O2/O3 => O4
```

with no new heuristic selector work.

## Objects

State:

```text
S = (IEN, PD, active_pair, dense_frontier, completed_pairs)
```

Target obligation:

```text
O4: For every valid S at even IEN, fallback terminates with a prime pair.
```

## A1 (weak local existence assumption)

Assume:

```text
For every fallback state S at even IEN, there exists an odd prime p
in the machine fallback scan interval [dense_frontier+2, IEN]
such that IEN-p is prime.
```

## Internal obligations used

O1:

```text
PD acceptance preserves machine primality validity.
```

O2:

```text
Historical completion is preserved by transitions.
```

O3:

```text
Expression/known-pair/local-repair transitions are safe when accepted.
```

## Implication skeleton

### Step 1: fallback scan fairness

Claim:

```text
Fallback eventually tests every odd candidate c in [dense_frontier+2, IEN]
in finite time and in nondecreasing order.
```

Reason:

```text
odd_candidate increases by 2 each scan action and scan halts only at pair
completion or candidate>Ien.
```

### Step 2: witness reachability under A1

Claim:

```text
By A1, there exists witness p in scan interval with prime complement IEN-p.
By Step 1, scan reaches p in finite actions.
```

### Step 3: pair recognition at witness

Claim:

```text
At or before reaching p, machine state can certify pair (p, IEN-p)
through known-pair/local-repair logic after required PD updates.
```

### Step 4: fallback termination

Conclusion:

```text
Fallback does not exhaust scan interval without pair completion.
Hence fallback terminates with a prime pair, proving O4 under A1.
```

## Exact missing sub-claims to discharge

M1. **Certification bridge**:

```text
If witness p and IEN-p are prime, machine acceptance/ordering guarantees
the pair becomes recognized before scan exhaustion.
```

M2. **State-valid interval semantics**:

```text
No transition side effect invalidates the interval used by A1 during fallback.
```

M3. **Equivalence boundary**:

```text
Determine whether A1 is strictly weaker than full Goldbach
or equivalent in this machine setting.
```

## Next theorem-only actions

1. Prove M1 formally from current transition definitions.
2. Prove M2 from fallback state update monotonicity.
3. Classify M3 (strictly weaker vs equivalent).

Current M1 draft and refined-assumption bridge:

```text
M1_CERTIFICATION_BRIDGE_DRAFT.md
```

If M3 collapses to equivalence and no new reduction is found, stop proof-track
expansion and keep computational packaging as primary output.
