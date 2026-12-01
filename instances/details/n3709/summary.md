# n3709

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 1205801
- Dual bound: 1146484
- Normalized gap: 0.0491930260465864599548350017954869833413639564
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 1205801.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 1054892.55
- Dual difference (result minus baseline): 91591.45

## Verification and qualifications

Exact all-quantity source/sink star DP certificate and original source mapping

**Source credit.** The retained primal is [Mars Davletshin, MIPLIB solution 5](https://miplib.zib.de/downloads/solutions/n3709/5/n3709.sol.gz), independently checked with zero original-model violations.

- Primal validation: See original-decimal Fraction check in instance package
- Dual validation: Exact integer/rational certificate or complete DP replay
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
