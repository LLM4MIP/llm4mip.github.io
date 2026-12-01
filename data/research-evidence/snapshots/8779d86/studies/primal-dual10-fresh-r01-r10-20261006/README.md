# Fresh ranks1–10 primal/dual campaign

The campaign studied neos-848198, gsvm2rl12, neos-1420790, neos-1420546, hgms30, hgms62, snp-06-004-052, snp-10-004-052, supportcase41, neos-3754224-navua in five two-instance batches. The allocation protocol was four concurrent tasks per batch, at most eight physical cores including helpers per task,16per instance and32per batch. Observed helper-affinity deviations and corrections are disclosed in task resource records; the protocol is not a claim of zero deviation. Each task shared its2–2.5hour budget across analysis, construction, solving and validation. For SNP10 primal, one remote launch shell initially lacked explicit affinity and was corrected at09:06UTC; the numerical process itself stayed on remote85–87. The actual timings and measured resource subsets are recorded in each final summary; no thread-times-wall estimate is substituted for measured CPU usage.

COPT used `RelGap=0`, `AbsGap=0`, `FeasTol=IntTol=1e-9` and the recorded task thread allocation. Local Gurobi13 provided structure inspection and documented solver portfolios. Original strict witnesses were independently checked using rational arithmetic at zero tolerance. Derived-model bounds require original-source implication checks; restricted primal neighborhoods never supply global lower bounds. The two skills and authorized sibling methods were used with current-source revalidation.

Batch5 reassigned supportcase41 primal to local solver cores0,2 plus helper4 and remote65–69; the recorded allocation totals eight physical cores. New supportcase41 script/model uploads were rejected by automatic approval review. Those payloads were not transferred through another route; local structural research and already-approved remote models remained available. Idle allocations are not reported as consumed CPU time.

Navua's public headline157909.0677610051 was tolerance-feasible in MIPLIB's numerical context. The downloaded public points failed exact-zero validation. Its fresh material primal gains use the first strictly feasible repaired baseline, not the official headline; they must not be read as an automatic new public record. The per-instance report preserves both references and the original-model exact witness.

| Instance | Strict primal | Best global lower bound | Gap | Material primal gain | Conclusion |
|---|---:|---:|---:|---:|---|
| [neos-848198](https://llm4mip.github.io/instances/details/neos-848198/source.md) | 51797.0 | 49843.0 | 3.7724193% | 0 (none) | open |
| [gsvm2rl12](https://llm4mip.github.io/instances/details/gsvm2rl12/source.md) | 21.903856358719683 | 12.099305681214467 | 44.761756% | 0 (none) | open |
| [neos-1420790](https://llm4mip.github.io/instances/details/neos-1420790/source.md) | 3119.806001594 | 3067.067291069953 | 1.6904484% | 0 (none) | open |
| [neos-1420546](https://llm4mip.github.io/instances/details/neos-1420546/source.md) | 22936.28497777 | 22629.32917678247 | 1.3382978% | 11.81936 (yes) | open |
| [hgms30](https://llm4mip.github.io/instances/details/hgms30/source.md) | -44338.744812659206 | -44339.653641111276 | 0.0020497388% | 9.57330216372e-06 (polish only) | open |
| [hgms62](https://llm4mip.github.io/instances/details/hgms62/source.md) | -44837.24534668374 | -44844.32868377851 | 0.015797886% | 3.54414062016e-06 (polish only) | open |
| [snp-06-004-052](https://llm4mip.github.io/instances/details/snp-06-004-052/source.md) | 1869531794.2449772 | 1869530183.5742903 | 8.6153693e-05% | 0.000579389691833 (polish only) | open |
| [snp-10-004-052](https://llm4mip.github.io/instances/details/snp-10-004-052/source.md) | 5906642753.448796 | 5906641320.228776 | 2.4264546e-05% | 5.62429455118 (yes) | open |
| [supportcase41](https://llm4mip.github.io/instances/details/supportcase41/source.md) | 32.00076832484721 | 31.81114546990636 | 0.59255719% | 0 (none) | open |
| [neos-3754224-navua](https://llm4mip.github.io/instances/details/neos-3754224-navua/source.md) | 166345.74718740067 | 56490.87734419854 | 66.040083% | 1942237.728 (yes) | open |

Material primal improvements: 3. Additional numerical-polish-only gains: 3. Best-global-bound progress against fresh300s baselines: 10. Historical v36/COPT10h comparisons: not assessed. Small relative gaps are not optimality proofs.

Each `instances/<name>/verify.py` checks file hashes and archive part reassembly, the complete original feasible vector, and the exact dual proof without a solver license. Core packages retain final proof dependencies and selected solver logs; full intermediate and failed experiments remain unchanged locally. Numerical solver bounds retain their separate numerical status. Per-instance archive records include original hashes and verification receipts. The core export omits intermediate trial archives and documented standalone numeric solver-license metadata; see each core_publication_scope.json for exact source hashes and dependencies.
