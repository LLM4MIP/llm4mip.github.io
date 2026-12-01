# snp-10-052-052

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 6059234264.4986582121085450028589365556815
- Dual bound: 6055563163.869654
- Normalized gap: 0.000605868739968244060929739506540016387342879687
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 6059860690.259938
- Primal difference (baseline minus result): 626425.7612797878914549971410634443185
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 6011665050
- Dual difference (result minus baseline): 43898113.869654

## Verification and qualifications

Concurrent primal/dual, up to 8 cores per role, 2-2.5 hours; latest public seed also improved; no optimality proof



- Primal validation: Historical evidence grade; see instance report
- Dual validation: Numerical global solver bound on source-audited formulations
- Primal comparison: Attributed improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
