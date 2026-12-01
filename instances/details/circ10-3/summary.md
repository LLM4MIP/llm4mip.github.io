# circ10-3

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 242
- Dual bound: 242
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: 256.0
- Primal difference (baseline minus result): 14
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 141
- Dual difference (result minus baseline): 101

## Verification and qualifications

Optimal, exact MPS crosswalk + published exhaustive result

**Source credit.** The primal witness translates [Langford’s 2005 schedule](https://mat.tepper.cmu.edu/TOURN/circ10-242.txt), archived by Michael Trick, into MPS variables. The matching lower bound comes from [Uthus, Riddle, and Guesgen](https://doi.org/10.1007/s10951-011-0237-x).

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 242 published
- Primal comparison: Attributed improvement
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
