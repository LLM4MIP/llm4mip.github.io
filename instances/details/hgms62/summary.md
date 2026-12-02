# hgms62

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -44837.2453466837391764121335059500411111111111
- Dual bound: -44844.32868377851
- Normalized gap: 0.000157953910843871576855185445003651287418227496
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -44837.24534313961
- Primal difference (baseline minus result): 0.00000354412917641213350595004111111111111111111111
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -46639.631
- Dual difference (result minus baseline): 1795.30231622149

## Verification and qualifications

Original strict rational witness, separately graded numerical and independent exact dual evidence, verified core final-result packages; full trial archives retained locally.

**Source credit.** The numerical primal polish starts from hydraulic feasibility repairs of [the published MIPLIB solution](https://miplib.zib.de/instance_details_hgms62.html).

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
