# seqsolve3short4288excess384

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -40035
- Dual bound: -41168
- Normalized gap: 0.0275213758258841818888457054022541780023319083
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -40015.0
- Primal difference (baseline minus result): 20
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -42615.0595
- Dual difference (result minus baseline): 1447.0595

## Verification and qualifications

The accepted global numerical lower bound -41168.198039877134 rounds to -41168 on the audited integer objective lattice. The original incumbent -40035 is unchanged. Linked/network extensions and unsuccessful routes remain attributed separately from the accepted complete global run.

Numerical difference shown, but frozen project attribution is not upgraded by this arithmetic audit.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: numerical_global_with_exact_source_audit
- Primal comparison: Numerically better; not project-attributed
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
