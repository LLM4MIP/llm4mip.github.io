# core4872-1529

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 1530
- Dual bound: 932
- Normalized gap: 0.390849673202614379084967320261437908496732026
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 1530.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 1514.10482
- Dual difference (result minus baseline): -582.10482

## Verification and qualifications

Independently replayed disjoint-row-packing certificate; global optimum open

**Source credit.** The retained value 1,530 is [Edward Rothberg, MIPLIB solution 3](https://miplib.zib.de/downloads/solutions/core4872-1529/3/core4872-1529.sol.gz), which LLM4MIP checked on the original model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 932 (portable)
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
