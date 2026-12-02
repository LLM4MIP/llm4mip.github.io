# ger50-17-trans-dfn-3t

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 3969.433399999999
- Dual bound: 3934.3152
- Normalized gap: 0.00884715687634386531013642308342175740659185349
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 3969.4334
- Primal difference (baseline minus result): 1E-12
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 3831.36744
- Dual difference (result minus baseline): 102.94776

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; audited rounded logical cutset strengthening

**Source credit.** The primal run reproduced the value of [Edward Rothberg, MIPLIB solution 3](https://miplib.zib.de/downloads/solutions/ger50-17-trans-dfn-3t/3/ger50-17-trans-dfn-3t.sol.gz) up to numerical polishing.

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
