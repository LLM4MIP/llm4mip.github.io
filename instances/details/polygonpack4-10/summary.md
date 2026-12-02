# polygonpack4-10

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -53594508.707583256
- Dual bound: -76521127.37712
- Normalized gap: 0.299611616495758239252274117880966189438506710
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -53594508.70758325
- Primal difference (baseline minus result): 6E-9
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -93676573.4
- Dual difference (result minus baseline): 17155446.02288

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; projection-equivalent canonical slice links plus core local branching

**Source credit.** The retained primal is Michael Winkler’s [MIPLIB solution 2](https://miplib.zib.de/downloads/solutions/polygonpack4-10/2/polygonpack4-10.sol.gz), checked on the original model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: dual skill Gurobi; dual skill COPT terminal
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
