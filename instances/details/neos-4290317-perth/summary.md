# neos-4290317-perth

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 3017171.1907786024
- Dual bound: 3017171.1907786024
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 3017215.871431054
- Primal difference (baseline minus result): 44.6806524516
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 3017032.16
- Dual difference (result minus baseline): 139.0307786024

## Verification and qualifications

Solver numerical optimality, not exact arithmetic optimality



- Primal validation: See original-decimal Fraction check in instance package
- Dual validation: Numerical global bound with structural audits; no independent exact lower-bound certificate is claimed
- Primal comparison: Attributed improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
