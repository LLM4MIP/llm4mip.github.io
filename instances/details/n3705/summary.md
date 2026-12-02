# n3705

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 1208356
- Dual bound: 1129725
- Normalized gap: 0.0650727103601918639871031384790574963007590478
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 1212657.0
- Primal difference (baseline minus result): 4301
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 1064197.11
- Dual difference (result minus baseline): 65527.89

## Verification and qualifications

Joint fixed-charge transportation neighborhoods improve the primal by4301. Complete integer star pricing gives an exact Lagrangian bound1129724.250837; the proved integer-optimum property strengthens it to1129725.



- Primal validation: exact
- Dual validation: exact
- Primal comparison: Attributed improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
