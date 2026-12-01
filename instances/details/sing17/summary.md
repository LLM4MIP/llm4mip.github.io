# sing17

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 36161699.377938689354636741
- Dual bound: 35556219.47983733
- Normalized gap: 0.0167436793214078557793847707638148585208691008
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 36161699.37883251
- Primal difference (baseline minus result): 0.000893820645363259
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 35599182.4
- Dual difference (result minus baseline): -42962.92016267

## Verification and qualifications

Same integer pattern and only 0.000893823 lower; 50/50 blocks closed conditionally; archived PDF-only LB 35,599,182.4 is stronger; global optimum open

**Source credit.** The reported primal retains the integer pattern of [the published MIPLIB solution](https://miplib.zib.de/instance_details_sing17.html) and reoptimizes the continuous variables.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 35,556,219.47983733 (locally reproducible solver LB; 1.6744% gap)
- Primal comparison: No counted improvement
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
