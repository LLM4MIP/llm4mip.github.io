# seqsolve1

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 4277
- Dual bound: 4275
- Normalized gap: 0.000467617488894084638765489829319616553659106851
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 4277.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 4268.52039
- Dual difference (result minus baseline): 6.47961

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; structure-audited activation/rounding/Hall strengthenings with untouched-MPS baseline and exact witness replay

**Source credit.** The reported objective-4,277 primal is [Edward Rothberg, MIPLIB solution 2](https://miplib.zib.de/downloads/solutions/seqsolve1/2/seqsolve1.sol.gz).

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
