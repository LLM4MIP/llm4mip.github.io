# cvrpa-n64k9vrpi

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 1401
- Dual bound: 1401
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 1617.0
- Primal difference (baseline minus result): 216
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 0
- Dual difference (result minus baseline): 1401

## Verification and qualifications

Optimal, mixed database/computational evidence; exact MPS projection and rational 17+ bound, but no portable complete lower-bound trace

**Source credit.** The nine-route solution of cost 1,401 comes from [the A-n64-k9 solution published by CVRPLIB for the Augerat et al. benchmark](https://galgos.inf.puc-rio.br/cvrplib/en/download/bks/28). The fixed-nine optimum recorded by CVRPLIB is a premise of the lower-bound argument for the free-fleet MIPLIB model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 1,401
- Primal comparison: Attributed improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
