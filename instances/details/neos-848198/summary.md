# neos-848198

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 51797
- Dual bound: 49843
- Normalized gap: 0.0377241925208023630712203409463868563816437245
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 51797.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 50021.1801
- Dual difference (result minus baseline): -178.1801

## Verification and qualifications

Original strict rational witness, separately graded numerical and independent exact dual evidence, verified core final-result packages; full trial archives retained locally.

**Source credit.** The retained primal comes from a continuous-variable repair of [the published MIPLIB solution](https://miplib.zib.de/instance_details_neos-848198.html).

- Primal validation: Exact rational original-MPS feasibility, zero residual
- Dual validation: numerical_solver
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
