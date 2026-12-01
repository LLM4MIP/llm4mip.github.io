# neos-5044663-wairoa

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 4654500
- Dual bound: 4654300
- Normalized gap: 0.0000429691696207970780964657857986894403265656891
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 4654484.555290672
- Primal difference (baseline minus result): -15.444709328
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 4654134.39
- Dual difference (result minus baseline): 165.61

## Verification and qualifications

Public headline4654484.555290672 fails strict original feasibility. Its canonical strict repair is4654500, which was not improved. Numerical4654300 uses an audited objective100 lattice and cutoff transfer; independent exact certificate proves4654200.

**Source credit.** The retained primal value comes from a strict repair of [the published MIPLIB solution](https://miplib.zib.de/instance_details_neos-5044663-wairoa.html).

- Primal validation: Exact rational original-MPS feasibility, zero residual
- Dual validation: See separately reported numerical and independent exact bounds
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
