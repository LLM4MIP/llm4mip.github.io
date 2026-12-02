# pythago7825

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Infeasible
- Primal bound: —
- Dual bound: published UNSAT theorem
- Normalized gap: Not applicable
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: No finite bound
- Primal difference (baseline minus result): Not applicable
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 0
- Dual difference (result minus baseline): Not applicable

## Verification and qualifications

Infeasible, exact encoding/core crosswalk + published theorem; proof archive not replayed locally

**Source credit.** Infeasibility uses [Heule, Kullmann, and Marek’s published result for the Boolean Pythagorean triples problem](https://arxiv.org/abs/1605.00723). LLM4MIP checked the correspondence between the original MPS and the reduced Boolean formula.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: published UNSAT theorem
- Primal comparison: Infeasibility certificate
- Dual comparison: Infeasibility certificate

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
