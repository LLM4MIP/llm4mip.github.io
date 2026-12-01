# ns1456591

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 988.14128344
- Dual bound: 988.14128344
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 988.1405440676191
- Primal difference (baseline minus result): -0.0007393723809
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 459.574181
- Dual difference (result minus baseline): 528.56710244

## Verification and qualifications

exact closure witness; exact route quotient; Held-Karp/set-partition DP; rational complete-master dual; original-MPS lift



- Primal validation: Historical evidence grade; see instance report
- Dual validation: dual skill Gurobi; general skill Gurobi
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
