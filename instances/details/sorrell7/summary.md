# sorrell7

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Open
- Primal bound: -198
- Dual bound: -210
- Normalized gap: 0.0571428571428571428571428571428571428571428571
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: -198.0
- Primal difference (baseline minus result): 0
- Dual improvement vs historical COPT 10h: True
- Historical COPT 10h dual: -223.02692
- Dual difference (result minus baseline): 13.02692

## Verification and qualifications

Feasible; any improvement must change at least 27 bits; global optimum open

**Source credit.** The reported primal is Mars Davletshin’s size-198 code, published as [the published MIPLIB solution](https://miplib.zib.de/instance_details_sorrell7.html). The literature upper bound on code size is 210, reported by [Butenko, Pardalos, Sergienko, Shylo, and Stetsyuk](https://doi.org/10.1007/978-0-387-98096-6_12). LLM4MIP verified the primal and derived a separate local certificate.

- Primal validation: Historical evidence grade; see instance report
- Dual validation: -210 published; -216 study solver
- Primal comparison: No difference above 1e-7
- Dual comparison: Improved

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
