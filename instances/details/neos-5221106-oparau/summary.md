# neos-5221106-oparau

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 52.07
- Dual bound: 42.54
- Normalized gap: 0.183022853850585749951987708853466487420779720
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 52.66999999999962
- Primal difference (baseline minus result): 0.59999999999962
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 0
- Dual difference (result minus baseline): 42.54

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; incumbent-capped exact mode-4 projection plus exact route exchange and assignment-radius search



- Primal validation: Historical evidence grade; see instance report
- Dual validation: general skill Gurobi
- Primal comparison: Attributed improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
