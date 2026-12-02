# supportcase41

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 32.0007683248472060879745287082085960948652024
- Dual bound: 31.81114546990636
- Normalized gap: 0.00592557194302151116531641394493574633807409953
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 32.00076832127569
- Primal difference (baseline minus result): -3.57151608797452870820859609486520236249703127E-9
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 28
- Dual difference (result minus baseline): 3.81114546990636

## Verification and qualifications

Original strict rational witness, separately graded numerical and independent exact dual evidence, verified core final-result packages; full trial archives retained locally.

**Source credit.** The retained primal comes from a strict repair of [the published MIPLIB solution](https://miplib.zib.de/instance_details_supportcase41.html).

- Primal validation: Exact rational original-MPS feasibility, zero residual
- Dual validation: numerical_solver
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
