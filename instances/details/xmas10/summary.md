# xmas10

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -497
- Dual bound: -507
- Normalized gap: 0.0197238658777120315581854043392504930966469428
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -497.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -516.336258
- Dual difference (result minus baseline): 9.336258

## Verification and qualifications

See instance evidence and portable replay

The independently replayed exact forest-strip bound -507 improves the publicly reported family bound -511 by 4. The best completed solver-only numerical result remains -511. Model validity and fingerprint checks pass. Keep evidence grades separate.

- Primal validation: See original-decimal Fraction check in instance package
- Dual validation: Exact integer/rational certificate or complete DP replay
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
