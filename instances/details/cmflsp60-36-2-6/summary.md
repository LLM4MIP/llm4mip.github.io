# cmflsp60-36-2-6

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 73891244.22159792
- Dual bound: 73054818.85442139
- Normalized gap: 0.0113196817293820641821503464189746501801454173
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 73891245.38458699
- Primal difference (baseline minus result): 1.16298907
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 72075510.1
- Dual difference (result minus baseline): 979308.75442139

## Verification and qualifications

historically accepted numerical witness; not uniformly revalidated; exact fixed-pattern LP recourse plus declared Y/Z neighborhoods and untouched-original confirmation

Numerical difference shown, but frozen project attribution is not upgraded by this arithmetic audit.

**Source credit.** The reported primal retains the binary setup decisions from [Hans Mittelmann, MIPLIB solution 3](https://miplib.zib.de/downloads/solutions/cmflsp60-36-2-6/3/cmflsp60-36-2-6.sol.gz). The continuous-variable change meets the study’s 1e-6 check.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: dual skill Gurobi
- Primal comparison: Numerically better; not project-attributed
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](../../../data/research-evidence/per_instance_comparison.csv)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
