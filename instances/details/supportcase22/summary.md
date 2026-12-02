# supportcase22

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 110
- Dual bound: 6.4
- Normalized gap: 0.941818181818181818181818181818181818181818182
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 110.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 0.88353308
- Dual difference (result minus baseline): 5.51646692

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; DEC-master violated-original-row generation with independent subset audit and exact 1/5 objective lattice; exact alias/support quotient; scoped neighborhoods

**Source credit.** The retained objective-110 primal is [Dongdong Wan, MIPLIB solution 3](https://miplib.zib.de/downloads/solutions/supportcase22/3/supportcase22.sol.gz), independently checked on the original model.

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
