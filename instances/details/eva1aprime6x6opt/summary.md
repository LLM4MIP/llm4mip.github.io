# eva1aprime6x6opt

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -18.101002981361386
- Dual bound: -96.70380539695806
- Normalized gap: 0.812820158347866051530633019502592333427922328
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -18.10146978964996
- Primal difference (baseline minus result): -0.000466808288574
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -140.895641
- Dual difference (result minus baseline): 44.19183560304194

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; material-choice structure recovery, strict fixed-pattern recourse, conflict cliques, symmetry-aware exact/local neighborhoods, redundant indicators, cardinality shell, and strict untouched-original control

**Source credit.** The reported primal retains the integer pattern of [Peng Lin and Shaowei Cai, MIPLIB solution 5](https://miplib.zib.de/downloads/solutions/eva1aprime6x6opt/5/eva1aprime6x6opt.sol.gz) and reoptimizes the continuous variables.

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
