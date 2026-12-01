# fastxgemm-n3r22s4t6

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 1150
- Dual bound: 90
- Normalized gap: 0.921739130434782608695652173913043478260869565
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 3101.998198399999
- Primal difference (baseline minus result): 1951.998198399999
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 84
- Dual difference (result minus baseline): 6

## Verification and qualifications

Project-derived improvement from attributed external construction; global optimum open

**Source credit.** The incumbent adapts the rank-23 cyclic decomposition of [Ballard, Ikenmeyer, Landsberg, and Ryder (2018), Appendix B](https://arxiv.org/abs/1801.00843v1). LLM4MIP removed one singleton term and completed and checked the resulting pattern on the original MPS.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 90
- Primal comparison: External-derived improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
