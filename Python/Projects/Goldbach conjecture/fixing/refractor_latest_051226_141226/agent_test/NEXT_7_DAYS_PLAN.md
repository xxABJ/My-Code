# Next 7 Days Plan (Proof Path + Publishable Path)

## Current status snapshot

From `GO_NO_GO_THEOREM_VERDICT.md`:

```text
V1: partial
V2: open
V3: partial
```

So:

```text
NO-GO for unconditional proof claim right now
GO for conditional-theorem documentation and publishable computational package
```

---

## Path A (hard proof attempt) — scoped continuation only

### Day 1

1. Freeze theorem assumptions used in:
   - `AW_MINIMAL_VIABILITY_CHECK.md`
   - `V1_SUFFICIENCY_DERIVATION_DRAFT.md`
   - `DQ2U_L0_WEAKER_VARIANT.md`
2. Produce one dependency graph:

```text
Aw, DQ2u-L0, T, O1/O2/O3 -> O4
```

### Day 2

1. Attempt strict discharge of DQ2 universal part:
   - convert `DQ2u-L0` into theorem-ready lemma form;
   - mark each inference as proved/assumed/open.

### Day 3

1. Run V2 strict-weakness follow-up:
   - either identify weaker external theorem candidate `E`,
   - or formally conclude no strict separation found.

### Day 4

1. Run V3 non-circularity follow-up:
   - verify no step depends on O4-equivalent claims.

### Day 5

1. Recompute verdict:
   - if V1/V2/V3 all pass -> continue proof drafting;
   - else stop proof-track expansion.

### Day 6

1. Write one consolidated theorem-track update:
   - exact passes/fails,
   - exact unresolved claim.

### Day 7

1. Decision day:
   - **GO proof** only if all three viability gates pass;
   - otherwise pivot fully to publishable package.

---

## Path B (publishable package) — recommended now

### Day 1 — Package structure freeze

Create final package sections:

1. Problem statement and scope
2. Machine definition
3. Experimental protocol
4. Results
5. Limitations / non-claims
6. Reproducibility appendix

Primary files already available:

- `COMPUTATIONAL_RESULT_PACKAGE.md`
- `computational_claims.json`
- `THEOREM_NUMERICAL_APPENDIX.md`
- `PROOF_GAP_EXECUTIVE_SUMMARY.md`

### Day 2 — Results integrity pass

Verify every claimed number maps to a concrete source file:

- experiment 17 summary
- experiment 26 summary
- experiment 31 summary
- experiment 37 summary
- experiment 38 summary
- experiment 39 summary

### Day 3 — Narrative tightening

Prepare one concise publishable narrative:

1. What was tested
2. What succeeded computationally
3. What remains unproved mathematically
4. Why this is still useful

### Day 4 — Figure/table extraction

Build publication-ready tables from CSVs:

1. completion and blocked-state table
2. action-reduction table
3. fallback profile table
4. theorem-gap checklist table (DQ1–DQ4 status)

### Day 5 — Reproducibility drill

From a clean run sequence, execute:

```text
python experiment_17_million_scale.py
python experiment_26_expression_priority.py
python experiment_31_projection_selector.py
python experiment_37_fallback_termination_claim.py
python experiment_38_cq1_certification_latency.py
python experiment_39_cq1_quantifier_stress.py
```

Confirm package claims match regenerated summaries.

### Day 6 — Final claim-boundary audit

Run a strict wording check:

Must contain:

```text
finite computational verification
conditional theorem scaffolding
not a proof of Goldbach
```

Must avoid:

```text
proved Goldbach
unconditional theorem
universal completion proven
```

### Day 7 — Publishable bundle handoff

Deliver final bundle:

1. `COMPUTATIONAL_RESULT_PACKAGE.md` (finalized)
2. `computational_claims.json`
3. `THEOREM_NUMERICAL_APPENDIX.md`
4. one short abstract + one-page executive summary
5. reproduction command block

---

## Don’t-forget checklist (critical)

1. Keep theorem claims and computational claims separated.
2. Every numeric claim must cite exact summary/CSV source.
3. No new heuristic selectors unless explicitly starting a new branch.
4. Preserve current NO-GO verdict unless V1/V2/V3 objectively flip.
5. Keep wording exact: **strong evidence, not proof**.

---

## Recommended immediate next action

Given current gate status, start with **Path B Day 1–Day 3** now and keep
Path A as a bounded side track until/unless a strict-weakness breakthrough is
found.
