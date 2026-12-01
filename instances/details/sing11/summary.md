# sing11

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 19108639.4603941927675439822
- Dual bound: 18853382.0323116
- Normalized gap: 0.0133582209561102396484186469993801324648805790
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 19108639.43924989
- Primal difference (baseline minus result): -0.0211443027675439822
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 18776564.1
- Dual difference (result minus baseline): 76817.9323116

## Verification and qualifications

1,200 s root-cut LB improves archived PDF-only LB by about 76,817.9; 74/74 blocks and 6 selected groups closed conditionally; global optimum open

**Source credit.** The reported strict primal repairs a fixed integer pattern from [the published MIPLIB solution](https://miplib.zib.de/instance_details_sing11.html).

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 18,853,382.0323116 (solver; 1.3358% gap)
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
