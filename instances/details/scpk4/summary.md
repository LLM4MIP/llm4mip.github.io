# scpk4

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 318
- Dual bound: 283
- Normalized gap: 0.110062893081761006289308176100628930817610063
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 318.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 287.057116
- Dual difference (result minus baseline): -4.057116

## Verification and qualifications

Exact domination and independently replayed target-282 branch/dual certificate; global optimum open

**Source credit.** The primal value 318 comes from [the published MIPLIB solution](https://miplib.zib.de/instance_details_scpk4.html). LLM4MIP verified its feasibility and separately derived a lower bound.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 283 (strict)
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
