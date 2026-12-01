# fastxgemm-n3r23s5t6

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: 153
- Dual bound: 90
- Normalized gap: 0.411764705882352941176470588235294117647058824
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 3089.997998
- Primal difference (baseline minus result): 2936.997998
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: 84
- Dual difference (result minus baseline): 6

## Verification and qualifications

Strict interval `[90,153]`; LB is our proof, UB is excluded from our primal count; global optimum open

Numerical difference shown, but frozen project attribution is not upgraded by this arithmetic audit.

**Source credit.** The value 153 comes from the published rank-23 cyclic decomposition of [Ballard, Ikenmeyer, Landsberg, and Ryder (2018), Appendix B](https://arxiv.org/abs/1801.00843v1). LLM4MIP transcribed and checked the construction on the original MPS.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: 90
- Primal comparison: Numerically better; not project-attributed
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
