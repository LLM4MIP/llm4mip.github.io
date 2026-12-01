# stockholm

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 122
- Dual bound: 106
- Normalized gap: 0.131147540983606557377049180327868852459016393
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 120.9999950202855
- Primal difference (baseline minus result): -1.0000049797145
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 93.5364881
- Dual difference (result minus baseline): 12.4635119

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; untouched-original audit plus exact-recourse monotone combinatorial Benders

**Source credit.** The retained primal of 122 is [Mars Davletshin, MIPLIB solution 3](https://miplib.zib.de/downloads/solutions/stockholm/3/stockholm.sol.gz), obtained with Huawei OptVerse. LLM4MIP checked it on the original model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: dual skill Gurobi
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
