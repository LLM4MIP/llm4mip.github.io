# pb-gfrd-pnc

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 8844
- Dual bound: 8566
- Normalized gap: 0.0314337403889642695612844866576209859791949344
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 8844.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 8521.83408
- Dual difference (result minus baseline): 44.16592

## Verification and qualifications

Exact identical-column quotient removes 9,944 variables; 3.1434% numerical gap; global optimum open



- Primal validation: Historical evidence grade; see instance report
- Dual validation: 8,566 (solver)
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
