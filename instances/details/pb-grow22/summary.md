# pb-grow22

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -449536
- Dual bound: -449546
- Normalized gap: 0.0000222446646171915666027503303332695652947640508
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -449536.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -449587.303
- Dual difference (result minus baseline): 41.303

## Verification and qualifications

Exact symmetry quotient; numerical 10-unit interval without portable cutoff proof; global optimum open

**Source credit.** The reported primal is the strict incumbent from [the published MIPLIB solution](https://miplib.zib.de/instance_details_pb-grow22.html).

- Primal validation: Historical evidence grade; see instance report
- Dual validation: -449546 (solver)
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
