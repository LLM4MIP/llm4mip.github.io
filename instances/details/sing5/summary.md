# sing5

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 18778435.60767737
- Dual bound: 18462676.77864
- Normalized gap: 0.0168149698747149765091698842473222000333263097
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 18778435.60767737
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 18605207.3
- Dual difference (result minus baseline): -142530.52136

## Verification and qualifications

Imported run improves the prior local LB by 19,778.272826703; archived PDF-only LB 18,605,207.3 remains stronger; runtime metadata is inconsistent; global optimum open

**Source credit.** The reported primal is the checked incumbent from [the published MIPLIB solution](https://miplib.zib.de/instance_details_sing5.html).

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 18,462,676.77864 (locally reproducible solver LB; 1.6815% gap)
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
