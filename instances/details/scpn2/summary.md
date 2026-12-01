# scpn2

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 485
- Dual bound: 352
- Normalized gap: 0.274226804123711340206185567010309278350515464
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 485.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 350.409358
- Dual difference (result minus baseline): 1.590642

## Verification and qualifications

Completed full-original COPT lower bound 351.0207653022212 gives 352 on the exact integer objective lattice. A separate complete-source rational price certificate proves 351 exactly. Restricted covering/repair masters do not give global bounds. Original validated primal remains 485.



- Primal validation: Historical evidence grade; see instance report
- Dual validation: numerical_global_with_exact_source_audit
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
