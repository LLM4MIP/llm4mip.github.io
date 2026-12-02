# neos-1420790

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 3119.806001594
- Dual bound: 3067.067291069953
- Normalized gap: 0.0169044839637789184845905174666510402115254096
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 3119.805057682128
- Primal difference (baseline minus result): -0.000943911872
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 3003.05309
- Dual difference (result minus baseline): 64.014201069953

## Verification and qualifications

Original strict rational witness, separately graded numerical and independent exact dual evidence, verified core final-result packages; full trial archives retained locally.

**Source credit.** The retained primal is a continuous-variable repair of an integer pattern from [the published MIPLIB solution](https://miplib.zib.de/instance_details_neos-1420790.html).

- Primal validation: Exact rational original-MPS feasibility, zero residual
- Dual validation: numerical_solver
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
