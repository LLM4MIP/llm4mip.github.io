# proteindesign121hz512p19

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 3382
- Dual bound: 3382
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 3382.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 3392
- Dual difference (result minus baseline): -10

## Verification and qualifications

Exact original-source audit, integer reparameterization, complete cutoff exclusion and full strict original witness

Historical COPT lower bound exceeds the archived feasible primal. Kept as a baseline inconsistency, not a valid superiority comparison.

- Primal validation: Exact rational original-MPS feasibility, zero residual
- Dual validation: See separately reported numerical and independent exact bounds
- Primal comparison: No difference above 1e-7
- Dual comparison: Historical bound exceeds feasible primal

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
