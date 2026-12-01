# rmine13

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -3495.3706609999999806509
- Dual bound: -3504.68995907391278
- Normalized gap: 0.00265909343843224060801599547568785313198213445
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -3495.3706624382535
- Primal difference (baseline minus result): -0.0000014382535193491
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: -3496.99083
- Dual difference (result minus baseline): -7.69912907391278

## Verification and qualifications

Rounded public tolerance vector and closure flow=cut certificate; structured neighborhoods tested; global optimum open

**Source credit.** The strict primal comes from rounding [Edward Rothberg, MIPLIB solution 2](https://miplib.zib.de/downloads/solutions/rmine13/2/rmine13.sol.gz) and replaying the resulting point on the original MPS.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: -3504.689959073912780 (portable exact)
- Primal comparison: Above v36 primal
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
