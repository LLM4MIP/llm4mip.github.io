# cvrpb-n45k5vrpi

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 751
- Dual bound: 751
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 775
- Primal difference (baseline minus result): 24
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 0
- Dual difference (result minus baseline): 751

## Verification and qualifications

Optimal, mixed database/computational evidence; no portable exact lower-bound trace

**Source credit.** The five-route solution of cost 751 comes from [the B-n45-k5 solution published by CVRPLIB for the Augerat et al. benchmark](https://galgos.inf.puc-rio.br/cvrplib/en/download/bks/39). The fixed-five optimum recorded by CVRPLIB is a premise of the lower-bound argument for the free-fleet MIPLIB model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 751
- Primal comparison: Attributed improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
