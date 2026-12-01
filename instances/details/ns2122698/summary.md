# ns2122698

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 68750
- Dual bound: 62785.565316
- Normalized gap: 0.0867554135854545454545454545454545454545454545
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 68749.99988531263
- Primal difference (baseline minus result): -0.00011468737
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 65899.0548
- Dual difference (result minus baseline): -3113.489484

## Verification and qualifications

Exact primal/dual interval; global optimum open

**Source credit.** The primal witness is a strict repair of [Edward Rothberg, MIPLIB solution 4](https://miplib.zib.de/downloads/solutions/ns2122698/4/ns2122698.sol.gz).

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 62,785.565316 (strict)
- Primal comparison: Above v36 primal
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
