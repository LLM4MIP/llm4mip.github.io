# neos-2991472-kalu

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 12
- Dual bound: 12
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 12
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 0
- Dual difference (result minus baseline): 12

## Verification and qualifications

All13392 dense mode rows are audited. An equivalent item-pattern model closes under both COPT and Gurobi. A solver-independent proof then excludes all four possible improving omission sets using141 finite infeasibility states and6564 independently checked branches.



- Primal validation: exact
- Dual validation: exact
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
