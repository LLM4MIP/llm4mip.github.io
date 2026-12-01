# scpj4scip

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 128
- Dual bound: 107
- Normalized gap: 0.1640625
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 128
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 108.947237
- Dual difference (result minus baseline): -1.947237

## Verification and qualifications

Exact branch/dual certificates improved the lower bound; global optimum open; experiments paused

**Source credit.** The objective-128 incumbent comes from [the published MIPLIB solution](https://miplib.zib.de/instance_details_scpj4scip.html). LLM4MIP checked the covering and derived an independent lower bound.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 107 (strict)
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
