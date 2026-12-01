# genus-sym-grafo5708-48

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: -21
- Dual bound: -21
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -21
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -27
- Dual difference (result minus baseline): 6

## Verification and qualifications

Optimal, specialized exact exhaustive computation; no standalone proof trace

**Source credit.** The genus-four embedding comes from [the published MIPLIB solution](https://miplib.zib.de/instance_details_genus-sym-grafo5708-48.html). LLM4MIP checked its rotation system and used a separate exhaustive check to rule out lower genus.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: -21 exhaustive result
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
