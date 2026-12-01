# neos-1423785

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 21893.333343320162
- Dual bound: 20707.76431845254
- Normalized gap: 0.0541520565313709511026286854245281471854448902
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 21893.26
- Primal difference (baseline minus result): -0.073343320162
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 20327.177
- Dual difference (result minus baseline): 380.58731845254

## Verification and qualifications

7462 exact copy eliminations; 960 complementary pairs; four-link joint neighborhoods, near-point recourse and periodic search; 99 audited local-cost valid inequalities added individually to complete model

**Source credit.** LLM4MIP kept the integer pattern of [the published MIPLIB solution](https://miplib.zib.de/instance_details_neos-1423785.html) and repaired the continuous variables on the original model.

- Primal validation: See original-decimal Fraction check in instance package
- Dual validation: Numerical global bound with structural audits; no independent exact lower-bound certificate is claimed
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
