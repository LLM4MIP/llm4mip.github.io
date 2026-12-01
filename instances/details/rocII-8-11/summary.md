# rocII-8-11

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -8.739845027008393
- Dual bound: -11.82
- Normalized gap: 0.260588407190491285956006768189509306260575296
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -8.739845350261154
- Primal difference (baseline minus result): -3.23252761E-7
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -11.889881
- Dual difference (result minus baseline): 0.069881

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; strict public-pattern repair, audited temporal restrictions, and final untouched-original control

**Source credit.** The primal study repaired the integer pattern of [Edward Rothberg, MIPLIB solution 2](https://miplib.zib.de/downloads/solutions/rocII-8-11/2/rocII-8-11.sol.gz) and checked it on the original model.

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
