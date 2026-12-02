# neos-5041822-cockle

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 5724245.653988138
- Dual bound: 5701917.817099073
- Normalized gap: 0.00390057279835797707268244402357302451838619559
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 5724245.704467608
- Primal difference (baseline minus result): 0.05047947
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 5697141.9
- Dual difference (result minus baseline): 4775.917099073

## Verification and qualifications

Five substantive primal improvements and two optima. Sutlej strict optimum -1048730.8; numerical-tolerance incumbent separate. Vouga large-M tolerance artifact excluded.

Numerical difference shown, but frozen project attribution is not upgraded by this arithmetic audit.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: Accepted global solver or structural bound
- Primal comparison: Numerically better; not project-attributed
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
