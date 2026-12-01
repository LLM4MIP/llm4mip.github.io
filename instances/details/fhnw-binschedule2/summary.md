# fhnw-binschedule2

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 2428
- Dual bound: 2428
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 2428
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 2273.5
- Dual difference (result minus baseline): 154.5

## Verification and qualifications

Optimal, exact endpoint clique/parity certificate

**Source credit.** The matching makespan of 2,428 is attained by [the published MIPLIB solution](https://miplib.zib.de/instance_details_fhnw-binschedule2.html). LLM4MIP independently established the lower bound.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 2,428
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
