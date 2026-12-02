# rmine11

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -2508.404143999999991662
- Dual bound: -2521.353274311517894
- Normalized gap: 0.00513578578751674493252215799129048396659464631
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -2508.404144
- Primal difference (baseline minus result): -8.338E-15
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: -2509.7041
- Dual difference (result minus baseline): -11.649174311517894

## Verification and qualifications

394 pair, 70 clique and 5 genuine triple-cover cuts plus flow=cut certificate; global optimum open



- Primal validation: Historical evidence grade; see instance report
- Dual validation: -2521.353274311517894 (portable exact)
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
