# graphdraw-mainerd

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 38842
- Dual bound: 31882
- Normalized gap: 0.179187477472838679779619998970186911075639771
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 38841.9999999991
- Primal difference (baseline minus result): -9E-10
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 31493.2257
- Dual difference (result minus baseline): 388.7743

## Verification and qualifications

New global geometric proof; historical six-rectangle local exclusion remains separate; global optimum open

**Source credit.** The 38,842 witness reconstructs the layout from [Mars Davletshin, OptVerse, MIPLIB solution 6](https://miplib.zib.de/downloads/solutions/graphdraw-mainerd/6/graphdraw-mainerd.sol.gz) and checks it on the original model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 31,882 (exact global certificate)
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
