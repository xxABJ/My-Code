# Publishable Release Packet

## Primary submission order

1. `SUBMISSION_COPY_READY.md`
2. `PUBLISHABLE_ABSTRACT.md`
3. `PUBLISHABLE_EXECUTIVE_SUMMARY_ONE_PAGE.md`
4. `COMPUTATIONAL_RESULT_PACKAGE.md`
5. `PUBLISHABLE_RESULTS_TABLES.md`
6. `REPRODUCIBILITY_AUDIT_PATH_B.md`
7. `computational_claims.json`
8. `THEOREM_NUMERICAL_APPENDIX.md`

## Claim boundary statement (required)

Use this exact boundary language in any external submission:

```text
This is a finite computational verification package with conditional theorem
scaffolding. It is not an unconditional proof of Goldbach's conjecture.
```

## Verification checklist before sharing

1. All numeric claims map to listed experiment summary files.
2. `computational_claims.json` validates as JSON.
3. Reproducibility command block is present in `COMPUTATIONAL_RESULT_PACKAGE.md`.
4. No document claims universal Goldbach proof or unconditional O4 discharge.
