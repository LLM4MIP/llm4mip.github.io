# dc1l

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 1758647.6800999984
- Dual bound: 1748926.03079
- Normalized gap: 0.00552791182679956548316656940120497365702637186
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 1758647.6801
- Primal difference (baseline minus result): 1.6E-9
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 1751049.95
- Dual difference (result minus baseline): -2123.91921

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; exact structural quotient and rational certificate chain, audited restricted neighborhoods, and matched untouched-original control

**Source credit.** The reported primal reproduces [Mars Davletshin, MIPLIB solution 7](https://miplib.zib.de/downloads/solutions/dc1l/7/dc1l.sol.gz).

- Primal validation: Historical evidence grade; see instance report
- Dual validation: dual skill Gurobi
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
