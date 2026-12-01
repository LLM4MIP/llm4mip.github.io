# rmine15

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -5018.823005000000004879
- Dual bound: -5042.036233392018593
- Normalized gap: 0.00460393922564137161437700441395098323524644651
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: -5018.819990999996
- Primal difference (baseline minus result): 0.003014000004004879
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: -5026.70481
- Dual difference (result minus baseline): -15.331423392018593

## Verification and qualifications

34-block exchange; 121 pair and 61 clique cuts; exact primal and flow=cut audits; global optimum open



- Primal validation: Historical evidence grade; see instance report
- Dual validation: -5042.036233392018593 (portable exact)
- Primal comparison: Attributed improvement
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
