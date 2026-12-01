# neos-3208254-reiu

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: -34902
- Dual bound: -34902
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: True
- MIPLIB v36 primal: -34897.00052514407
- Primal difference (baseline minus result): 4.99947485593
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -38606.2553
- Dual difference (result minus baseline): 3704.2553

## Verification and qualifications

The original model implies a rooted binary tree with exact ancestry. A Huffman lower bound plus a tail/cherry correction gives -34902, attained by an independently checked original witness.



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
