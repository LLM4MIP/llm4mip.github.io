# neos-4358725-tagus

Result snapshot: 2026-10-06.

[Evidence and reproduction notes](EVIDENCE.md)

## Current result

- Conclusion: Optimal
- Primal bound: 32225.700099
- Dual bound: 32225.700099
- Normalized gap: 0
- Primal improvement vs MIPLIB v36: False
- MIPLIB v36 primal: 4206.140099965
- Primal difference (baseline minus result): -28019.559999035
- Dual improvement vs historical COPT 10h: False
- Historical COPT 10h dual: 2378.09139
- Dual difference (result minus baseline): 29847.608709

## Verification and qualifications

An exact rational source audit and service/procurement/inventory dynamic program give the matching lower bound 32225.700099. The official headline conflicts with this hashed model; its explanation remains unresolved.

Official headline 4206.140099965 has no downloaded witness and conflicts with the certified optimum of the hashed downloaded model; reason unresolved; no public-record improvement claimed.

- Primal validation: exact
- Dual validation: exact
- Primal comparison: Excluded: model/public-record conflict
- Dual comparison: Excluded: model/public-record conflict

## Files and provenance

[Result data](result.json) · [Source research record](source.md)

The result bundle contains this summary, the result data, the source research record,
and the project license. Numerical and tolerance-based conclusions retain their
stated qualifications. The source-model qualification for tagus is recorded in its
own result. These are project results against fixed baselines.

The bundle also includes the evidence and reproduction notes linked above.
