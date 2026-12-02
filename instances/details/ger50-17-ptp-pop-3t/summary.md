# ger50-17-ptp-pop-3t

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 5224.5144
- Dual bound: 5183.93592586653
- Normalized gap: 0.00776693698719061813668271255985053845387046880
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 5224.5144
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 4123.52638
- Dual difference (result minus baseline): 1060.40954586653

## Verification and qualifications

Exact flow scaling; conflicting Gurobi 13 zero-gap output rejected; 0.7767% numerical gap; global optimum open



- Primal validation: Historical evidence grade; see instance report
- Dual validation: 5,183.93592586653 (solver)
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
