# d20200

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 12237
- Dual bound: 12232
- Normalized gap: 0.000408596878319849636348778295333823649587317153
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 12237.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 12232.0097
- Dual difference (result minus baseline): -0.0097

## Verification and qualifications

Custom tree incomplete: 33 pending subtrees; no new bound

**Source credit.** The verified value of 12,237 comes from [Mars Davletshin’s MIPLIB solution 4](https://miplib.zib.de/downloads/solutions/d20200/4/d20200.sol.gz), obtained with OptVerse and checked by LLM4MIP.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 12,232 solver; 12,230 independently exact
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
