# gsvm2rl12

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 21.903856358719684055196879295780590021238
- Dual bound: 12.099305681214467
- Normalized gap: 0.447617557243619038730297278626027774204410194
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 21.90385635871968
- Primal difference (baseline minus result): -4.055196879295780590021238E-15
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 3.11194162
- Dual difference (result minus baseline): 8.987364061214467

## Verification and qualifications

Original strict rational witness, separately graded numerical and independent exact dual evidence, verified core final-result packages; full trial archives retained locally.

**Source credit.** The retained primal value comes from LLM4MIP’s exact repair of [Mars Davletshin, MIPLIB solution 2](https://miplib.zib.de/downloads/solutions/gsvm2rl12/2/gsvm2rl12.sol.gz).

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
