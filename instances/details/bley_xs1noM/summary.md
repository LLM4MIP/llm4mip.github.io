# bley_xs1noM

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 3855895.86
- Dual bound: 3344924.0428
- Normalized gap: 0.132517016992258706903977432627031581708744592
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 3873690.77
- Primal difference (baseline minus result): 17794.91
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 3713869.16
- Dual difference (result minus baseline): -368945.1172

## Verification and qualifications

Equivalent Big-M strengthening improves same-budget numerical bound by 554.6058; global optimum open

**Source credit.** The incumbent was transferred from the sibling instance’s [Robert Ashford and Alkis Vazacopoulos, MIPLIB solution 8](https://miplib.zib.de/downloads/solutions/bley_xs1/8/bley_xs1.sol.gz). LLM4MIP verified that the original variable assignment is feasible for this instance.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 3,344,924.0428 (solver, 720 s)
- Primal comparison: Attributed improvement
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
