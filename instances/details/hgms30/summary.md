# hgms30

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -44338.7448126592095856289605428148148148148148
- Dual bound: -44339.653641111276
- Normalized gap: 0.0000204969677801848653022668146582198545216028273
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -44338.74480308597
- Primal difference (baseline minus result): 0.00000957323958562896054281481481481481481481481481
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -46112.9057
- Dual difference (result minus baseline): 1773.252058888724

## Verification and qualifications

Original strict rational witness, separately graded numerical and independent exact dual evidence, verified core final-result packages; full trial archives retained locally.

**Source credit.** The numerical primal polish starts from hydraulic feasibility repairs of [the published MIPLIB solution](https://miplib.zib.de/instance_details_hgms30.html).

- Primal validation: Exact rational original-MPS feasibility, zero residual
- Dual validation: numerical_solver
- Primal comparison: No counted improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
