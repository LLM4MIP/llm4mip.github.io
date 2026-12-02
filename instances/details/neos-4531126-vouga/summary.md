# neos-4531126-vouga

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 525030.8846193
- Dual bound: 524657.381878
- Normalized gap: 0.000711391943296491810787425262357228370249869854
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 13216.63396836053
- Primal difference (baseline minus result): -511814.25065093947
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 412238.281
- Dual difference (result minus baseline): 112419.100878

## Verification and qualifications

Five substantive primal improvements and two optima. Sutlej strict optimum -1048730.8; numerical-tolerance incumbent separate. Vouga large-M tolerance artifact excluded.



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
