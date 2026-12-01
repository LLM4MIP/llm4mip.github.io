# scpm1

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 537
- Dual bound: 416
- Normalized gap: 0.225325884543761638733705772811918063314711359
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 540.0
- Primal difference (baseline minus result): 3
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 415.555435
- Dual difference (result minus baseline): 0.444565

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; exact rational LP-dual replay plus deterministic cost-1 RWLS

Numerical difference shown, but frozen project attribution is not upgraded by this arithmetic audit.

**Source credit.** The reported objective-537 primal is from [Yuya Hattori and Masaaki Hirose, MIPLIB solution 8](https://miplib.zib.de/downloads/solutions/scpm1/8/scpm1.sol.gz).

- Primal validation: Historical evidence grade; see instance report
- Dual validation: dual skill Gurobi; dual skill COPT terminal
- Primal comparison: Numerically better; not project-attributed
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
