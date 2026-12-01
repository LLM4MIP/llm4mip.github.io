# supportcase38

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 32564.500162611843
- Dual bound: 32476.03269588074
- Normalized gap: 0.00271668431234436140952557971223165494174948017
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 32873.9683458331
- Primal difference (baseline minus result): 309.468183221257
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 32476.0327
- Dual difference (result minus baseline): -0.00000411926

## Verification and qualifications

167 audited 15-node monotone binary chains; joint threshold/continuous neighborhoods; fixed-integer crossover and original-model warm global search; adaptive continuous-variable LP pricing

The bound difference is within half of the historical table last displayed digit; do not interpret it as a robust difference.

**Source credit.** The selected incumbent improves [Ed Klotz, MIPLIB solution 4](https://miplib.zib.de/downloads/solutions/supportcase38/4/supportcase38.sol.gz) by changing part of its binary pattern and reoptimizing continuous variables.

- Primal validation: See original-decimal Fraction check in instance package
- Dual validation: Numerical global bound with structural audits; no independent exact lower-bound certificate is claimed
- Primal comparison: Attributed improvement
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
