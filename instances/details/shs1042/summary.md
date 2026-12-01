# shs1042

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 11070.7016616034
- Dual bound: 10905.7397762548
- Normalized gap: 0.0149007615227080483871055662804407046974781700
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 11070.7015802402
- Primal difference (baseline minus result): -0.0000813632
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 11218.5138
- Dual difference (result minus baseline): -312.7740237452

## Verification and qualifications

1.4901% local reproducible gap; article partition and truck-radius-2 neighborhoods closed; global optimum open

Historical COPT lower bound exceeds the archived feasible primal. Kept as a baseline inconsistency, not a valid superiority comparison.

**Source credit.** The reported strict primal repairs [the published MIPLIB solution](https://miplib.zib.de/instance_details_shs1042.html).

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 10,905.7397762548 (solver)
- Primal comparison: Above v36 primal
- Dual comparison: Historical bound exceeds feasible primal

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
