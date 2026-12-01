# neos-3695882-vesdre

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 518.5
- Dual bound: 517.4
- Normalized gap: 0.00212150433944069431051108968177434908389585342
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 518.3505480226543
- Primal difference (baseline minus result): -0.1494519773457
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -7522.4774
- Dual difference (result minus baseline): 8039.8774

## Verification and qualifications

Complete exact integer DP with source mapping and valid optimum-lattice rounding

**Source credit.** The primal witness comes from rounding the route choices in [the published MIPLIB solution](https://miplib.zib.de/instance_details_neos-3695882-vesdre.html) and repairing the continuous variables.

- Primal validation: See original-decimal Fraction check in instance package
- Dual validation: Exact integer/rational certificate or complete DP replay
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
