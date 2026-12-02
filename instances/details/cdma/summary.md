# cdma

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -24778478399999989.9324
- Dual bound: -27006692630251240
- Normalized gap: 0.0825060017810304252613895104695509136614197112
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -2.48e+16
- Primal difference (baseline minus result): -21521600000010.0676
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: No finite bound
- Dual difference (result minus baseline): Not applicable

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; public-pattern repair plus OR-hull bounded-box Lagrangian certificate and bounded structural falsification

**Source credit.** The primal study repaired an integer pattern from [the published MIPLIB solution](https://miplib.zib.de/instance_details_cdma.html) on the original model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: dual skill Gurobi
- Primal comparison: Above v36 primal
- Dual comparison: No finite historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
