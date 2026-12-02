# neos-4232544-orira

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 5547858.8
- Dual bound: 5099038.414253532
- Normalized gap: 0.0808997492413592069069962631348872830000648178
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 5538597.399999999
- Primal difference (baseline minus result): -9261.400000001
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 5070682.61
- Dual difference (result minus baseline): 28355.804253532

## Verification and qualifications

Numerical optimality accepted; experiment baseline and frozen v36 compared separately.



- Primal validation: Historical evidence grade; see instance report
- Dual validation: Validated global bound from solver or structural relaxation
- Primal comparison: Above v36 primal
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
