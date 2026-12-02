# scpl4

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 259
- Dual bound: 214
- Normalized gap: 0.173745173745173745173745173745173745173745174
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 259.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 214.35471
- Dual difference (result minus baseline): -0.35471

## Verification and qualifications

Complete target-213 exact branch/dual replay; COPT terminal exclusion corroborates; global optimum open

**Source credit.** The retained objective-259 incumbent is [Yuya Hattori, MIPLIB solution 4](https://miplib.zib.de/downloads/solutions/scpl4/4/scpl4.sol.gz).

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 214 (portable strict)
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
