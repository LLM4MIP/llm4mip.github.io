# dws012-02

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 119443.31072434435
- Dual bound: 23459.58492171858
- Normalized gap: 0.803592308523166526595650123488005301214953498
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 119893.3107095763
- Primal difference (baseline minus result): 449.99998523195
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 58131.4504
- Dual difference (result minus baseline): -34671.86547828142

## Verification and qualifications

Sibling-design transplant improves MIPLIB v36 by 449.99998531942; global optimum open

**Source credit.** The primal improvement uses design information from [the published MIPLIB solution](https://miplib.zib.de/instance_details_dws012-01.html) and [the published MIPLIB solution](https://miplib.zib.de/instance_details_dws012-02.html). LLM4MIP exchanged design decisions and reoptimized the continuous variables.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 23459.58492171858
- Primal comparison: Attributed improvement
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
