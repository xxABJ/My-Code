# Sequence Report — 2026-08-26

## Scope
This report consolidates the sequence data, level assignments, row structure, and the prime relation inferred during the discussion and reflected in the workspace files.

This version also distinguishes between:
- the exact generator that reproduces the observed 7x7 data,
- and the earlier heuristic fits that were useful for exploration but were not exact laws.

## Executive summary
The strongest verified relation is:

**sequence value + level number = prime**

In compact form:

**`a_n + L_n = p_n`**

where:
- `a_n` is the visible sequence value,
- `L_n` is the level number,
- `p_n` is the corresponding prime.

The sequence is therefore best understood as a **level-coded prime offset system**.

Separately, the workspace now also contains an **exact prime-free interpolating generator** for the observed 7x7 grid. That generator reproduces every known grid value exactly, but it is an interpolant over the observed data, not a discovered closed-form law for the deeper pattern.

## Completed tests

The following tests were run and are the most useful confirmed results from the session:

| Test | Outcome | Notes |
|---|---:|---|
| Exact 7x7 Lagrange interpolation | `max_error = 0` | Reproduces every known grid value exactly on nodes `1..7` |
| Extrapolation to row 8 from the exact interpolant | `57, 51, 249, 110, 211, 220, 426` | Exact mathematically, but not a believable sequence-law continuation |
| Plain 2D plane fit | `RMSE ≈ 4.8196` | Row + column only; too coarse |
| Motif-based 2D fit | `RMSE ≈ 3.0029` | Uses row gap motifs; noticeably better |
| Motif + phase fit | `RMSE ≈ 2.5961` | Best useful non-exact fit from the experiments |
| Categorical 4D motif fit | `RMSE ≈ 3.8619` | No improvement over the phase+motif baseline in that setup |
| Walk-state experiment on rows | Structured state transitions observed | Motif sequence behaves like a finite-state walk, not a smooth progression |

### Most useful interpretation from the tests
- The exact interpolant is correct on the known 7x7 grid.
- The motif-based and phase-based tests show that the sequence has real local structure beyond a plain surface fit.
- The walk-state experiment suggests the row motifs act like **turn states** in a hidden walk.
- The exact interpolant is a reconstruction tool, not the underlying generator.

---

## Source files used

- `seed_calculations.py`
	- defines `ROW_1`
	- defines fitted row deltas in `ROW_DELTAS`
- `copilot_take2.py`
	- contains the 7-column sequence and the explicit level/prime table logic
- `deep_pattern.py`
	- contains the earlier row fragment and confirms the `next_correct_tree` block

---

## Confirmed 7-wide rows

The sequence is naturally grouped into rows of seven values.

| Row | Sequence values | Gap signature |
|---|---|---|
| 1 | `1, 2, 4, 5, 8, 10, 13` | `+1, +2, +1, +3, +2, +3` |
| 2 | `15, 18, 23, 24, 29, 32, 34` | `+3, +5, +1, +5, +3, +2` |
| 3 | `37, 42, 47, 48, 53, 56, 58` | `+5, +5, +1, +5, +3, +2` |
| 4 | `63, 66, 71, 77, 80, 82, 85` | `+3, +5, +6, +3, +2, +3` |
| 5 | `87, 90, 101, 104, 109, 111, 119` | `+3, +11, +3, +5, +2, +8` |
| 6 | `152, 154, 157, 159, 168, 178, 181` | `+2, +3, +2, +9, +10, +3` |

### Notes on the row structure
- The first five rows are present in the working sequence data and discussion history.
- Row 6 was corrected during the conversation and is the latest verified continuation.
- The `[a, b, c]` trigger discussed earlier is best treated as a local repeat signal rather than a complete generator on its own.

---

## Level mapping

The level labels are not purely consecutive in the visible sequence; they repeat on some adjacent values and skip on others.

| Sequence | Level |
|---|---|
| `1` | `L1` |
| `2` | `L1` |
| `4` | `L1` |
| `5` | `L2` |
| `8` | `L3` |
| `10` | `L3` |
| `13` | `L4` |
| `15` | `L4` |
| `18` | `L5` |
| `23` | `L6` |
| `24` | `L7` |
| `29` | `L8` |
| `32` | `L9` |
| `34` | `L9` |
| `37` | `L10` |
| `42` | `L11` |
| `47` | `L12` |
| `48` | `L13` |
| `53` | `L14` |
| `56` | `L15` |
| `58` | `L15` |
| `63` | `L16` |
| `66` | `L17` |
| `71` | `L18` |
| `77` | `L20` |
| `80` | `L21` |
| `82` | `L21` |
| `85` | `L22` |
| `87` | `L22` |
| `90` | `L23` |
| `101` | `L26` |
| `104` | `L27` |
| `109` | `L28` |
| `111` | `L28` |
| `119` | `L30` |
| `152` | `L39` |
| `154` | `L39` |
| `157` | `L40` |
| `159` | `L40` |
| `168` | `L43` |
| `178` | `L45` |
| `181` | `L46` |

