# graph40-80-1rand

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: -7
- Dual bound: -7
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -7
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -495.450445
- Dual difference (result minus baseline): 488.450445

## Verification and qualifications

Optimal, original-MPS/CNF/LRAT certificate

**Source credit.** The seven-cut primal witness comes from [the published MIPLIB solution](https://miplib.zib.de/instance_details_graph40-80-1rand.html). LLM4MIP verified that witness and checked a separate proof ruling out eight cuts.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: -7
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
