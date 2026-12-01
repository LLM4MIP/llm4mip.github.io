# minutedispatchstrategy

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 3109.9034777596576
- Dual bound: 3109.9034777596576
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 3109.903477759654
- Primal difference (baseline minus result): -3.6E-12
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 3109.78686
- Dual difference (result minus baseline): 0.1166177596576

## Verification and qualifications

Repository computational closure; official page still `open`; strict primal audit, not yet incorporated into or confirmed by MIPLIB, and no portable exact lower-bound certificate



- Primal validation: Historical evidence grade; see instance report
- Dual validation: 3,109.9034777596576 (Gurobi)
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