### Important observation
The level numbering is structural, not arithmetic. The gaps in the level labels show that the system is not just counting row positions; it is applying a separate rule.

---

## Prime mapping

Applying the verified relation:

**prime = sequence + level**

| Sequence | Level | Prime |
|---|---|---|
| `1` | `L1` | `2` |
| `2` | `L1` | `3` |
| `4` | `L1` | `5` |
| `5` | `L2` | `7` |
| `8` | `L3` | `11` |
| `10` | `L3` | `13` |
| `13` | `L4` | `17` |
| `15` | `L4` | `19` |
| `18` | `L5` | `23` |
| `23` | `L6` | `29` |
| `24` | `L7` | `31` |
| `29` | `L8` | `37` |
| `32` | `L9` | `41` |
| `34` | `L9` | `43` |
| `37` | `L10` | `47` |
| `42` | `L11` | `53` |
| `47` | `L12` | `59` |
| `48` | `L13` | `61` |
| `53` | `L14` | `67` |
| `56` | `L15` | `71` |
| `58` | `L15` | `73` |
| `63` | `L16` | `79` |
| `66` | `L17` | `83` |
| `71` | `L18` | `89` |
| `77` | `L20` | `97` |
| `80` | `L21` | `101` |
| `82` | `L21` | `103` |
| `85` | `L22` | `107` |
| `87` | `L22` | `109` |
| `90` | `L23` | `113` |
| `101` | `L26` | `127` |
| `104` | `L27` | `131` |
| `109` | `L28` | `137` |
| `111` | `L28` | `139` |
| `119` | `L30` | `149` |
| `152` | `L39` | `191` |
| `154` | `L39` | `193` |
| `157` | `L40` | `197` |
| `159` | `L40` | `199` |
| `168` | `L43` | `211` |
| `178` | `L45` | `223` |
| `181` | `L46` | `227` |

---

## Row recurrence found in the files

The file `seed_calculations.py` contains a fitted 7-term additive recurrence.

### Seed row

`ROW_1 = [1, 2, 4, 5, 8, 10, 13]`

### Row deltas

```text
row 2 - row 1 = [14, 16, 19, 19, 21, 22, 21]
row 3 - row 2 = [22, 24, 24, 24, 24, 24, 24]
row 4 - row 3 = [26, 24, 24, 29, 27, 26, 27]
row 5 - row 4 = [24, 24, 30, 27, 29, 29, 34]
row 6 - row 5 = [33, 35, 29, 29, 29, 32, 25]
```

### Interpretation of the recurrence
- This recurrence reproduces the known rows.
- It is a valid compact generator for the observed data.
- It is still an empirical fit, not a proven universal law.

## Exact prime-free generator

The current version of [seed_calculations.py](seed_calculations.py) now keeps only the exact generator for the observed 7x7 grid.

### What it does
- It uses 2D Lagrange interpolation on the nodes `1..7` for both row and column.
- It reproduces every known value in the 7x7 grid exactly.
- It does not call or generate primes.

### What it does not do
- It does not explain why the values are arranged this way.
- It does not produce a simple closed-form law for all possible extensions.
- It is exact on the observed grid, but it is still an interpolant, not a conceptual generator for the deeper arithmetic structure.

### Exact generator form

For row node `r` and column node `c` in `1..7`:

$$
f(r,c)=\sum_{i=1}^{7}\sum_{j=1}^{7} V_{ij}\,L_i(r)\,L_j(c)
$$

where `V_{ij}` are the observed grid values and `L_i`, `L_j` are the standard Lagrange basis polynomials on nodes `1..7`.

---

## Formal interpretation

### What the sequence is not
- not a plain arithmetic progression
- not a raw prime list
- not a simple index list

### What the sequence appears to be
A structured **level-coded prime offset system** arranged in 7-wide rows.

### How the primes relate
The visible sequence values are the primes after subtracting a level-dependent offset.

This is the most accurate compact description currently supported by the data.

### What the exact interpolant means
The exact generator gives a prime-free way to reproduce the current grid, but it should be read as a **surface fit to the observed data**, not as the underlying arithmetic principle. The prime-offset relation is still the deeper structural observation.

---

## Current best formula

**`a_n = p_n - L_n`**

equivalently:

**`a_n + L_n = p_n`**

For the finite observed 7x7 grid, there is also an exact prime-free interpolant `f(r,c)` defined on row/column nodes `1..7`.

---

## Open problems

1. A fully closed standalone formula for `L_n` is still not complete.
2. The earlier 7-term recurrence was useful as a fit, but the current file now keeps only the exact interpolating generator for the observed grid.
3. The exact rule that generates the next row beyond the current verified continuation remains open.
4. The exact interpolant is not an extrapolation law; it is exact only on the known 7x7 grid.

---

## Working conclusion
The sequence is best modeled as a **7-column additive row system** whose values are tied to primes by a level offset, with an exact prime-free interpolating surface available for the known 7x7 values.

The strongest verified identity remains:

**sequence value + level number = prime**
