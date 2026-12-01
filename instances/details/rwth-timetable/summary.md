# rwth-timetable

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 772258
- Dual bound: 755608.6597750485
- Normalized gap: 0.0215592978317498815162808284278052153554900046
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 772998.0
- Primal difference (baseline minus result): 740
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 754720.911
- Dual difference (result minus baseline): 887.7487750485

## Verification and qualifications

Not established; numerical global tree bound and independent exact lower certificate are separate

**Source credit.** The primal study used timetable patterns from [the published MIPLIB solution](https://miplib.zib.de/instance_details_rwth-timetable.html) in its recombination and repair search.

- Primal validation: Exact rational original-MPS feasibility, zero residual
- Dual validation: See separately reported numerical and independent exact bounds
- Primal comparison: Attributed improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
