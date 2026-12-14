# V2 Strict-Weakness Attempt

## Goal

Test whether current bridge assumptions (`Aw`, `DQ2u-L0`) are strictly weaker
than O4-level burden, or effectively equivalent in strength.

## Target statement

Need to establish at least one of:

1. `Aw` is implied by a theorem strictly weaker than O4/Goldbach-strength; or
2. `DQ2u-L0` is implied by a theorem strictly weaker than O4/Goldbach-strength; or
3. formal separation evidence that O4-strength assumptions are not required.

## Attempted separation strategy

### Strategy S-A (model-theoretic style)

Seek a hypothetical class where:

```text
Aw (or DQ2u-L0) holds
but
full O4-level burden does not hold.
```

Current status:

```text
No formal construction produced.
```

### Strategy S-B (theorem implication style)

Seek an external theorem `E` with:

```text
E => Aw
E not equivalent to full Goldbach-strength pair-existence.
```

Current status:

```text
No such E has been identified in this work so far.
```

### Strategy S-C (internal reduction style)

Try to derive:

```text
O1/O2/O3 + T => Aw
```

without adding pair-existence burden.

Current status:

```text
Not achieved; witness-pair existence remains external.
```

## Best current reading

```text
Strict weakness is unproved.
```

At present, `Aw` and `DQ2u-L0` remain useful structural assumptions for
conditional proofs, but there is no formal evidence yet that they reduce the
core number-theory burden below O4/Goldbach-level strength.

## V2 verdict

```text
V2 = open (no strict-weakness discharge)
```

## What would flip V2 to pass

Need one concrete success:

1. a proven theorem `E` with `E => Aw` (or `E => DQ2u-L0`) and `E` shown
   strictly weaker than O4 burden; or
2. a formal separation construction showing assumption-holding states where
   O4-level burden fails.
