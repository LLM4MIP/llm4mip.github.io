# milo-v13-4-3d-4-0

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 358152.26219370891
- Dual bound: 221230.41433552347
- Normalized gap: 0.382300664581954797123559506040266619242520761
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 358152.2621937089
- Primal difference (baseline minus result): -1E-11
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 253283.451
- Dual difference (result minus baseline): -32053.03666447653

## Verification and qualifications

Same verified design; prior member-radius-7 result retained; global optimum open

**Source credit.** The reported primal incumbent is [the published MIPLIB solution](https://miplib.zib.de/instance_details_milo-v13-4-3d-4-0.html), independently checked on the original model.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 221,230.41433552347 (solver)
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
