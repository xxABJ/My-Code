# Research Checkpoint Index

## Purpose

Checkpoints preserve distinct research branches. A checkpoint is not a claim
that the branch is a proof; it is a named, reproducible return point.

## Naming scheme

```text
major.minor.branch
```

- **major**: distinct research direction
- **minor**: revision within that direction
- **branch**: preserved fork or alternative analysis path

## Checkpoint 1.1.1

**Name:** `prediction_mod6_path`

**Question:** Do future `np2` predictions or residuals have a modular-6
structure?

**File:** `CHECKPOINT_1.1.1_PREDICTION_MOD6_PATH.md`

**Frozen data:** `experiment_results/checkpoint_1.1.1_prediction_mod6_path/`

**Current status:** Preserved; not the active proof direction. The next-prime-gap
explanation was rejected, while a partial modular observation remains
available for later study.

## Checkpoint 2.1.1

**Name:** `lego_blocks_selector_path`

**Question:** Can local historical mechanisms be treated as Lego blocks with a
state-dependent selector that decides between frontier advance, current-pair
completion, repair, and future prediction?

**File:** `CHECKPOINT_2.1.1_LEGO_BLOCK_SELECTOR_PATH.md`

**Frozen data:** `experiment_results/checkpoint_2.1.1_lego_blocks_selector_path/`

**Current status:** Active conceptual checkpoint. The strong family extension
falsified the three specific small-partner equations as general frontier laws,
while preserving them as occasionally useful local blocks.

## Checkpoint 3.1.1

**Name:** `expression_alignment_lemmas`

**Question:** Are predictions safe or improved when they exactly match a
control-state expression output?

**File:** `CHECKPOINT_3.1.1_EXPRESSION_ALIGNMENT_LEMMAS.md`

**Frozen data:**
`experiment_results/checkpoint_3.1.1_expression_alignment_lemmas/`

**Current status:** Active lemma branch. Exact alignments with control `np1`,
`np1 - 2`, and `np2 - 2` produced 8 dominant and 2 equivalent cloned
transitions, with no control-dominant cases.

## Checkpoint 4.1.1

**Name:** `proof_gap_boundary`

**Question:** What universal transition or termination claim is still missing
after the expression-policy experiments?

**File:** `CHECKPOINT_4.1.1_PROOF_GAP_BOUNDARY.md`

**Frozen data:**
`experiment_results/checkpoint_4.1.1_proof_gap_boundary/`

**Current status:** The expression works as a preferred transition, but genuine
fallback still requires an unproved termination/pair-existence claim.

## Checkpoint 5.1.1

**Name:** `frontier_projection_block`

**Question:** Can a frontier-anchored square-root expression directly replace
part of genuine fallback?

**File:** `CHECKPOINT_5.1.1_FRONTIER_PROJECTION_BLOCK.md`

**Frozen data:**
`experiment_results/checkpoint_5.1.1_frontier_projection/`

**Current status:** The six-point projection is a real selector block. It solved
373 transitions, saved 425 actions, and removed 87 fallback entries through
IEN 250000, but 1680 genuine fallbacks remained.

## Checkpoint 5.2.1

**Name:** `projection_analysis_closed`

**Question:** Can directness, residues, or neighboring prime gaps explain when
the square-root projection succeeds?

**File:** `CHECKPOINT_5.2.1_PROJECTION_ANALYSIS_CLOSED.md`

**Frozen data:**
`experiment_results/checkpoint_5.2.1_projection_analysis_closed/`

**Current status:** The six-point block is preserved. Directness, small-prime
admissibility, and prime-gap shape did not yield a sufficient availability
condition.

## Checkpoint 6.1.1

**Name:** `fallback_termination_formalization`

**Question:** Can we encode and machine-check the exact fallback-termination
claim on genuine fallback states?

**File:** `CHECKPOINT_6.1.1_FALLBACK_TERMINATION_FORMALIZATION.md`

**Frozen data:**
`experiment_results/checkpoint_6.1.1_fallback_termination_formalization/`

**Current status:** Formalized. Experiment 37 provides machine-checkable
fallback-state records and explicit counterexample rows for the claim boundary.

## Resume rules

1. Do not overwrite a checkpoint directory.
2. Continue a revised checkpoint under a higher minor number.
3. Fork an alternative explanation by increasing the final branch number.
4. Reference the checkpoint ID in new experiment reports.
5. Keep raw data, summaries, and reproduction commands in the same checkpoint
   directory.

Example:

```text
2.1.1 -> original Lego-block selector hypothesis
2.2.1 -> revised selector after a successful experiment
2.1.2 -> alternate selector model preserving 2.1.1
3.1.1 -> expression-alignment local lemmas
4.1.1 -> exact proof-gap boundary
5.1.1 -> frontier square-root projection block
5.2.1 -> projection analysis closed
6.1.1 -> fallback termination formalization
```

The earlier unversioned checkpoint was removed after its four frozen data files
were verified byte-for-byte against Checkpoint 1.1.1.
