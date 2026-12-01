# set3-16

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 134040.40975228781
- Dual bound: 101848.66004485569
- Normalized gap: 0.240164512828062801605295970395669339006695208
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 134040.4097522878
- Primal difference (baseline minus result): -1E-11
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 104243.075
- Dual difference (result minus baseline): -2394.41495514431

## Verification and qualifications

Numerical global solver bound with structural/domain audit; not exact arithmetic optimality



- Primal validation: See original-decimal Fraction check in instance package
- Dual validation: Numerical global bound with structural audits; no independent exact lower-bound certificate is claimed
- Primal comparison: No difference above 1e-7
- Dual comparison: Below historical COPT bound

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
