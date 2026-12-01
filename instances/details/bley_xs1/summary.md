# bley_xs1

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 3855895.86
- Dual bound: 3532608.74061
- Normalized gap: 0.0838422849391995768267455231532108857317531392
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 3855895.859999982
- Primal difference (baseline minus result): -1.8E-8
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 3696540.8
- Dual difference (result minus baseline): -163932.05939

## Verification and qualifications

Feasible; global optimum open

**Source credit.** The best strictly verified incumbent comes from [Robert Ashford and Alkis Vazacopoulos, MIPLIB solution 8](https://miplib.zib.de/downloads/solutions/bley_xs1/8/bley_xs1.sol.gz). LLM4MIP checked it on the original model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 3,532,608.740610
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
