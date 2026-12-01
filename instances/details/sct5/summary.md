# sct5

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -228.12919207179488
- Dual bound: -228.1478805738048
- Normalized gap: 0.0000819139847493536313539012040423123387985975451
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -228.1291920717949
- Primal difference (baseline minus result): -2E-14
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -228.154186
- Dual difference (result minus baseline): 0.0063054261952

## Verification and qualifications

Numerical optimality accepted; experiment baseline and frozen v36 compared separately.



- Primal validation: Historical evidence grade; see instance report
- Dual validation: Validated global bound from solver or structural relaxation
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
