# zeil

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 1081.3584999996644
- Dual bound: 833.8312541332446
- Normalized gap: 0.228903962808353215117760190851594101604648038
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 1081.358500000008
- Primal difference (baseline minus result): 3.436E-10
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 834.502247
- Dual difference (result minus baseline): -0.6709928667554

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; exact w projection with support cuts



- Primal validation: Historical evidence grade; see instance report
- Dual validation: general skill Gurobi
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
