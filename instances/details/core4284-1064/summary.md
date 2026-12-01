# core4284-1064

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 1062
- Dual bound: 1055
- Normalized gap: 0.00659133709981167608286252354048964218455743879
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 1062.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 1055.87389
- Dual difference (result minus baseline): -0.87389

## Verification and qualifications

Exact set-cover reduction and independently checked dual certificate; global optimum open

**Source credit.** The feasible objective-1,062 witness comes from [the published MIPLIB solution](https://miplib.zib.de/instance_details_core4284-1064.html). LLM4MIP checked it and obtained the separate lower-bound evidence.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 1055 (portable)
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
