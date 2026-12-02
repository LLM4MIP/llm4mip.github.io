# neos-3615091-sutlej

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: -1048730.8
- Dual bound: -1048730.8
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -1048730.937912077
- Primal difference (baseline minus result): -0.137912077
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -1404604.89
- Dual difference (result minus baseline): 355874.09

## Verification and qualifications

Five substantive primal improvements and two optima. Sutlej strict optimum -1048730.8; numerical-tolerance incumbent separate. Vouga large-M tolerance artifact excluded.

Use strict original-model optimum -1048730.8. The catalogue display -1048730.9379120774 is a tolerance incumbent, retained separately.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: Accepted global solver or structural bound
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
