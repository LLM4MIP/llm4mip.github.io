# sct1

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -187.52765083903063
- Dual bound: -199.81870652161473
- Normalized gap: 0.0615110361614444519555036843409043679750080062
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -187.527650839031
- Primal difference (baseline minus result): -3.7E-13
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -202.560756
- Dual difference (result minus baseline): 2.74204947838527

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; structure-guided exact fixed-outside neighborhoods, local branching, exact LP dual certification, and an original-model global control

**Source credit.** The reported primal is the tolerance-accepted [Edward Rothberg, MIPLIB solution 2](https://miplib.zib.de/downloads/solutions/sct1/2/sct1.sol.gz). The strict repair has a different objective.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: dual skill Gurobi
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
