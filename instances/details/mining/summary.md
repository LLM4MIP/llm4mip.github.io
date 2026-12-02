# mining

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -833589149.2736538586882046
- Dual bound: -835361895.5863052144840282387439
- Normalized gap: 0.00212212972846593639540200154691997643190612613
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -833589149.2736579
- Primal difference (baseline minus result): -0.0000040413117954
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -933493233
- Dual difference (result minus baseline): 98131337.4136947855159717612561

## Verification and qualifications

Exact certified interval; 0.2126642740% gap; global optimum open

**Source credit.** The strict feasible upper bound is obtained by evaluating [the published MIPLIB solution](https://miplib.zib.de/instance_details_mining.html) against the original decimal model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: -835,361,895.5863052144840282387439 (strict)
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
