# Fresh ranks1–10 research — 2026-10-06

All **10 instances** have completed concurrent primal and dual skill research, original-model validation, and isolated public-archive replay. There are **3 material primal improvements**, **3 additional numerical-polish-only improvements**, and **0 new optimality conclusions**. The complete catalogue now contains **217 instances**, **49 qualified optimal conclusions**, **2 infeasible** and **1 unbounded conclusions**.

Material primal gains in this campaign: **neos-1420546, snp-10-004-052, neos-3754224-navua**. Strictly repaired public solutions define each baseline; the repairs themselves are not research gains. **10 instances improved the best global bound over their fresh original-model300s baseline**; later structural research uses more time, so this is not an equal-budget solver comparison.

For **neos-3754224-navua**, the fresh strict baseline and the official tolerance-feasible public headline are different references. Its material-gain count measures progress from the first strictly feasible repaired point. It does not by itself claim a new public best; the instance report records that comparison explicitly.

Across the three recent ten-instance campaigns, material primal improvements are **3 + 4 + 3 = 10**. The older **51 primal /112 dual** figures remain historical comparisons for the preceding187-instance catalogue, against frozen MIPLIBv36 and COPT10h respectively. These fresh30 instances have **not been assessed against those historical baselines**; that means unassessed, not zero improvement. Numerical polishing and material gains are separate counts.

This batch of 10 instances has **3 material primal improvements** and **3 numerical-polish-only results**; the three batches together have **10 material improvements**. The old 51/112 totals concern historical baselines and are not complete cumulative counts for the current 217 instances. New dual progress is reported separately against this batch's fresh300s baseline.

[Campaign evidence](https://llm4mip.github.io/data/research-evidence/snapshots/8779d86/studies/primal-dual10-fresh-r01-r10-20261006/README.md) · This campaign accounting · Prior20 accounting · [Complete catalogue](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/results/ALL_RESULTS.md)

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

Exact primal fractions, numerical solver bounds, independent exact lower bounds, hashes, logs, actual parameters and reproduction instructions are retained in each instance package. No Lean formalization is claimed.

**Publication scope:** final original-model solutions, validation, complete exact proof dependencies and selected solver evidence are public. Full trial archives remain local. Each instance has a self-contained `verify.py` entry point and a core scope record.

The following dated sections are preserved historical snapshots.

# Latest ten-instance research — 2026-10-06

This campaign has 10 completed instance packages, **3 optimality conclusions and 4 material primal improvements** against strictly verified or repaired public starting points. Prior research was reused with user authorization; current original-model hashes, mappings and feasible points were revalidated.

The combined catalogue contains **207 distinct instances, 49 qualified optimal conclusions, 2 infeasible conclusions and 1 unbounded conclusion(s)**. Historical numerical and tolerance qualifications remain attached to their original rows. The baseline-specific improvement counts and the seven additional campaign primal improvements are distinguished below.

**Improvement accounting — recent 20 instances**

Both recent batches produced primal improvements: **3 + 4 = 7 instances** improved their own strictly verified/repaired public starting points. This does not mean that all 20 instances improved.

| Scope | Material primal improvements | Dual improvements versus historical COPT 10h |
|---|---:|---|
| October 4 fresh batch (10 instances) | 3: neos-4290317-perth, supportcase38, ns1690781 | Not yet assessed against that baseline |
| October 5 fresh batch (10 instances) | 4: ns1904248, lr1dr12vc10v70b-t360, rwth-timetable, supportcase31 | Not yet assessed against that baseline |
| Both recent batches | **7** | **Not yet assessed; not zero** |

The older **51 primal / 112 dual** figures describe previously assessed comparisons in the preceding 187-instance catalogue: primal attribution versus frozen MIPLIB v36, and dual bounds versus historical COPT 10h. They **exclude these 20 new instances** and are **not current totals for all 207 instances**. The prior wording “counts remain unchanged” meant that this historical comparison had not been extended; it did not mean the new research found no improvements. Different primal baselines are kept explicit, and primal gains do not determine the number of dual gains. Baseline repair, numerical polishing and unboundedness are reported separately.

The latest two batches have **7 material primal improvements (3+4)**. The old **51/112** totals concern historical-baseline comparisons that have not yet incorporated these 20 instances; they are not complete cumulative totals for the current 207 instances. The new dual results have not been compared instance by instance with historical COPT 10h, so they cannot be described as "zero improvement".

Machine-readable accounting and the seven improved instances.

This campaign · [Complete catalogue](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/results/ALL_RESULTS.md)

| Instance | Strict primal | Global dual | Gap | Conclusion |
|---|---:|---:|---:|---|
| [supportcase23](https://llm4mip.github.io/instances/details/supportcase23/source.md) | -12160.659354160929 | -12345.87023419769 | 1.523033% | open |
| [ns1904248](https://llm4mip.github.io/instances/details/ns1904248/source.md) | 35.26253512665094 | 23.69999969999989 | 32.789859% | open |
| [neos-5044663-wairoa](https://llm4mip.github.io/instances/details/neos-5044663-wairoa/source.md) | 4654500.0 | 4654300 | 0.004297% | open |
| [t1717](https://llm4mip.github.io/instances/details/t1717/source.md) | 158260.0 | 137323.70814993372 | 13.229048% | open |
| [lr1dr12vc10v70b-t360](https://llm4mip.github.io/instances/details/lr1dr12vc10v70b-t360/source.md) | 999429.3249453787 | 985808.9916935659 | 1.362811% | open |
| [pizza27i](https://llm4mip.github.io/instances/details/pizza27i/source.md) | 701882 | 701882 | 0.000000% | optimal |
| [rwth-timetable](https://llm4mip.github.io/instances/details/rwth-timetable/source.md) | 772258 | 755608.6597750485 | 2.155930% | open |
| [supportcase31](https://llm4mip.github.io/instances/details/supportcase31/source.md) | -3720097.298 | -3720097.298 | 0.000000% | optimal |
| [neos-4545615-waita](https://llm4mip.github.io/instances/details/neos-4545615-waita/source.md) | 6311 | 6021 | 4.595151% | open |
| [proteindesign121hz512p19](https://llm4mip.github.io/instances/details/proteindesign121hz512p19/source.md) | 3382 | 3382 | 0.000000% | optimal |

Every reported primal is checked on original decimal MPS literals with exact rational arithmetic. Numerical solver global bounds and independently replayed exact bounds are reported separately. Restricted-neighborhood bounds are never treated as original-global bounds. Mathematical certificates have not been formalized in Lean.

The following dated sections are preserved historical snapshots.

# Latest fresh ten-instance research — October 5, 2026

This fresh ten-instance campaign found **2 solver numerical optimality conclusions, 1 exact unboundedness conclusion, and 3 material primal improvements** against strictly verified or repaired public starting points. Numerical polishing on gasprod1-1 is excluded from material improvements. Earlier local research and local historical cases were not reused. Publicly available background and this campaign's own results were used.

The combined catalogue contains **197 distinct instances, 46 optimal conclusions, 2 infeasible conclusions and 1 unbounded conclusion**. Optimal totals retain the documented historical numerical, tolerance and source-model qualifications. Frozen v36 primal-update and COPT10h dual-comparison counts remain 51 and112 respectively; these new ten use fresh strict baselines and do not enter those comparisons.

This campaign · [Complete catalogue](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/results/ALL_RESULTS.md)

| Instance | Primal | Global dual | Gap | Conclusion |
|---|---:|---:|---:|---|
| [supportcase35](https://llm4mip.github.io/instances/details/supportcase35/source.md) | No finite optimum | -infinity | — | Exact rational feasible ray |
| [xmas10](https://llm4mip.github.io/instances/details/xmas10/source.md) | -497 | -507 | 2.012072% | Open |
| [neos-4290317-perth](https://llm4mip.github.io/instances/details/neos-4290317-perth/source.md) | 3017171.1907786024 | 3017171.1907786024 | 0.000000% | Solver numerical global optimality |
| [set3-16](https://llm4mip.github.io/instances/details/set3-16/source.md) | 134040.40975228781 | 101848.66004485569 | 24.016451% | Open |
| [neos-1423785](https://llm4mip.github.io/instances/details/neos-1423785/source.md) | 21893.333343320162 | 20707.76431845254 | 5.415206% | Open |
| [supportcase38](https://llm4mip.github.io/instances/details/supportcase38/source.md) | 32564.500162611843 | 32476.03269588074 | 0.271668% | Open |
| [ns1690781](https://llm4mip.github.io/instances/details/ns1690781/source.md) | -928.1888286539681 | -932.7213054566289 | 0.488314% | Open |
| [gasprod1-1](https://llm4mip.github.io/instances/details/gasprod1-1/source.md) | 291.5265300348231 | 291.52653003486193 | 0.000000% | Solver numerical global optimality |
| [n3709](https://llm4mip.github.io/instances/details/n3709/source.md) | 1205801 | 1146484 | 4.919303% | Open |
| [neos-3695882-vesdre](https://llm4mip.github.io/instances/details/neos-3695882-vesdre/source.md) | 518.5 | 517.4 | 0.212150% | Open |

All reported primal points were checked on the original decimal MPS at 1e-9. Exact-zero primal certificates are distinguished from tolerance-feasible points. Restricted route pools, fixed neighborhoods and partial decompositions never supply original-global bounds. Numerical solver optimality is accepted under the requested policy and is not an exact arithmetic or Lean proof.

Research resource exceptions and missed reporting intervals are disclosed in the campaign report. The dated sections below are historical snapshots.

## 2026-10-04: fresh ranks 11–20 completed

Published all ten freshly researched instances: **4 exact optimality conclusions, 6 open instances and 5 material primal improvements**. The tagus conclusion is scoped to its hashed model and retains the unresolved public-record discrepancy. No previous local research was reused. The five material improvements are against strict verified/repaired campaign baselines; momentum3 numerical polishing is excluded.

**Dated 2026-10-04 catalogue snapshot: 187 distinct instances, 44 optimal conclusions and 2 infeasible conclusions**, including the qualified tagus model result and the historical numerical/tolerance conclusions. Frozen MIPLIB v36 comparisons give 51 attributed primal updates; 112 dual improvements are measured against historical COPT 10-hour bounds, with tagus excluded. These are not current leaderboard or equal-budget comparisons.

Ten-instance results, solutions, proofs and replay · [Complete catalogue](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/results/ALL_RESULTS.md) · Complete-results branch

| Rank | Instance | Primal | Global dual | Gap | Status |
|---:|---|---:|---:|---:|---|
| 11 | [neos-3208254-reiu](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/neos-3208254-reiu/README.md) | -34902 | -34902 | 0.000000% | Exact optimum |
| 12 | [neos-4358725-tagus](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/neos-4358725-tagus/README.md) | 32225.700099 | 32225.700099 | 0.000000% | Exact optimum* |
| 13 | [n3705](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/n3705/README.md) | 1208356 | 1129725 | 6.507271% | Open |
| 14 | [n3707](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/n3707/README.md) | 1185209 | 1102426 | 6.984675% | Open |
| 15 | [n370b](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/n370b/README.md) | 1212433 | 1166799 | 3.763837% | Open |
| 16 | [momentum3](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/momentum3/README.md) | 173202.18557350038 | 107995.45322036758 | 37.647754% | Open |
| 17 | [snp-04-052-052](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/snp-04-052-052/README.md) | 881740229.202574 | 880540652.1100941 | 0.136047% | Open |
| 18 | [ns1679495](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/ns1679495/README.md) | 2642035.19871373 | 2626815.66620823 | 0.576053% | Open |
| 19 | [ns930473](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/ns930473/README.md) | 821466 | 821466 | 0.000000% | Exact optimum |
| 20 | [neos-2991472-kalu](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/neos-2991472-kalu/README.md) | 12 | 12 | 0.000000% | Exact optimum |

*Tagus: see the unresolved source-model/public-headline discrepancy in its instance report. The dated cohort counts below are historical snapshots.

## 2026-10-03: completed ranks 51–65

Published fifteen previous cases: **1 exact optimum (`pizza78i`) and 4 substantive primal improvements** (`dlr2`, `waipa`, `ivu06-big`, `ivu59`). That dated catalogue covered **177 instances, 40 optimal conclusions and 2 infeasible conclusions**. RFDS's strongest dual retains its numerical qualification; DLR2 retains its late-delivery record. That historical snapshot excluded ranks 11–20; they are included in the current catalogue above.

English results, logs, proofs and reproduction · [Complete catalogue](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/results/ALL_RESULTS.md)

## 2026-09-28: instances 41–50 completed

This ten-instance batch has **5 material primal improvements and 2 optima**; dlr1 and cockle have only continuous-variable or numerical polishing. The watut optimum is 5684; the strict original-model sutlej optimum is −1048730.8, with the public numerical-tolerance solution listed separately. The integer-feasible vouga solution has P=525030.8846193, global D=524657.381878 and gap=0.0711392%, without closure; the approximately 13k big-M tolerance point is not counted as an integer-feasible improvement.

Cumulative total: **162 instances, 39 optimal and 2 infeasible**; against frozen v36, 42 project primal updates and 94 dual bounds better than historical COPT10h. These comparisons do not represent the current official leaderboard.

Ten-instance results and verification evidence · [Complete results catalogue](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/results/ALL_RESULTS.md)

The following sections retain historical snapshots of earlier batches.

## 2026-09-27: final results for instances 31–40

Cumulative total: 152 instances, 37 optimal and 2 infeasible; against frozen MIPLIB v36, 37 primal updates and 85 dual bounds better than historical COPT 10h.

This ten-instance batch has 2 numerical optima (nucorsav and neos-4555749-wards), 4 improvements over existing starting solutions in this round, and 1 additional progression from no starting solution to an optimum. All 10 dual bounds improve this round's starting bounds.

Ten-instance results and evidence · [Complete catalogue](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/results/ALL_RESULTS.md)

The following sections retain historical snapshots of earlier batches.

## 2026-09-27: results completed for the first eight instances

Project cumulative total: 142 instances, 35 optimal and 2 infeasible; 33 primal updates against frozen baselines and 76 dual bounds better than historical COPT 10h. See [Complete results catalogue](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/results/ALL_RESULTS.md).

The first eight instances are archived: **4 improvements over the experimental starting primal and 3 optima (veleka, ns2124243, ger50-17-trans-pop-3t)**. Global solver numerical optimality and valid dual bounds are accepted; an independent exact certificate is not required.

Eight-instance results, parameters and evidence. Including the final two instances, this round has 10 instances, 6 improvements over the experimental starting primal, and 3 optima. The 134-instance count below is a historical snapshot from before these eight instances were added.

# MIPLIB Open Problem Experiments

## 2026-09-26: two new parallel primal–dual studies

Both `snp-10-052-052` and `neos-5151569-mologa` now have better primal solutions,
checked with exact rational arithmetic on the original MPS. Their improvements
over the latest independently repaired public baselines are **95,450.122000**
and **13,315.977230**, respectively. Both remain **open**.

| Instance | Exact-feasible primal, rounded | Numerical global dual | Numerical gap |
|---|---:|---:|---:|
| [snp-10-052-052](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/snp-10-052-052/README.md) | 6,059,234,264.498658 | 6,055,563,163.869654 | 0.060587% |
| [neos-5151569-mologa](https://llm4mip.github.io/data/research-evidence/snapshots/933fcc1/instances/neos-5151569-mologa/README.md) | 686,721,918.741877 | 686,532,411.376810 | 0.027596% |

Study, limits and standard-library replay
· CSV
· Exact values, hashes and role reports.
Each primal/dual role used at most eight cores and a 2–2.5-hour research window.
Numerical duals are separate from exact certificates; no new optimality proof
is claimed. Historical 112/132-instance counts below describe their dated
cohorts and do not include these two new instances.

## Skill research: stronger bounds and complementary primal–dual search

**Unified skill research hub / Complete research entry point for three skill types** brings together installable general, primal and dual skills, frozen experiments, baseline runs, comparison tables and reproducible analysis.

Which problems and results shaped the skills? / Skill source instances and results lists the 112-instance historical source inventory, the named general casebook examples, the 23 primal project entries, dual proof mechanisms, and the separate 20-instance evaluation results. Exact instance names in the 112-source inventory and the later 20-instance evaluation do not overlap; this does not by itself establish a blind evaluation.

- General skill improves selected primal outcomes and exact-proof output in this 20-instance historical study.
- Dual skill yields stronger final global bounds on **16/20 instances versus general** within the Gurobi family (2 ties, 2 losses), and **15/20 versus a separate original-MPS Gurobi 150-minute run** (1 tie, 4 losses).
- A **Gurobi-only primal + dual post-hoc portfolio** reduces symmetric gap by **19.2762 percentage points on average** versus that pure Gurobi run across 19 finite pairs: 16 wins, 1 tie and 2 losses; one missing baseline primal is excluded. This supports complementary search, not a measured equal-budget online parallel speedup. Historical resource and validation differences remain explicit.

[Full Chinese report](https://llm4mip.github.io/data/research-evidence/snapshots/8779d86/skills-research/comparisons/SKILL_COMPARISON_REPORT_ZH.md) · Pure Gurobi baseline supplement · Install the skills · Recompute


2026-09-20: complete MIPLIB20 experiment handoff and entry point for subsequent primal/dual skill comparisons. Includes the original request, actual protocol, 20 per-instance reports, historical result limitations and requirements for adding new experiments; the current structure skill now defaults to COPT.

2026-09-14 primal-skill experiment: 20-instance controlled search, validation, and AI handoff · installable `mip-primal-improve` skill. The experiment completed 20/20 instances at a fixed 150-minute cap, recorded 13 accepted improvements across six instances and four substantive improvement cases, and publishes comparison-ready trajectories, validation residuals, protocol deviations, compressed final solutions, and evidence hashes. The experiment used its archived frozen skill and Gurobi 13.0.2; the separately published current skill is the later COPT-first revision.

2026-09-14 dual-bound audit: 20-instance results and proof chains. New exact global bounds: **graphdraw-mainerd ≥ 31,882** and **graphdraw-opmanager ≥ 58,950**, with portable rational certificates. The audit distinguishes exact proofs, literature transfers, and solver numerical evidence; remaining provenance/numerical questions are retained.

Reproducible experiments on difficult and open MIPLIB instances. Each directory under `instances/` contains one instance, its MPS input or verified download provenance, solver logs, feasible solutions or certificates, instance-specific scripts, and a concise statement of what has and has not been proved.

Publication package (2026-09-18 UTC / 2026-09-17 PDT):
research blog ·
technical report ·
LaTeX source.
The package reconciles the published baseline with the two dated local reviews
and preserves the distinction between exact, numerical, literature-dependent,
and mixed evidence.

Structure-driven research methodology: [deep review of how model structure led
to reformulations, cuts, heuristics, decompositions, and proof routes
(2026-09-11, Chinese)](docs/gpt-milp-structure-strategy-2026-09-11.zh.md) ·
reusable `milp-structure-research` skill.

Skill-effect audit: [controlled 20-instance historical comparison
(2026-09-13, Chinese)](docs/comparisons/milp-structure-skill-effect-20260913/).
At `1e-7`, the skill run has 11 better and 9 tied selected primals, closes two
exact global optima, and records four strict improvements against its frozen
public baselines. The no-skill run has stronger duals on 12 of 20 instances and
smaller common gaps on 11 of 20. The report therefore treats the evidence as a
non-randomized workflow comparison, not a causal estimate, and publishes the
20-row table, input snapshots, recomputation script, hashes, and skill-gate
inventory.

Open-instance structural triage:
ranked CSV snapshot (2026-09-04).
It covers all 217 open instances; rank 1 is the highest investigation priority.
The score columns are heuristic triage scores, not probabilities.

Historical continuation ranking for the **80 instances considered unresolved on 2026-09-09**:
full evidence-based ranking (2026-09-09).
It excluded the 32 conclusions reported at that date and ranked only instances
that already had repository evidence. A later exact-decimal audit moved both
`genus-g31-8` models back to unresolved status, so the current unresolved count
is 82 and the frozen 80-row ranking is not a complete current list. Its leading targets are
`graph40-20-1rand`, `genus-sym-g62-2`, `genus-g61-25`, and `ns1828997`.
Scores are comparative priorities rather than calibrated solution probabilities;
portable certificates and concrete structure-specific routes are weighted above
small unsupported numerical solver gaps.

Latest direct-API batch: [ten-instance structural and algorithmic research
(2026-09-09)](docs/direct-api-ten-instance-2026-09-09.md). Ten previously
unarchived current-open instances were investigated with read-only Gurobi
structure extraction followed by segmented `the research model` research calls and
instance-specific algorithms. The batch adds one computational global
conclusion, [`neos-2978205-isar`](https://llm4mip.github.io/instances/details/neos-2978205-isar/source.md) with
**OPT = -11.925808687**, and one strict primal improvement,
[`dws012-02`](https://llm4mip.github.io/instances/details/dws012-02/source.md) with **UB = 119443.31072434435**, an
improvement of **449.99998531942** over MIPLIB v36. The other eight instances
remain open or unresolved; their exact reductions, certified bounds, failed
proof searches, and evidence boundaries are archived without promoting
incomplete solver/SAT runs to proofs.

Latest attachment review: screening, verification and import report for nine groups of instances (2026-09-08) ·
Machine-readable summary . The attachments add
`gmut-76-40`、`dws012-01`、`core2586-950`、`pb-gfrd-pnc`、
`ger50-17-ptp-pop-3t` and `tokyometro`: six instances in total, all with independently verified feasible solutions,
but all still open. Additional work on `sing5`, `rmine11` and `fhnw-schedule-paira100`
provides numerical bounds, structural scripts or independent zero-gap checks; no new global optimality conclusion is added here.
Original MPS files were not imported with the attachments; the repository retains official MIPLIB download links and input hashes.

Latest `fastxgemm` family study: complete research package (2026-09-09) ·
Machine-readable results ·
Third-party attribution notice .
The current three strict N3 intervals are R21 **[93,2147]**, R22 **[90,1150]**, and R23
**[90,153]**. R23 value 153 is a published BILR 2018 construction; R22/R21 values 1150/2147
are obtained by deleting fixed A terms from that external construction and conservatively classified as **external-derived**. The derived R21/R22 improvements count as project primal improvements while retaining **external-derived** attribution;
reproduction of the published R23 construction is excluded. The repository-wide primal total is **21 improvements over existing values + 4 first finite feasible solutions**.
This family also establishes global lower bounds **84→93 / 84→90 / 84→90**; all three instances remain open.

Latest group meeting presentation (2026-09-16): PDF · LaTeX source. Covers 112 instances, 30 optimality conclusions and 2 infeasible instances; primal improvements 21+4, dual advantages 41.

Historical 0906 group meeting presentation (2026-09-06): PDF slides · LaTeX source · Compilation instructions.

Latest `sing` family study: complete report on three open instances (2026-09-08) ·
Machine-readable summary . For `sing5/11/17`, **0/3 obtained a new
global optimality proof**; `sing11` has a new reproducible lower bound, while `sing17` has only
numerical-scale primal polishing from continuous-variable reoptimization. All three instances remain open.
Complete historical Chinese-language audit through 0906: experimental results audit and lessons (2026-09-06) .
Latest `fhnw-schedule-pair` family study: complete report on five formulations (2026-09-08) · Results, logs and optimality lessons · Machine-readable summary .
The family represents 3 underlying data sets; **5/5 MIPLIB instances have a solver-verified
global optimum, and 4/5 strict primal values improve the official headline**. Each conclusion has
an original-MPS substitution check and an independent rerun, but not a DRAT/LRAT or fully rational formal certificate; at the time of this
audit, MIPLIB still marked all five instances as `open`.
Latest `rmine` family study: structure, bounds and evidence audit for five currently open instances and historical calibration ·
Machine-readable summary .
For the current `rmine11/13/15/21/25`, **5/5 have no global optimum proof**; the repository separately retains
strict feasible upper bounds, COPT numerical lower bounds and independently replayable rational flow=cut global lower bounds.
`rmine11` retains the full pair/clique/triple-cover verification chain; `rmine15` retains
the pair/clique verification chain and an archived 0-cut triple-cover screening. The historically open `rmine14` also gained
a strictly feasible point and an exact closure certificate.
Ten-instance report: research results and proof grades .
Research on three additional candidates: results and proof grades (2026-09-07) .
Unified conclusions and evidence limits for this five-instance round: parallel research results and evidence grades (2026-09-08) .
Subsequent in-depth research: parallel in-depth report on five MIPLIB open instances (2026-09-08) .
This batch newly established [`fhnw-schedule-pairb200`](https://llm4mip.github.io/instances/details/fhnw-schedule-pairb200/source.md)
**OPT = -19.3699612046452058100 (solver-verified)**, and improved
the strict primal for [`rmine15`](https://llm4mip.github.io/instances/details/rmine15/source.md) to
**-5018.823005000000004879**; additional work on `s82`, `bley_xs1noM` and
`cmflsp40-36-2-10` provides explicitly graded structural, conditional or local conclusions.
Structure, background and solution evidence for the second five-instance group: nj/cvrpa parallel research results (2026-09-08) .
Further large-neighborhood research on `nj1`, `nj2` and the added `nj3`:
NJ three-model continuation and strict new upper bounds (2026-09-08) .
Structural recovery, strict feasibility audits and parallel experiments for six additional instances:
polygonpack/rmine/NEOS six-instance research results (2026-09-08) .
In this group, [`neos-5266653-tugela`](https://llm4mip.github.io/instances/details/neos-5266653-tugela/source.md) obtained a strict new upper bound of
**65,257.573990387**, improving the MIPLIB incumbent by **247.6265848893**;
[`rmine13`](https://llm4mip.github.io/instances/details/rmine13/source.md) obtained the portable exact interval
**[-3504.689959073912780, -3495.3706609999999806509]**. Global optimality remains unproved for all six instances.
The pre-import snapshot of the COPT 10-hour results contains two primal/dual-bound improvement tables for the then-studied 94 instances
and a machine-readable audit .
The original classification of bounds for 62 instances  and the complete numerical table
retain the fixed early 62-instance comparison set. Their old fastxgemm values are frozen snapshots; current results
are given by the 2026-09-09 family research package .
These include `graph40-80-1rand` **OPT = -7**, `bppc6-06` **OPT = 208**, and
`genus-g61-25` **LB = -42**; the last instance has not been proved optimal.

The latest research on 2026-09-07 proved [`ns1631475`](https://llm4mip.github.io/instances/details/ns1631475/source.md)
**OPT = 11,100**, and used the complete original-MPS audit, CNF and DRAT/LRAT chain to prove
[`graph40-40-1rand`](https://llm4mip.github.io/instances/details/graph40-40-1rand/source.md) **OPT = -9**。
On the same day, an exact structural reduction for [`neos-3594536-henty`](https://llm4mip.github.io/instances/details/neos-3594536-henty/source.md)
gave the computational optimum **401,092**. The original-space solution was strictly verified; the optimality lower bound comes from numerical branch-and-bound with two solvers,
which is not equivalent to a portable exact proof certificate.
The strict interval for [`scpj4scip`](https://llm4mip.github.io/instances/details/scpj4scip/source.md) is **[107, 128]**; the related long experiments have been paused.

Two additional studies on the same day: [`neos-4355351-swalm`](https://llm4mip.github.io/instances/details/neos-4355351-swalm/source.md)
rigorously recovers a four-terminal directed Steiner tree with forbidden turns and applies integer-cost state-graph dynamic programming,
proving **OPT = 33.45763**; [`minutedispatchstrategy`](https://llm4mip.github.io/instances/details/minutedispatchstrategy/source.md)
closed under feasibility/integrality tolerance `1e-9` with Gurobi 13.0.1 at
**UB = LB = 3109.9034777596576 (repository computational closure)**. A separate low-objective COPT candidate was
confirmed by exact recomputation to be a tolerance-induced false improvement caused by a `7.58e-7` constraint violation. Specifically, as of
2026-09-09, the MIPLIB website still marked this instance as `open`; the repository zero-gap run was produced on
2026-09-07, after the latest official `miplib2017-v36.solu` (2026-01-26), and had not been
included or confirmed as an official result by MIPLIB. The run did not improve the official primal; it loaded the public solution into the unmodified
official MPS as a MIP start, used nondefault parameters and Gurobi built-in general cuts,
and closed the lower bound without adding application-specific manual cuts. Equality of the bounds here therefore indicates only
a computational closure supported by repository evidence and not yet included officially, rather than withdrawal of the MIPLIB `open` label.

A new interval partial-order certificate on the same day proved [`fhnw-binschedule0`](https://llm4mip.github.io/instances/details/fhnw-binschedule0/source.md)
**OPT = 15,958**, improving the MIPLIB public feasible value 16,088 by 130;
[`fhnw-binschedule1`](https://llm4mip.github.io/instances/details/fhnw-binschedule1/source.md)
**OPT = 55,158**, improving the public feasible value 55,198 by 40;
[`supportcase39`](https://llm4mip.github.io/instances/details/supportcase39/source.md) obtained a new strict upper bound of
**-1,085,083.856820570460**。

An exact sibling-model audit for [`bley_xs1noM`](https://llm4mip.github.io/instances/details/bley_xs1noM/source.md) on the same day proved
that its rows, columns, matrix, objective and integrality are identical to `bley_xs1`, except that the upper bounds of 883 general integer variables
tighten from infinity to 100. The transferred public sibling solution is zero-tolerance feasible in the original `bley_xs1noM` MPS,
giving a new strict incumbent **3,855,895.86**, compared with the MIPLIB public value **3,873,690.77**,
an improvement of **17,794.91**. Global optimality remains open.

Parallel research on five instances was completed on the same day: [`cvrpb-n45k5vrpi`](https://llm4mip.github.io/instances/details/cvrpb-n45k5vrpi/source.md)
obtained a new strict solution **751** and closed optimality using mixed evidence: original-MPS coefficient-level projection, the CVRPLIB five-route optimum record, and
Gurobi exclusion of six or more routes, establishing **OPT = 751**;
[`ns1905797`](https://llm4mip.github.io/instances/details/ns1905797/source.md) was first archived and subsequently improved to the strict feasible solution **13.98258**, without an optimality proof.
[`mining`](https://llm4mip.github.io/instances/details/mining/source.md) obtained the strict interval
**[-835361895.5863052144840282387439, -833589149.2736538586882046]**，
[`z26`](https://llm4mip.github.io/instances/details/z26/source.md) obtained the strict interval **[-1646, -1198]**;
[`polygonpack4-7`](https://llm4mip.github.io/instances/details/polygonpack4-7/source.md) completed geometric-structure and numerical-tolerance audits;
the strict repaired value is **-51837707.95034043267785954996**, without improving the public incumbent.

A second five-instance parallel research group was completed on the same day: [`nj1`](https://llm4mip.github.io/instances/details/nj1/source.md) and
[`nj2`](https://llm4mip.github.io/instances/details/nj2/source.md) each obtained a first zero-tolerance feasible solution of the original MPS. The same partition method was subsequently
extended to [`nj3`](https://llm4mip.github.io/instances/details/nj3/source.md), and the common strict upper bound for the three models was improved to
**382.0606208032**; [`ns2122698`](https://llm4mip.github.io/instances/details/ns2122698/source.md) obtained the portable strict interval
**[62785.565316, 68750]**; [`scpl4`](https://llm4mip.github.io/instances/details/scpl4/source.md) used an independently replayed
69-node branch/dual certificate to raise the portable strict lower bound to **214**, giving the interval
**[214, 259]**. A terminal COPT cutoff exclusion independently reached the same lower bound as computational corroboration.
[`cvrpa-n64k9vrpi`](https://llm4mip.github.io/instances/details/cvrpa-n64k9vrpi/source.md) improved the MIPLIB incumbent 1617
to the strictly verified value **1401**, then combined a coefficient-level MPS projection, the CVRPLIB fixed-nine-route optimum record,
Gurobi/COPT route-count exclusions and an exact rational dual certificate for 17 or more routes to close at
**OPT = 1401 (mixed database/computational evidence)**; the complete lower-bound chain has no portable formal proof trace.

Additional research on the same day raised the independently checkable global lower bound for [`scpk4`](https://llm4mip.github.io/instances/details/scpk4/source.md) to
**283**, giving the strict interval **[283, 318]**;
[`graphdraw-opmanager`](https://llm4mip.github.io/instances/details/graphdraw-opmanager/source.md) exhaustively excluded all strict improvements
that move at most four rectangles; [`milo-v12-6-r1-75-1`](https://llm4mip.github.io/instances/details/milo-v12-6-r1-75-1/source.md)
used a 900-second global run to reduce the numerical gap to **2.4138%**. These last two outcomes are respectively a local solver conclusion and
a numerical computational result, rather than global optimality proofs.

Extended research on [`shs1042`](https://llm4mip.github.io/instances/details/shs1042/source.md) obtained a strict feasible solution
**11070.7016616034** and a locally reproducible lower bound **10905.7397762548** (gap **1.4901%**),
and exactly excluded improvement across 1,728 small-domain truck decisions at Hamming distance at most 2, using a `1e-5` improvement threshold.
These are structural and local-optimality conclusions; global optimality for `shs1042` remains open.

Instance-by-instance structural research was completed for the top five ranked candidates on the same day; see
Top-five ranked follow-up。
That document and its supplementary scripts record a separate initial research round: at that time,
[`cvrpb-n45k5vrpi`](https://llm4mip.github.io/instances/details/cvrpb-n45k5vrpi/source.md) first obtained a complete feasible solution of 751,
while the other four instances had not produced new bounds. The five-instance conclusions above are subsequent strengthened results; the initial report is retained as a historical and
independent review record and does not override the later optimality argument, strict bounds or feasible solution for `ns1905797`.

Earlier structural research proved [`neos-4360552-sangro`](https://llm4mip.github.io/instances/details/neos-4360552-sangro/source.md)
**OPT = -8**: after removing identically empty layers from the 48-layer model, the exact interval chain was infeasible in a stronger relaxation at A=9,
while the expanded A=8 witness passed the Decimal audit of all 46,012 original constraints.

Historical Chinese-language overview: experimental results summary (through 2026-09-02)

## Verified global conclusions

The following table is the authoritative short list of globally closed results
in this repository. Historical controller statuses in individual archives may
predate these later exact investigations and do not override this table.

| Instance | Global conclusion | Main method | Evidence level |
|---|---:|---|---|
| [`assign1-10-4`](https://llm4mip.github.io/instances/details/assign1-10-4/source.md) | **OPT = 422** | exact categorical counting bound + feasible witness | self-contained exact certificate |
| [`cvrpp-n16k8vrpi`](https://llm4mip.github.io/instances/details/cvrpp-n16k8vrpi/source.md) | **OPT = 450** | capacity-feasible route DP + exact partition | self-contained exact certificate |
| [`cvrpb-n45k5vrpi`](https://llm4mip.github.io/instances/details/cvrpb-n45k5vrpi/source.md) | **OPT = 751** | exact compiled-MPS projection + CVRPLIB five-route optimum + Gurobi exclusion for at least six routes | mixed database/computational global conclusion; no portable exact lower-bound trace |
| [`cvrpa-n64k9vrpi`](https://llm4mip.github.io/instances/details/cvrpa-n64k9vrpi/source.md) | **OPT = 1401** | exact compiled-MPS projection + CVRPLIB fixed-nine optimum + exact-route-count Gurobi/COPT exclusions + rational `K>=17` dual | mixed database/computational global conclusion; no portable complete lower-bound trace |
| [`dfn-bwin-DBE`](https://llm4mip.github.io/instances/details/dfn-bwin-DBE/source.md) | **OPT = 73,623.79** | exact spanning-tree subset DP + ten-edge cost exclusion | self-contained exact certificate |
| [`fhnw-binschedule2`](https://llm4mip.github.io/instances/details/fhnw-binschedule2/source.md) | **OPT = 2,428** | endpoint interval-order clique + parity | self-contained exact certificate |
| [`fhnw-binschedule0`](https://llm4mip.github.io/instances/details/fhnw-binschedule0/source.md) | **OPT = 15,958** | endpoint interval-order path cover + even-load lattice | self-contained exact certificate |
| [`fhnw-binschedule1`](https://llm4mip.github.io/instances/details/fhnw-binschedule1/source.md) | **OPT = 55,158** | endpoint interval-order path cover + colored matching witness | self-contained exact certificate |
| [`fhnw-schedule-paira100`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira100/source.md) | **OPT = -15.113116512593402** | 196 conflict + 2,292 interval-energy cuts; independent zero-gap reread | computational global conclusion; original-MPS and row-semantic audits, no portable formal MIP proof |
| [`fhnw-schedule-paira200`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira200/source.md) | **OPT = -19.369961204645204** | 708 conflict + 1,500 interval-energy cuts; independent zero-gap reread | computational global conclusion; original-MPS and cross-formulation audits, no portable formal MIP proof |
| [`fhnw-schedule-pairb200`](https://llm4mip.github.io/instances/details/fhnw-schedule-pairb200/source.md) | **OPT = -19.3699612046452058100** | audited interval-energy proof plus independent 200-binary release-suffix master | computational global conclusion; independently rerun and cross-formulation audited, no portable formal MIP proof |
| [`fhnw-schedule-paira400`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira400/source.md) | **OPT = -36.27696674236886** | safe 400-binary release-suffix relaxation + Pair-A/Pair-B witness reconstruction | computational global conclusion; independent zero-gap reread and full-row audits, no portable formal MIP proof |
| [`fhnw-schedule-pairb400`](https://llm4mip.github.io/instances/details/fhnw-schedule-pairb400/source.md) | **OPT = -36.27696674236886** | independently rebuilt safe release-suffix relaxation + cross-formulation audit | computational global conclusion; two safe zero-gap runs and full-row audits, no portable formal MIP proof |
| [`neos-3594536-henty`](https://llm4mip.github.io/instances/details/neos-3594536-henty/source.md) | **OPT = 401,092** | exact component-balance/parity reduction + zero-gap Gurobi/COPT | computational global conclusion; no portable exact lower-bound certificate |
| [`neos-2978205-isar`](https://llm4mip.github.io/instances/details/neos-2978205-isar/source.md) | **OPT = -11.925808687** | exact symmetry quotient and mapping + zero-gap solve + independently audited lifted solution | computational global conclusion; no portable formal lower-bound trace |
| [`neos-3009394-lami`](https://llm4mip.github.io/instances/details/neos-3009394-lami/source.md) | **OPT = 5.5** | exact bottleneck matching + Hall deficiency | self-contained exact certificate |
| [`neos-2629914-sudost`](https://llm4mip.github.io/instances/details/neos-2629914-sudost/source.md) | **OPT = 48,180** | exact QAP reduction + cut-chain enumeration | self-contained exact certificate |
| [`allcolor58`](https://llm4mip.github.io/instances/details/allcolor58/source.md) | **OPT = 42** | parity lower bound + zero-tolerance witness | self-contained exact certificate |
| [`graph40-80-1rand`](https://llm4mip.github.io/instances/details/graph40-80-1rand/source.md) | **OPT = -7** | original-MPS audit + CNF/LRAT + witness | self-contained exact certificate |
| [`graph40-40-1rand`](https://llm4mip.github.io/instances/details/graph40-40-1rand/source.md) | **OPT = -9** | original-MPS audit + ten-cut CNF/LRAT + witness | self-contained exact certificate |
| [`bppc6-06`](https://llm4mip.github.io/instances/details/bppc6-06/source.md) | **OPT = 208** | exact tight-profile reduction + checked CNF/LRAT + witness | checked exact certificate; 2.65 GiB proof files retained by hash outside Git |
| [`neos-4360552-sangro`](https://llm4mip.github.io/instances/details/neos-4360552-sangro/source.md) | **OPT = -8** | exact active-layer quotient + A=9 interval-chain infeasibility | exact exhaustive computation; no standalone proof trace |
| [`ns1631475`](https://llm4mip.github.io/instances/details/ns1631475/source.md) | **OPT = 11,100** | original-MPS ring recovery + exact cyclic-cutwidth enumeration + witness | exact exhaustive computation; no standalone proof trace |
| [`neos-4355351-swalm`](https://llm4mip.github.io/instances/details/neos-4355351-swalm/source.md) | **OPT = 33.45763** | exact forbidden-turn state-Steiner subset DP + witness | self-contained exact certificate |
| [`minutedispatchstrategy`](https://llm4mip.github.io/instances/details/minutedispatchstrategy/source.md) | **UB = LB = 3,109.9034777596576 (repository computational closure)** | original official MPS + public MIP start + zero-gap Gurobi 13.0.1; no user cuts | not incorporated into or confirmed by MIPLIB; v36 records `=best=` and the current page remains `open`; no primal improvement and no portable exact lower-bound certificate |
| [`genus-sym-grafo5708-48`](https://llm4mip.github.io/instances/details/genus-sym-grafo5708-48/source.md) | **OPT = -21** | exhaustive orientable-genus computation + rotation | exact exhaustive computation; no standalone proof trace |
| [`circ10-3`](https://llm4mip.github.io/instances/details/circ10-3/source.md) | **OPT = 242** | exact MPS/TTP crosswalk + published exhaustive result | literature-dependent theorem transfer |
| [`a2864-99blp`](https://llm4mip.github.io/instances/details/a2864-99blp/source.md) | **OPT = -257** | exact finite-geometry crosswalk + published theorem | literature-dependent theorem transfer |
| [`fhnw-binpack4-58`](https://llm4mip.github.io/instances/details/fhnw-binpack4-58/source.md) | **infeasible** | exact projection-area contradiction | self-contained exact certificate |
| [`pythago7825`](https://llm4mip.github.io/instances/details/pythago7825/source.md) | **infeasible** | exact NAE-SAT crosswalk + published UNSAT theorem | literature-dependent theorem transfer |

The two `g31` formulations are deliberately absent from this table. Their
native graph optimum and original-MPS lower bound are both `-23`, but the saved
objective `-23` points violate six and seven literal decimal MPS rows,
respectively, by `1e-15`. The exact-decimal MPS optima therefore remain open
until a zero-tolerance witness or another complete upper-bound argument is
available. See the rows 6–20 independent review.

## Coverage status

Snapshot date: **2026-09-18 UTC** (published baseline `89a8abd` plus the two local independent reviews).

**Current count: against the 217-instance MIPLIB Open snapshot from 2026-09-04, this repository has studied 112 current-open instances, plus the historical MIPLIB 2010 calibration `rmine14` (113 instance directories total). Thirty current-open instances have global conclusions: 28 optimal and 2 infeasible. Five conclusions rely on floating-point or commercial lower-bound evidence: three numerical solver closures and the route-count exclusions used for `cvrpb-n45k5vrpi` and `cvrpa-n64k9vrpi`. `bppc6-06` has an exact checked proof whose large trace is retained externally by hash.**

| Scope | Count |
|---|---:|
| Instances in the 2026-09-04 official MIPLIB [`open`](https://miplib.zib.de/tag_open.html) snapshot (not refreshed for this publication) | **217** |
| Current-open instances studied and archived | **112** |
| Historical MIPLIB 2010 calibration (`rmine14`) | **1** |
| Total instance directories in this repository | **113** |
| Structured execution/research records counted without summaries or checkpoints | **at least 2,231**; this includes 935 core optimization calls from the `sing` family study, while several later packages, including the 2026-09-09 direct-API batch, are not fully re-tallied |
| **Global conclusions supported by the reconciled evidence** | **30** = 28 optimal + 2 infeasible |
| └ Self-contained portable exact certificates | **18** = 17 optimal + 1 infeasible |
| └ Checked exact certificate with large proof files retained externally by hash | **1 optimal** |
| └ Specialized exact exhaustive computations, without standalone proof traces | **3 optimal** |
| └ Exact model/encoding crosswalks plus published theorems or exhaustive results | **3** = 2 optimal + 1 infeasible |
| └ Strict primal audits plus floating-point zero-gap MILP runs | **3 optimal** |
| └ Exact MPS projection + published benchmark optimum + solver route-count exclusion | **2 optimal** |
| Independently verified feasible current-open instances (tolerances stated), with global optimum still open | **75** |
| Solver-accepted feasible, pending strict independent verification | **3** |
| No feasible point found; global feasibility still unresolved | **4** |

Thus the reconciled evidence supports **28 global optima and 2 infeasibility
conclusions** among the 112 studied current-open instances. Eighteen are self-contained portable
certificates under the working-tree classification, including the CVRPP result
whose full route-count scope is supplied by the 18 September review.
`bppc6-06` has a checked CNF/LRAT proof whose 2.65 GiB full trace
is retained outside Git under frozen hashes. `genus-sym-grafo5708-48`,
`neos-4360552-sangro`, and `ns1631475` are proved optimal by specialized exact
exhaustive programs whose runs are reproducible but do not emit standalone
proof traces. Three global conclusions combine an exact local
MPS/encoding crosswalk with a published theorem or exhaustive computation.
`neos-3594536-henty`, `neos-2978205-isar`, and `minutedispatchstrategy` are the
three numerical zero-gap conclusions:
their strict primal evidence is archived, while their lower bounds are supported
by floating-point MILP runs rather than portable exact proof traces. The five
`fhnw-schedule-pair` formulations have instead been upgraded to portable exact
branch-and-dual certificates. They represent three underlying scheduling datasets;
each proof freezes or rebuilds the strengthening, audits the untouched
original MPS, and cross-checks paired A/B formulations where available.
`cvrpb-n45k5vrpi` and `cvrpa-n64k9vrpi` are separate mixed
conclusions: exact compiled-MPS-to-CVRP projections and strict incumbents are
combined with CVRPLIB's published fixed-fleet optima and terminal route-count
exclusions; the complete commercial-solver lower-bound portions have no
portable proof trace.
These evidence levels are shown explicitly below; none of them by itself
implies that MIPLIB has already changed the instance's official `open` tag.

## Improvements over prior results

### Primal improvements over MIPLIB v36

The fixed baseline is the official [`miplib2017-v36.solu`](https://miplib.zib.de/downloads/miplib2017-v36.solu), released 2026-01-26. For these open instances, MIPLIB publishes a best-known primal/incumbent, not a proved optimum. All models are minimized, so `Delta primal = MIPLIB primal - GitHub primal`; a positive value is better. The four `=unkn=` rows are first finite strict incumbents. A COPT `1e20` sentinel or a primal with `Sol=fail` is shown as unavailable.

| Instance | MIPLIB v36 primal/status | COPT 10h primal | GitHub audited primal | Delta primal | Evidence |
|---|---:|---:|---:|---:|---|
| [`allcolor58`](https://llm4mip.github.io/instances/details/allcolor58/source.md) | 258 | 6695 | 42 | +216 | E |
| [`circ10-3`](https://llm4mip.github.io/instances/details/circ10-3/source.md) | 256 | 360 | 242 | +14 | X |
| [`dws012-02`](https://llm4mip.github.io/instances/details/dws012-02/source.md) | 119893.31070966377 | unavailable | **119443.31072434435** | **+449.99998531942** | E |
| [`liu`](https://llm4mip.github.io/instances/details/liu/source.md) | 1083.984782 | 1110 | 1082 | +1.984782 | E |
| [`fhnw-binschedule0`](https://llm4mip.github.io/instances/details/fhnw-binschedule0/source.md) | 16088 | 16982 | 15958 | +130 | E |
| [`fhnw-binschedule1`](https://llm4mip.github.io/instances/details/fhnw-binschedule1/source.md) | 55198 | unavailable | 55158 | +40 | E |
| [`fhnw-schedule-paira200`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira200/source.md) | -19.2298568218154 | -14.0242124 | -19.369961204645204 | +0.140104382829804 | C |
| [`fhnw-schedule-pairb200`](https://llm4mip.github.io/instances/details/fhnw-schedule-pairb200/source.md) | -19.24094384259708 | -14.017227 | -19.3699612046452058100 | +0.1290173620481258100 | C |
| [`fhnw-schedule-paira400`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira400/source.md) | -35.54680465280395 | -1.31708288 | -36.27696674236886 | +0.73016208956491 | C |
| [`fhnw-schedule-pairb400`](https://llm4mip.github.io/instances/details/fhnw-schedule-pairb400/source.md) | -35.4584 | -22.6123308 | -36.27696674236886 | +0.81856674236886 | C |
| [`rmine15`](https://llm4mip.github.io/instances/details/rmine15/source.md) | -5018.819990999996 | -5000.12053 | -5018.823005000000004879 | +0.003014000004004879 | E |
| [`neos-5266653-tugela`](https://llm4mip.github.io/instances/details/neos-5266653-tugela/source.md) | 65505.2005752763 | 86978.0071 | 65257.573990387 | +247.6265848893 | E |
| [`supportcase39`](https://llm4mip.github.io/instances/details/supportcase39/source.md) | -1085080.906934894 | -1085031.14 | -1085083.856820570460 | +2.949885676460 | E |
| [`bley_xs1noM`](https://llm4mip.github.io/instances/details/bley_xs1noM/source.md) | 3873690.77 | 3893628.31 | 3855895.86 | +17794.91 | E |
| [`cvrpb-n45k5vrpi`](https://llm4mip.github.io/instances/details/cvrpb-n45k5vrpi/source.md) | 775 | 2017 | 751 | +24 | M |
| [`cvrpa-n64k9vrpi`](https://llm4mip.github.io/instances/details/cvrpa-n64k9vrpi/source.md) | 1617 | 3033 | 1401 | +216 | M |
| [`neos-3594536-henty`](https://llm4mip.github.io/instances/details/neos-3594536-henty/source.md) | 401223 | 401804 | 401092 | +131 | C |
| [`nag`](https://llm4mip.github.io/instances/details/nag/source.md) | 945 | 930 | 930 | +15 | T |
| [`sing17`](https://llm4mip.github.io/instances/details/sing17/source.md) | 36161699.37883251 | 39229290.5 | 36161699.3779386893546367410 | +0.0008938206453632590 | T |
| [`fastxgemm-n3r21s3t6`](https://llm4mip.github.io/instances/details/fastxgemm-n3r21s3t6/source.md) | 4111 | not listed here | 2147 | +1964 | E; external-derived |
| [`fastxgemm-n3r22s4t6`](https://llm4mip.github.io/instances/details/fastxgemm-n3r22s4t6/source.md) | 3102 | not listed here | 1150 | +1952 | E; external-derived |
| [`nj1`](https://llm4mip.github.io/instances/details/nj1/source.md) | `=unkn=` | unavailable | 382.0606208032 | first finite incumbent | E |
| [`nj2`](https://llm4mip.github.io/instances/details/nj2/source.md) | `=unkn=` | unavailable | 382.0606208032 | first finite incumbent | E |
| [`nj3`](https://llm4mip.github.io/instances/details/nj3/source.md) | `=unkn=` | unavailable | 382.0606208032 | first finite incumbent | E |
| [`ns1905797`](https://llm4mip.github.io/instances/details/ns1905797/source.md) | `=unkn=` | unavailable | 13.98258 | first finite incumbent | E |

This gives **21 numeric primal improvements plus 4 first finite incumbents**, or **25 instances**. This count includes the two project-derived R21/R22 improvements based on an attributed external construction; it does not claim authorship of that parent construction. `sing17` is included by the literal v36 comparison, but it is only a same-integer-pattern continuous-variable numerical polish (relative change about `2.47e-11`), not a structural improvement. Strict repairs that do not beat the MIPLIB v36 headline are intentionally excluded.

#### Fastxgemm attribution — derived improvements counted, published reproduction excluded

The following gaps relative to the public archive are real and the converted
solutions are strictly feasible. R21/R22 truncations were identified and verified
in this project, improving the historical author starts 2168/1171 to 2147/1150.
They count as two project primal improvements based on external work and retain
the **external-derived** provenance label. R23 reproduces the published BILR 2018
construction and remains excluded. The table below explains attribution; R21/R22
are already included in the 21+4 count above and must not be counted twice.

| Instance | MIPLIB public strict UB | Best verified external(-derived) UB | Archive gap | Project primal contribution? |
|---|---:|---:|---:|:---:|
| [`fastxgemm-n3r21s3t6`](https://llm4mip.github.io/instances/details/fastxgemm-n3r21s3t6/source.md) | 4111 | **2147** (BILR-derived) | 1964 | **yes, external-derived improvement** |
| [`fastxgemm-n3r22s4t6`](https://llm4mip.github.io/instances/details/fastxgemm-n3r22s4t6/source.md) | 3102 | **1150** (BILR-derived) | 1952 | **yes, external-derived improvement** |
| [`fastxgemm-n3r23s5t6`](https://llm4mip.github.io/instances/details/fastxgemm-n3r23s5t6/source.md) | 3090 | **153** (BILR 2018) | 2937 | **no** |

Our work includes the two derived primal improvements, provenance recovery,
LP/MPS equivalence checking, strict conversion, and independent feasibility
verification. The external parent construction remains attributed to BILR 2018.
The counting policy was updated on 2026-09-16; no solution values or proof claims changed.

#### Independent primal feasibility recheck (2026-09-08)

The 22 candidate vectors included in the frozen 2026-09-08 audit were
independently rechecked against their paired original MPS files. COPT 8.0.4 accepted
the complete starts and, with every model variable fixed to the submitted value,
verified **22/22 feasible at `FeasTol=IntTol=1e-9`**; the recomputed objectives matched
all 22 recorded values. The official MIPLIB GMP checker independently passed all 20
ordinary MPS models, while the two extended indicator-MPS models passed both COPT and
a solver-independent exact `Decimal` replay with zero row, indicator, bound, or
integrality violations. See the full feasibility-only report, hashes, scripts, and logs.
The separately attributed `fastxgemm` constructions have their own exact audits
in the family package. These rechecks certify
feasibility and objective values only; they do not by themselves prove novelty or
global optimality, and they do not change primal authorship.

### Dual-bound improvements over COPT 10h

The supplied COPT table used a 36,000-second time limit, 8 threads, and `RelGap=0`. It reports scalar `DualBound` values rather than dual vectors or formal certificates. For minimization, `Delta LB = GitHub LB - COPT DualBound`; a positive value is better. COPT values and deltas are approximate at the PDF's displayed precision.

| Instance | COPT 10h DualBound | GitHub global LB | Delta LB | Evidence |
|---|---:|---:|---:|---|
| [`assign1-10-4`](https://llm4mip.github.io/instances/details/assign1-10-4/source.md) | 377.444386 | 422 | +44.555614 | E |
| [`cvrpp-n16k8vrpi`](https://llm4mip.github.io/instances/details/cvrpp-n16k8vrpi/source.md) | 282.375839 | 450 | +167.624161 | E |
| [`dfn-bwin-DBE`](https://llm4mip.github.io/instances/details/dfn-bwin-DBE/source.md) | 56406.0914 | 73623.79 | +17217.6986 | E |
| [`fhnw-binschedule2`](https://llm4mip.github.io/instances/details/fhnw-binschedule2/source.md) | 2273.5 | 2428 | +154.5 | E |
| [`fhnw-binschedule0`](https://llm4mip.github.io/instances/details/fhnw-binschedule0/source.md) | 15642 | 15958 | +316 | E |
| [`fhnw-binschedule1`](https://llm4mip.github.io/instances/details/fhnw-binschedule1/source.md) | 52153 | 55158 | +3005 | E |
| [`neos-3009394-lami`](https://llm4mip.github.io/instances/details/neos-3009394-lami/source.md) | 1.92857143 | 5.5 | +3.57142857 | E |
| [`neos-2629914-sudost`](https://llm4mip.github.io/instances/details/neos-2629914-sudost/source.md) | 42387.0653 | 48180 | +5792.9347 | E |
| [`graph40-80-1rand`](https://llm4mip.github.io/instances/details/graph40-80-1rand/source.md) | -495.450445 | -7 | +488.450445 | E |
| [`graph40-40-1rand`](https://llm4mip.github.io/instances/details/graph40-40-1rand/source.md) | -68.9559386 | -9 | +59.9559386 | E |
| [`mining`](https://llm4mip.github.io/instances/details/mining/source.md) | -933493233 | -835361895.5863052144840282387439 | +98131337.41369478551597176126 | E |
| [`liu`](https://llm4mip.github.io/instances/details/liu/source.md) | 560 | 1074 | +514 | E |
| [`fastxgemm-n3r21s3t6`](https://llm4mip.github.io/instances/details/fastxgemm-n3r21s3t6/source.md) | 84 | **93** | **+9** | E |
| [`genus-g61-25`](https://llm4mip.github.io/instances/details/genus-g61-25/source.md) | -58 | -42 | +16 | E |
| [`genus-sym-g62-2`](https://llm4mip.github.io/instances/details/genus-sym-g62-2/source.md) | -54 | -40 | +14 | E |
| [`bppc6-06`](https://llm4mip.github.io/instances/details/bppc6-06/source.md) | 201 | 208 | +7 | X |
| [`neos-4360552-sangro`](https://llm4mip.github.io/instances/details/neos-4360552-sangro/source.md) | -12.0644768 | -8 | +4.0644768 | X |
| [`ns1631475`](https://llm4mip.github.io/instances/details/ns1631475/source.md) | 1659 | 11100 | +9441 | X |
| [`genus-sym-g31-8`](https://llm4mip.github.io/data/research-evidence/snapshots/8779d86/instances/genus-sym-g31-8/README.md) | -27 | -23 | +4 | X |
| [`genus-g31-8`](https://llm4mip.github.io/data/research-evidence/snapshots/8779d86/instances/genus-g31-8/README.md) | -27 | -23 | +4 | X |
| [`genus-sym-grafo5708-48`](https://llm4mip.github.io/instances/details/genus-sym-grafo5708-48/source.md) | -27 | -21 | +6 | X |
| [`circ10-3`](https://llm4mip.github.io/instances/details/circ10-3/source.md) | 141 | 242 | +101 | X |
| [`a2864-99blp`](https://llm4mip.github.io/instances/details/a2864-99blp/source.md) | -282.960474 | -257 | +25.960474 | X |
| [`ramos3`](https://llm4mip.github.io/instances/details/ramos3/source.md) | 146.482178 | 156 | +9.517822 | X |
| [`sorrell7`](https://llm4mip.github.io/instances/details/sorrell7/source.md) | -223.02692 | -210 | +13.02692 | X |
| [`cvrpb-n45k5vrpi`](https://llm4mip.github.io/instances/details/cvrpb-n45k5vrpi/source.md) | 0 | 751 | +751 | M |
| [`cvrpa-n64k9vrpi`](https://llm4mip.github.io/instances/details/cvrpa-n64k9vrpi/source.md) | 0 | 1401 | +1401 | M |
| [`fhnw-schedule-paira100`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira100/source.md) | -23.8016842 | -15.113116512593402 | +8.688567687406598 | C |
| [`fhnw-schedule-paira200`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira200/source.md) | -46.9081453 | -19.369961204645204 | +27.538184095354796 | C |
| [`fhnw-schedule-pairb200`](https://llm4mip.github.io/instances/details/fhnw-schedule-pairb200/source.md) | -51.5610835 | -19.3699612046452058100 | +32.1911222953547941900 | C |
| [`fhnw-schedule-paira400`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira400/source.md) | -95.8844179 | -36.27696674236886 | +59.60745115763114 | C |
| [`fhnw-schedule-pairb400`](https://llm4mip.github.io/instances/details/fhnw-schedule-pairb400/source.md) | -98.8384308 | -36.27696674236886 | +62.56146405763114 | C |
| [`neos-3594536-henty`](https://llm4mip.github.io/instances/details/neos-3594536-henty/source.md) | 397821.689 | 401092 | +3270.311 | C |
| [`minutedispatchstrategy`](https://llm4mip.github.io/instances/details/minutedispatchstrategy/source.md) | 3109.78686 | 3109.9034777596576 | +0.1166177596576 | C |
| [`graphdraw-mainerd`](https://llm4mip.github.io/instances/details/graphdraw-mainerd/source.md) | 31493.2257 | **31882** | **+388.7743** | E |
| [`graphdraw-opmanager`](https://llm4mip.github.io/instances/details/graphdraw-opmanager/source.md) | 56741.4457 | **58950** | **+2208.5543** | E |
| [`cmflsp40-36-2-10`](https://llm4mip.github.io/instances/details/cmflsp40-36-2-10/source.md) | 64134678.7 | 65928415.30680852 | +1793736.60680852 | N |
| [`siena1`](https://llm4mip.github.io/instances/details/siena1/source.md) | 10214130.1 | 10219502.195349596 | +5372.095349596 | N |
| [`neos-3355120-tarago`](https://llm4mip.github.io/instances/details/neos-3355120-tarago/source.md) | -11712060.9 | -11123832.676970437 | +588228.223029563 | N |
| [`nag`](https://llm4mip.github.io/instances/details/nag/source.md) | 465 | 550.5405405405405 | +85.5405405405405 | N |
| [`sing11`](https://llm4mip.github.io/instances/details/sing11/source.md) | 18776564.1 | 18853382.0323116 | +76817.9323116 | N |

The two `g31` rows remain valid lower-bound improvements: the audit confirms
the original-MPS global lower bound `-23`. They are no longer counted as global
closures because the archived `-23` points are only tolerance-feasible for the
literal decimal models.

This gives **41 evidence-backed lower-bound improvements** against the supplied COPT
10h table. Evidence codes: `E` portable/self-contained exact; `X` checked exact,
specialized exhaustive, or literature-dependent global; `M` mixed
database/computational; `C` solver-closed computational; `N` global numerical solver
bound without a proof trace; `T` tolerance-verified primal without an exact feasibility
certificate. The 2026-09-08 comparison audit
and its JSON
are a frozen 40-row snapshot; the independently proved R21 lower bound 93 imported
on 2026-09-09 is documented in the family study.

### Other bound/status improvements

The comparison baseline varies by row and is stated explicitly in the full
Chinese audit report.
Exact/certificate-backed changes are not mixed with floating-point solver
bounds or experiment-internal baseline improvements.

| Instance | Earlier value/status | Current value/status | Evidence boundary |
|---|---:|---:|---|
| `allcolor58` | incumbent 258 | **UB = LB = 42; optimal** | exact parity bound and zero-tolerance witness |
| `circ10-3` | incumbent 256 | **UB = LB = 242; optimal** | exact MPS crosswalk plus published exhaustive result |
| `liu` | strict UB 1,084; area LB 1,073 | **UB 1,082; LB 1,074** | exact witness and even-lattice argument |
| `bppc6-06` | global LB 201, later 202; exact LB 206 | **UB = LB = 208; optimal** | tight-profile CNF, checked DRAT/LRAT, and zero-tolerance witness |
| `genus-g61-25` | exact transferred LB -44 | **exact LB -42** | complete 3,803-node, 1,902-leaf exclusion tree |
| `genus-sym-g62-2` | no comparable portable exact bound | **exact LB -40** | complete catalogue and rational dual |
| `graph40-80-1rand` | feasible -7, no proof | **UB = LB = -7; optimal** | audited MPS-to-CNF reduction and checked LRAT |
| `graph40-40-1rand` | strict interval [-10,-9] | **UB = LB = -9; optimal** | audited MPS-to-CNF reduction and checked ten-cut LRAT refutation |
| `dfn-bwin-DBE` | public feasible value near 73,623.79, no proof | **UB = LB = 73,623.79; optimal** | exact spanning-tree DP, cost exclusion, and exact witness |
| `fhnw-binschedule2` | feasible 2,428, no proof | **UB = LB = 2,428; optimal** | exact endpoint clique/parity certificate and public witness |
| `fhnw-binschedule0` | public feasible 16,088, no proof | **UB = LB = 15,958; optimal** | exact interval-order path-cover bound and validated lifted witness |
| `fhnw-binschedule1` | public feasible 55,198, no proof | **UB = LB = 55,158; optimal** | exact interval-order path-cover bound and validated lifted witness |
| `fhnw-schedule-paira100` | MIPLIB headline -15.1131226682367 from a nonintegral tolerance point | **UB = LB = -15.113116512593402; solver-verified optimal** | strictification and global closure; no numerical primal improvement is claimed |
| `fhnw-schedule-paira200` | MIPLIB primal -19.2298568218154 | **UB = LB = -19.369961204645204; solver-verified optimal** | strict improvement **0.140104382829804**; audited energy cuts and independent zero-gap rerun |
| `fhnw-schedule-pairb200` | MIPLIB tolerance incumbent -19.24094384259708 | **UB = LB = -19.3699612046452058100; solver-verified optimal** | strict original-MPS witness, audited energetic cuts, independent zero-gap rerun, and Pair-A cross-formulation check |
| `fhnw-schedule-paira400` | MIPLIB headline -35.54680465280395 | **UB = LB = -36.27696674236886; solver-verified optimal** | numerical improvement **0.73016208956491**; safe release-suffix master and full-row Pair-A/Pair-B audit |
| `fhnw-schedule-pairb400` | MIPLIB headline -35.4584; public variables recompute to -35.45840605462827 | **UB = LB = -36.27696674236886; solver-verified optimal** | improvement **0.81856068774059** vs recomputed public value; two independent safe-master runs |
| `rmine14` | historical open instance; no official solution file | **strict UB -4276.1673149999999842439** | new exact-audited feasible point; portable exact LB -4310.694703815852333; global optimum open |
| `rmine15` | public strict objective -5018.819991000000004879 | **strict UB -5018.823005000000004879; portable exact LB -5042.036233392018593** | exact three-period rescheduling plus 121 pair/61 clique cuts and flow=cut certificate; global optimum open |
| `rmine21` | earlier exactly audited public ID 5 | **strict UB -10618.7507269999999491342** | improvement 1.135325 by rounded tolerance vector followed by exact 1,441,651-row replay; global optimum open |
| `rmine25` | earlier exactly audited public ID 5 | **strict UB -15541.66927699999998289011** | improvement 5.114768000000006832 by rounded tolerance vector followed by exact 2,953,849-row replay; global optimum open |
| `sing11` | archived COPT 10h PDF-only LB 18,776,564.1 | **locally reproducible solver LB 18,853,382.0323116** | improves the finite-precision historical value by about 76,817.9; strict UB 19,108,639.4603941927675439822; no portable lower-bound certificate; global optimum open |
| `sing17` | MIPLIB headline 36,161,699.378832512 | **strict UB 36,161,699.3779386893546367410** | decrease 0.000893822645 with the identical integer pattern; continuous numerical polishing only, not a meaningful primal discovery; global optimum open |
| `neos-5266653-tugela` | MIPLIB tolerance incumbent 65,505.2005752763 | **strict UB 65,257.573990387** | three-vehicle-block LNS, exact continuous repair, and two independent zero-tolerance original-MPS audits; global optimum open |
| `supportcase39` | public feasible -1,085,080.906934894484 | **strict UB -1,085,083.856820570460** | exact-validated 11x11 Gaussian-boundary block search |
| `bley_xs1noM` | MIPLIB incumbent 3,873,690.77 | **strict UB 3,855,895.86; same-budget numerical LB +554.6058** | exact sibling transfer; 349-row equivalent Big-M tightening and conditional/local proofs; global optimum open |
| `cvrpb-n45k5vrpi` | MIPLIB incumbent 775 | **UB = LB = 751; optimal (mixed evidence)** | exact MPS projection, CVRPLIB five-route optimum, and terminal Gurobi exclusion for at least six routes; no portable lower-bound trace |
| `cvrpa-n64k9vrpi` | MIPLIB incumbent 1,617 | **UB = LB = 1,401; optimal (mixed evidence)** | exact indicator-MPS projection and witness; CVRPLIB fixed-nine optimum; terminal route-count exclusions; exact rational bound for 17+ routes |
| `nj1` | current MIPLIB `no_solution` | **strict UB 382.0606208032** | tree/compound search, 21 pair, 39 anchor-fixed triple, and 67 anchor-fixed quad COPT closures, plus a zero-tolerance original-MPS witness |
| `nj2` | current MIPLIB `no_solution` | **strict UB 382.0606208032** | exact `nj1 <-> nj2` lift, local-neighborhood closures, and zero-tolerance original-MPS witness |
| `nj3` | current MIPLIB `no_solution` | **strict UB 382.0606208032** | coefficient-level `nj2 -> nj3` projection, label-anchor reconstruction, and zero-tolerance original-MPS witness |
| `ns2122698` | official incumbent 68,750 | **strict interval [62,785.565316, 68,750]** | exact repaired incumbent and `Fraction` LP dual certificate |
| `scpl4` | public UB 259; no comparable portable bound | **portable strict interval [214, 259]** | complete 69-node target-213 branch/dual certificate and optimizer-free replay; terminal COPT exclusion corroborates |
| `mining` | historical MIPLIB 2010 LP -949,724,584.696851 | **strict LB -835,361,895.5863052144840282387439** | exact Lagrangian/path-DP replay; comparison is historical, not a claim about a current unpublished dual bound |
| `ns1905797` | current MIPLIB `no_solution` | **strict UB 13.98258** | actual serialized solution reparsed with `Fraction`; 51,884 original rows checked at zero tolerance |
| `neos-3594536-henty` | official UB 401,223 | **OPT = 401,092 (computational)** | exact component/parity reduction, full original-MPS audit, and two zero-gap MILP runs |
| `neos-4360552-sangro` | exact feasible -8, no proof | **UB = LB = -8; optimal** | exact active-layer quotient, A=9 relaxed infeasibility, and exact original-MPS witness audit |
| `ns1631475` | feasible 11,100, no proof | **UB = LB = 11,100; optimal** | original-MPS ring recovery, exact cyclic-cutwidth enumeration, and audited witness |
| `neos-4355351-swalm` | strict feasible 33.45763, no proof | **UB = LB = 33.45763; optimal** | exact state-expanded Steiner DP and zero-violation original-MPS witness |
| `minutedispatchstrategy` | official feasible 3,109.903477759654, no proof; current page `open` | **UB = LB = 3,109.9034777596576 (repository computational closure)** | strict `1e-9` primal audit and zero-gap Gurobi branch-and-bound; not yet incorporated into or confirmed by MIPLIB |
| `neos-2978205-isar` | public incumbent -11.925808687, no proof | **UB = LB = -11.925808687; repository computational closure** | exact 40-type symmetry quotient and lift, matching numerical quotient bounds, and zero-violation original-MPS audit; no portable formal lower-bound trace |
| `dws012-02` | MIPLIB v36 incumbent 119893.31070966377 | **strict UB 119443.31072434435; global LB 23459.58492171858** | sibling-design transplant, continuous recourse repair, and independent original-MPS audit; global optimum open |
| `core4284-1064` | public UB 1062; no comparable portable certificate archived | **portable strict interval [1055, 1062]** | exact set-cover reduction, original-MPS witness, and independently checkable dual certificate |
| `pb-grow22` | public UB -449536 | **strict interval [-449546, -449536]** | exact 17,909-count-variable symmetry quotient; lower endpoint is a numerical solver bound without a portable proof trace |
| `ivu06` | public duty-scheduling incumbent | **portable strict interval [135.900242315, 142.864331576]** | exact rational row-dual certificate checked against all 787,239 columns and exact-cover witness audit |
| `core4872-1529` | public UB 1530; no comparable portable certificate archived | **portable strict interval [932, 1530]** | independently replayed disjoint-row-packing certificate and original-MPS witness audit |
| `scpj4scip` | exact LP/integrality LB 105 | **strict LB 107; UB 128** | independently replayed branch/dual certificates for targets 105 and 106 |
| `scpk4` | MIPLIB open; public UB 318 | **strict LB 283; UB 318** | exact domination reduction and independently replayed integer-dual branch certificate |
| `comp12-2idx` | solver LB 131 | **solver LB 165** | global floating-point branch-and-cut bound |
| `milo-v13-4-3d-4-0` | solver LB 217,809.698264445 | **solver LB 221,230.41433552347** | global floating-point branch-and-cut bound |
| `graphdraw-mainerd` | historical solver LB 31,769 | **exact LB 31,882** | original-MPS geometric projection and complete rational certificates; improvement 113 |
| `fastxgemm-n3r21s3t6` | global LB 84; public UB 4111 | **LB 93; external-derived UB 2147** | project LB93 proof; BILR-derived UB is not our primal contribution |
| `fastxgemm-n3r22s4t6` | global LB 84; public UB 3102 | **LB 90; external-derived UB 1150** | project LB90 proof; BILR-derived UB is not our primal contribution |
| `fastxgemm-n3r23s5t6` | global LB 84; public UB 3090 | **LB 90; BILR-2018 UB 153** | project LB90 proof; published external UB is not our primal contribution |
| `supportcase30` | partial coverage 979/1,024 | **987/1,024** | independently checked near-feasible point, not an original-MPS bound |

Additional controller campaigns materially improved their own short-run
baselines for `gsvm2rl11`, `nag`, `siena1`, `neos-3355120-tarago`, and the
dual bound of `n3700`. `neos-5045105-creuse` improved both observed solver
bounds, but its incumbent still lacks strict independent validation. Exact
numbers and run identifiers are in the full audit report.

New global status conclusions without necessarily changing an incumbent are:
`assign1-10-4`, `cvrpp-n16k8vrpi`, `neos-3009394-lami`,
`neos-2629914-sudost`, `dfn-bwin-DBE`, `fhnw-binschedule2`,
`fhnw-binschedule0`, `fhnw-binschedule1`, the three archived genus formulations, `a2864-99blp`,
`neos-4360552-sangro`, `ns1631475`, `graph40-40-1rand`, `neos-4355351-swalm`,
`cvrpb-n45k5vrpi`, and `cvrpa-n64k9vrpi`
are proved optimal;
`fhnw-binpack4-58` and `pythago7825` are
proved infeasible. `neos-3594536-henty` is additionally closed computationally
at 401,092 by two zero-gap MILP runs on an exact structural reduction;
`neos-2978205-isar` is closed computationally at -11.925808687 by an exact
symmetry quotient, matching numerical bounds, a constructive lift, and an
original-MPS audit; and `minutedispatchstrategy` has a repository-side
computational closure at 3,109.9034777596576 from a strict zero-gap Gurobi run.
The latter two official MIPLIB pages remain `open`. All five
`fhnw-schedule-pair` formulations are
closed computationally by audited interval-capacity strengthening or safe
release-suffix relaxations; they correspond to three underlying datasets.
`cvrpb-n45k5vrpi` and `cvrpa-n64k9vrpi` are closed by mixed exact, database,
and computational arguments as described above. The
evidence levels are shown in the authoritative table above.

## Results at a glance

The bounds below are the best values obtained or independently certified in this repository; they are not claims about the current official MIPLIB leaderboard unless explicitly stated.

| Instance | Best verified result | Best bound / certificate | Status of this study |
|---|---:|---:|---|
| [`gmut-76-40`](https://llm4mip.github.io/instances/details/gmut-76-40/source.md) | **-14,169,477.7859 (strict repaired)** | **-14,171,086.31587 (solver)** | Exact-decimal primal audit; 0.0114% numerical gap; global optimum open |
| [`dws012-01`](https://llm4mip.github.io/instances/details/dws012-01/source.md) | **82,030.5522222395466198 (`1e-9` feasible)** | **44,641.72316928 (solver)** | Fixed-design recourse optimum and exact projection blueprint; 45.5792% numerical gap; global optimum open |
| [`core2586-950`](https://llm4mip.github.io/instances/details/core2586-950/source.md) | **944 (strict)** | **937 (solver)** | Exact set-cover reduction `OPT = 87 + OPT(hard)`; 0.7415% numerical gap; global optimum open |
| [`pb-gfrd-pnc`](https://llm4mip.github.io/instances/details/pb-gfrd-pnc/source.md) | **8,844 (strict)** | **8,566 (solver)** | Exact identical-column quotient removes 9,944 variables; 3.1434% numerical gap; global optimum open |
| [`ger50-17-ptp-pop-3t`](https://llm4mip.github.io/instances/details/ger50-17-ptp-pop-3t/source.md) | **5,224.5144 (strict)** | **5,183.93592586653 (solver)** | Exact flow scaling; conflicting Gurobi 13 zero-gap output rejected; 0.7767% numerical gap; global optimum open |
| [`tokyometro`](https://llm4mip.github.io/instances/details/tokyometro/source.md) | **8,263.1 (strict)** | **7,117.5 (solver)** | Translation and impossible-direction audit; 13.864% numerical gap; global optimum open |
| [`neos-2978205-isar`](https://llm4mip.github.io/instances/details/neos-2978205-isar/source.md) | **-11.925808687** | **-11.925808687** | **Optimal, computational global conclusion**; exact symmetry quotient and lift with no portable formal lower-bound trace |
| [`dws012-02`](https://llm4mip.github.io/instances/details/dws012-02/source.md) | **119443.31072434435 (new strict incumbent)** | **23459.58492171858** | Sibling-design transplant improves MIPLIB v36 by **449.99998531942**; global optimum open |
| [`core4284-1064`](https://llm4mip.github.io/instances/details/core4284-1064/source.md) | **1062** | **1055 (portable)** | Exact set-cover reduction and independently checked dual certificate; global optimum open |
| [`pb-grow22`](https://llm4mip.github.io/instances/details/pb-grow22/source.md) | **-449536** | **-449546 (solver)** | Exact symmetry quotient; numerical 10-unit interval without portable cutoff proof; global optimum open |
| [`ivu06`](https://llm4mip.github.io/instances/details/ivu06/source.md) | **142.864331576** | **135.900242315 (portable)** | Exact rational dual checked against all columns; global optimum open |
| [`core4872-1529`](https://llm4mip.github.io/instances/details/core4872-1529/source.md) | **1530** | **932 (portable)** | Independently replayed disjoint-row-packing certificate; global optimum open |
| [`ns1828997`](https://llm4mip.github.io/instances/details/ns1828997/source.md) | **8** | no new lower-bound-8 certificate | Exact 375-choice projection and cutoff-7 CNF; exact search remains unknown |
| [`neos-3634244-kauru`](https://llm4mip.github.io/instances/details/neos-3634244-kauru/source.md) | **1398.0156859 (strict)** | no new certified global bound | Equitable-minimax-clustering recovery; no incumbent improvement claimed |
| [`gmut-76-50`](https://llm4mip.github.io/instances/details/gmut-76-50/source.md) | **-14171397.8275 (strict)** | no new certified global bound | Public lower-looking witness is nonintegral; no incumbent improvement claimed |
| [`neos-3355323-arnon`](https://llm4mip.github.io/instances/details/neos-3355323-arnon/source.md) | no feasible witness | no infeasibility certificate | Exact order-CSP/CNF search remains unknown |
| [`assign1-10-4`](https://llm4mip.github.io/instances/details/assign1-10-4/source.md) | 422 | 422 | **Optimal, exact certificate** |
| [`fhnw-binpack4-58`](https://llm4mip.github.io/instances/details/fhnw-binpack4-58/source.md) | — | geometric contradiction | **Infeasible, exact certificate** |
| [`cvrpp-n16k8vrpi`](https://llm4mip.github.io/instances/details/cvrpp-n16k8vrpi/source.md) | 450 | 450 | **Optimal, exact dynamic program** |
| [`cvrpb-n45k5vrpi`](https://llm4mip.github.io/instances/details/cvrpb-n45k5vrpi/source.md) | **751 (new strict incumbent)** | **751** | **Optimal, mixed database/computational evidence**; no portable exact lower-bound trace |
| [`cvrpa-n64k9vrpi`](https://llm4mip.github.io/instances/details/cvrpa-n64k9vrpi/source.md) | **1,401 (new strict incumbent)** | **1,401** | **Optimal, mixed database/computational evidence**; exact MPS projection and rational 17+ bound, but no portable complete lower-bound trace |
| [`nj1`](https://llm4mip.github.io/instances/details/nj1/source.md) | **382.0606208032 (improved first strict incumbent)** | no new nontrivial strict global lower bound | Tree/compound search, 21 pair, 39 anchor-fixed triple, and 67 anchor-fixed quad closures, plus a zero-tolerance audit; global optimum open |
| [`nj2`](https://llm4mip.github.io/instances/details/nj2/source.md) | **382.0606208032 (improved first strict incumbent)** | no new nontrivial strict global lower bound | Exact lift, local-neighborhood closures, and zero-tolerance audit; global optimum open |
| [`nj3`](https://llm4mip.github.io/instances/details/nj3/source.md) | **382.0606208032 (first strict incumbent)** | no new nontrivial strict global lower bound | Exact `nj2 -> nj3` projection, label anchoring, local-neighborhood closures, and zero-tolerance audit; global optimum open |
| [`ns2122698`](https://llm4mip.github.io/instances/details/ns2122698/source.md) | **68,750 (strict repair)** | **62,785.565316 (strict)** | Exact primal/dual interval; global optimum open |
| [`scpl4`](https://llm4mip.github.io/instances/details/scpl4/source.md) | **259** | **214 (portable strict)** | Complete target-213 exact branch/dual replay; COPT terminal exclusion corroborates; global optimum open |
| [`ns1905797`](https://llm4mip.github.io/instances/details/ns1905797/source.md) | **13.98258 (new strict incumbent)** | **12.38858 (COPT, numerical)** | Serialized file passes zero-tolerance Fraction audit; 11.40% numerical gap; global optimum open |
| [`mining`](https://llm4mip.github.io/instances/details/mining/source.md) | **-833,589,149.2736538586882046** | **-835,361,895.5863052144840282387439 (strict)** | Exact certified interval; 0.2126642740% gap; global optimum open |
| [`z26`](https://llm4mip.github.io/instances/details/z26/source.md) | **-1,198** | **-1,646 (strict)** | Exact MPS-to-MIS interval; global optimum open |
| [`polygonpack4-7`](https://llm4mip.github.io/instances/details/polygonpack4-7/source.md) | **-51,837,707.95034043267785954996 (strict repair)** | no new global lower bound | Full submitted-MPS geometry audit; no strict incumbent improvement; global optimum open |
| [`polygonpack4-15`](https://llm4mip.github.io/instances/details/polygonpack4-15/source.md) | **-63,613,612.411253203798895776945039... (strict repair)** | no new global lower bound | Exact recovered geometry, radius/object neighborhoods and mask screening; no MIPLIB headline improvement; global optimum open |
| [`polygonpack5-15`](https://llm4mip.github.io/instances/details/polygonpack5-15/source.md) | **-55,494,687.647606651289167114364938... (strict repair)** | no new global lower bound | Improves the only audited official literal-zero solution but not the MIPLIB tolerance headline; global optimum open |
| [`set3-09`](https://llm4mip.github.io/instances/details/set3-09/source.md) | **176497.152425682499961401493852... (strict repair)** | no new certified global bound | BOM-aware Decimal reconstruction and period/item/Hamming neighborhoods; global optimum open |
| [`neos-5266653-tugela`](https://llm4mip.github.io/instances/details/neos-5266653-tugela/source.md) | **65,257.573990387 (new strict incumbent)** | no new certified global bound | Three-vehicle-block LNS and two exact original-MPS audits; improves MIPLIB by 247.6265848893; global optimum open |
| [`neos-3691541-lonja`](https://llm4mip.github.io/instances/details/neos-3691541-lonja/source.md) | **0.0918239856 (strict)** | no new certified global bound | Exact subset witnesses plus complete-hint CP-SAT; public lower-valued pattern fails zero-tolerance feasibility; global optimum open |
| [`dfn-bwin-DBE`](https://llm4mip.github.io/instances/details/dfn-bwin-DBE/source.md) | **73,623.79** | **73,623.79** | **Optimal, exact spanning-tree DP and cost exclusion** |
| [`fhnw-binschedule2`](https://llm4mip.github.io/instances/details/fhnw-binschedule2/source.md) | **2,428** | **2,428** | **Optimal, exact endpoint clique/parity certificate** |
| [`fhnw-binschedule0`](https://llm4mip.github.io/instances/details/fhnw-binschedule0/source.md) | **15,958** | **15,958** | **Optimal, exact interval-order path-cover certificate** |
| [`fhnw-binschedule1`](https://llm4mip.github.io/instances/details/fhnw-binschedule1/source.md) | **55,158** | **55,158** | **Optimal, exact interval-order path-cover certificate** |
| [`fhnw-schedule-paira100`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira100/source.md) | **-15.113116512593402 (strict)** | **-15.113116512593402 (Gurobi + audited valid cuts)** | **Computational optimum**; official lower headline is nonintegral, so no numerical primal improvement is claimed |
| [`fhnw-schedule-paira200`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira200/source.md) | **-19.369961204645204 (new strict incumbent)** | **-19.369961204645204 (Gurobi + audited valid cuts)** | **Computational optimum**; independent rerun and original-MPS audit |
| [`fhnw-schedule-pairb200`](https://llm4mip.github.io/instances/details/fhnw-schedule-pairb200/source.md) | **-19.3699612046452058100 (new strict incumbent)** | **-19.3699612046452058100 (Gurobi + audited valid cuts)** | **Computational optimum**; independent rerun and Pair-A cross-check, no portable formal lower-bound proof |
| [`fhnw-schedule-paira400`](https://llm4mip.github.io/instances/details/fhnw-schedule-paira400/source.md) | **-36.27696674236886 (new strict incumbent)** | **-36.27696674236886 (safe suffix master)** | **Computational optimum**; two master runs and Pair-A/Pair-B full-row audits |
| [`fhnw-schedule-pairb400`](https://llm4mip.github.io/instances/details/fhnw-schedule-pairb400/source.md) | **-36.27696674236886 (new strict incumbent)** | **-36.27696674236886 (independent safe suffix master)** | **Computational optimum**; two safe runs, cross-formulation audit, invalid old cuts explicitly rejected |
| [`rmine11`](https://llm4mip.github.io/instances/details/rmine11/source.md) | **-2508.404143999999991662 (strict)** | **-2521.353274311517894 (portable exact)** | 394 pair, 70 clique and 5 genuine triple-cover cuts plus flow=cut certificate; global optimum open |
| [`rmine13`](https://llm4mip.github.io/instances/details/rmine13/source.md) | **-3495.3706609999999806509 (strict repair)** | **-3504.689959073912780 (portable exact)** | Rounded public tolerance vector and closure flow=cut certificate; structured neighborhoods tested; global optimum open |
| `rmine14` | **-4276.1673149999999842439 (new strict incumbent)** | **-4310.694703815852333 (portable exact)** | Historical open instance; exact Decimal primal audit and closure flow=cut replay; global optimum open |
| [`rmine15`](https://llm4mip.github.io/instances/details/rmine15/source.md) | **-5018.823005000000004879 (new strict incumbent)** | **-5042.036233392018593 (portable exact)** | 34-block exchange; 121 pair and 61 clique cuts; exact primal and flow=cut audits; global optimum open |
| [`rmine21`](https://llm4mip.github.io/instances/details/rmine21/source.md) | **-10618.7507269999999491342 (strict repair)** | **-10679.232567260660741 (portable exact)** | Exact 1,441,651-row primal replay and closure flow=cut certificate; global optimum open |
| [`rmine25`](https://llm4mip.github.io/instances/details/rmine25/source.md) | **-15541.66927699999998289011 (strict repair)** | **-15667.918862520611901 (portable exact)** | Exact 2,953,849-row primal replay and cross-host closure certificate verification; global optimum open |
| [`neos-3594536-henty`](https://llm4mip.github.io/instances/details/neos-3594536-henty/source.md) | **401,092** | **401,092 (Gurobi/COPT)** | **Computational optimum**; exact primal audit, no portable exact lower-bound certificate |
| [`xmas10-2`](https://llm4mip.github.io/instances/details/xmas10-2/source.md) | -497 (497 cells) | 511 cells official; 515 study solver | Best known path reproduced; extensive cell-projection/LNS search; global optimum open |
| [`neos-4533806-waima`](https://llm4mip.github.io/instances/details/neos-4533806-waima/source.md) | 4,870 (exact audit) | 3,956 (solver) | Exact aggregation and path-component LNS completed; no improvement; global optimum open |
| [`t1722`](https://llm4mip.github.io/instances/details/t1722/source.md) | 108,953 (strict) | no new bound | Exact connected exchanges through five blocks and association-guided repair completed; global optimum open |
| [`bab3`](https://llm4mip.github.io/instances/details/bab3/source.md) | -656,214.95420 (strict) | no new bound | Exact fixed-unassigned 224-block categorical neighborhood closed; global optimum open |
| [`lr1dr02vc05v8a-t360`](https://llm4mip.github.io/instances/details/lr1dr02vc05v8a-t360/source.md) | 123,046.81611861245 (strict normalized) | no new bound | Route RVND/ILS and capacity-preserving compound exchanges tested; global optimum open |
| [`neos-3009394-lami`](https://llm4mip.github.io/instances/details/neos-3009394-lami/source.md) | 5.5 | 5.5 | **Optimal, exact Hall/matching certificate** |
| [`neos-2629914-sudost`](https://llm4mip.github.io/instances/details/neos-2629914-sudost/source.md) | 48,180 | 48,180 | **Optimal, exact QAP/cut-enumeration certificate** |
| [`allcolor58`](https://llm4mip.github.io/instances/details/allcolor58/source.md) | **42** | **42** | **Optimal, exact parity certificate and validated witness** |
| [`graph40-80-1rand`](https://llm4mip.github.io/instances/details/graph40-80-1rand/source.md) | **-7** | **-7** | **Optimal, original-MPS/CNF/LRAT certificate** |
| [`bppc6-06`](https://llm4mip.github.io/instances/details/bppc6-06/source.md) | **208** | **208** | **Optimal, tight-profile CNF/LRAT certificate and exact witness** |
| [`neos-4360552-sangro`](https://llm4mip.github.io/instances/details/neos-4360552-sangro/source.md) | **-8** | **-8** | **Optimal, exact active-layer quotient and A=9 relaxed infeasibility** |
| [`ns1631475`](https://llm4mip.github.io/instances/details/ns1631475/source.md) | **11,100** | **11,100** | **Optimal, exact cyclic-cutwidth enumeration and audited witness** |
| [`neos-4355351-swalm`](https://llm4mip.github.io/instances/details/neos-4355351-swalm/source.md) | **33.45763** | **33.45763** | **Optimal, exact state-Steiner DP and zero-violation witness** |
| [`minutedispatchstrategy`](https://llm4mip.github.io/instances/details/minutedispatchstrategy/source.md) | **3,109.9034777596576** | **3,109.9034777596576 (Gurobi)** | **Repository computational closure; official page still `open`**; strict primal audit, not yet incorporated into or confirmed by MIPLIB, and no portable exact lower-bound certificate |
| [`shs1042`](https://llm4mip.github.io/instances/details/shs1042/source.md) | **11,070.7016616034 (strict repair)** | **10,905.7397762548 (solver)** | 1.4901% local reproducible gap; article partition and truck-radius-2 neighborhoods closed; global optimum open |
| [`sing5`](https://llm4mip.github.io/instances/details/sing5/source.md) | **18,778,435.60767737 (strict)** | **18,462,676.77864 (locally reproducible solver LB; 1.6815% gap)** | Imported run improves the prior local LB by 19,778.272826703; archived PDF-only LB 18,605,207.3 remains stronger; runtime metadata is inconsistent; global optimum open |
| [`sing11`](https://llm4mip.github.io/instances/details/sing11/source.md) | **19,108,639.4603941927675439822 (strict repair)** | **18,853,382.0323116 (solver; 1.3358% gap)** | 1,200 s root-cut LB improves archived PDF-only LB by about 76,817.9; 74/74 blocks and 6 selected groups closed conditionally; global optimum open |
| [`sing17`](https://llm4mip.github.io/instances/details/sing17/source.md) | **36,161,699.3779386893546367410 (strict numerical polish)** | **35,556,219.47983733 (locally reproducible solver LB; 1.6744% gap)** | Same integer pattern and only 0.000893823 lower; 50/50 blocks closed conditionally; archived PDF-only LB 35,599,182.4 is stronger; global optimum open |
| [`scpj4scip`](https://llm4mip.github.io/instances/details/scpj4scip/source.md) | **128** | **107 (strict)** | Exact branch/dual certificates improved the lower bound; global optimum open; experiments paused |
| [`scpk4`](https://llm4mip.github.io/instances/details/scpk4/source.md) | **318** | **283 (strict)** | Exact domination and independently replayed target-282 branch/dual certificate; global optimum open |
| [`graphdraw-opmanager`](https://llm4mip.github.io/instances/details/graphdraw-opmanager/source.md) | **99,445.5** | **58,950 (exact global certificate)** | New global geometric proof; historical four-rectangle local exclusion remains separate; global optimum open |
| [`milo-v12-6-r1-75-1`](https://llm4mip.github.io/instances/details/milo-v12-6-r1-75-1/source.md) | **1,153,756.398205675** | **1,125,907.0416245167 (solver)** | 2.4138% numerical gap; 5,236 fixed-topology tests; global optimum open |
| [`comp12-2idx`](https://llm4mip.github.io/instances/details/comp12-2idx/source.md) | 277 | **165 (solver)** | Feasible; global optimum open; prior radius-10 local result retained |
| [`dano3mip`](https://llm4mip.github.io/instances/details/dano3mip/source.md) | 664.020833333333 | 578.2171855753 | Feasible; global optimum open |
| [`cdc7-4-3-2`](https://llm4mip.github.io/instances/details/cdc7-4-3-2/source.md) | -307 | -381 | Feasible; all exchanges through 4→5 ruled out |
| [`bley_xs1`](https://llm4mip.github.io/instances/details/bley_xs1/source.md) | 3,855,895.86 | 3,532,608.740610 | Feasible; global optimum open |
| [`bley_xs1noM`](https://llm4mip.github.io/instances/details/bley_xs1noM/source.md) | **3,855,895.86 (strict incumbent)** | **3,344,924.0428 (solver, 720 s)** | Equivalent Big-M strengthening improves same-budget numerical bound by 554.6058; global optimum open |
| [`s82`](https://llm4mip.github.io/instances/details/s82/source.md) | **-33.7970576238223 (strict public point)** | exact structural bound **max sum(A8)=36** | Full objective open; high-level acceptance count globally optimal and line 4 conditionally optimal |
| [`cmflsp40-36-2-10`](https://llm4mip.github.io/instances/details/cmflsp40-36-2-10/source.md) | **66,452,236.4536 (strict repair)** | **65,928,415.3068 (solver)** | 985 exact item/period neighborhoods closed; 0.7883% global gap; no strict primal improvement |
| [`datt256`](https://llm4mip.github.io/instances/details/datt256/source.md) | no feasible point | local infeasibility certificates | Global feasibility open |
| [`supportcase30`](https://llm4mip.github.io/instances/details/supportcase30/source.md) | no feasible point; best partial **987/1,024** | 37 covering rows remain | Global feasibility open |
| [`milo-v13-4-3d-4-0`](https://llm4mip.github.io/instances/details/milo-v13-4-3d-4-0/source.md) | 358,152.26219370891 | **221,230.41433552347 (solver)** | Same verified design; prior member-radius-7 result retained; global optimum open |
| [`gsvm2rl9`](https://llm4mip.github.io/instances/details/gsvm2rl9/source.md) | 7,438.181167767967 (strict) | 2,289.659530409 | Feasible; no official-target improvement within `z` radius 8; global optimum open |
| [`gsvm2rl11`](https://llm4mip.github.io/instances/details/gsvm2rl11/source.md) | 18,539.12716192643 (strict) | 2,096.755457820071 | Feasible; sparse-exchange prototypes tested; global optimum open |
| [`n3700`](https://llm4mip.github.io/instances/details/n3700/source.md) | 1,247,295 (strict) | 1,063,103.147061621 | Feasible; fixed-charge/network repair tested; global optimum open |
| [`siena1`](https://llm4mip.github.io/instances/details/siena1/source.md) | 10,449,008.9 (verified @ `1e-9`) | 10,219,502.195349596 | Feasible; structure-specific decomposition attempts tested; global optimum open |
| [`neos-3355120-tarago`](https://llm4mip.github.io/instances/details/neos-3355120-tarago/source.md) | -11,110,906.689290019 (verified @ `1e-9`) | -11,123,832.676970437 | Feasible; incumbent-centered binary exchange attempted; 0.1163% gap remains |
| [`liu`](https://llm4mip.github.io/instances/details/liu/source.md) | **1,082 (new strict solution)** | 1,074 (area + even-lattice certificate) | Feasible; target-1,080 critical-path study closes two restricted neighborhoods, but global optimum remains open |
| [`eva1aprime5x5opt`](https://llm4mip.github.io/instances/details/eva1aprime5x5opt/source.md) | -17.94807560443689 (strict) | -458.919072061 | Feasible; no `1e-6` improvement within bit radius 8; global optimum open |
| [`ramos3`](https://llm4mip.github.io/instances/details/ramos3/source.md) | 186 | 156 (covering-code bound) | Feasible; strict local optimality proved to bit radius 7; global optimum open |
| [`graphdraw-mainerd`](https://llm4mip.github.io/instances/details/graphdraw-mainerd/source.md) | 38,842 (exact reconstruction) | **31,882 (exact global certificate)** | New global geometric proof; historical six-rectangle local exclusion remains separate; global optimum open |
| [`sorrell7`](https://llm4mip.github.io/instances/details/sorrell7/source.md) | -198 (code size 198) | -210 published; -216 study solver | Feasible; any improvement must change at least 27 bits; global optimum open |
| [`neos-5045105-creuse`](https://llm4mip.github.io/instances/details/neos-5045105-creuse/source.md) | 20.571410408673 (Gurobi-accepted) | 19.932229270717 | Feasible under solver tolerances; combined observed gap 3.1071%; strict verification and global optimum open |
| [`nag`](https://llm4mip.github.io/instances/details/nag/source.md) | 930 (verified @ `1e-9`) | 550.540540540541 | Feasible under the stated tolerance; global optimum open |
| [`fastxgemm-n3r21s3t6`](https://llm4mip.github.io/instances/details/fastxgemm-n3r21s3t6/source.md) | **2,147 (external-derived; strictly verified)** | **93** | Strict interval `[93,2147]`; LB is our proof, UB is excluded from our primal count; global optimum open |
| [`fastxgemm-n3r22s4t6`](https://llm4mip.github.io/instances/details/fastxgemm-n3r22s4t6/source.md) | **1,150 (external-derived; strictly verified)** | **90** | Strict interval `[90,1150]`; LB is our proof, UB is excluded from our primal count; global optimum open |
| [`fastxgemm-n3r23s5t6`](https://llm4mip.github.io/instances/details/fastxgemm-n3r23s5t6/source.md) | **153 (BILR 2018; strictly verified)** | **90** | Strict interval `[90,153]`; LB is our proof, UB is excluded from our primal count; global optimum open |
| [`circ10-3`](https://llm4mip.github.io/instances/details/circ10-3/source.md) | **242** | 242 published | **Optimal, exact MPS crosswalk + published exhaustive result** |
| [`genus-sym-g31-8`](https://llm4mip.github.io/data/research-evidence/snapshots/8779d86/instances/genus-sym-g31-8/README.md) | -23 candidate (native genus 3; `1e-15` literal-MPS residual) | **-23 exact lower bound** | Native graph optimum established; exact-decimal MPS optimum open pending a zero-tolerance witness |
| [`genus-g31-8`](https://llm4mip.github.io/data/research-evidence/snapshots/8779d86/instances/genus-g31-8/README.md) | -23 candidate (native genus 3; `1e-15` literal-MPS residual) | **-23 exact lower bound** | Same graph and lower bound; exact-decimal MPS optimum open pending a zero-tolerance witness |
| [`genus-sym-grafo5708-48`](https://llm4mip.github.io/instances/details/genus-sym-grafo5708-48/source.md) | **-21 (genus 4)** | -21 exhaustive result | **Optimal, specialized exact exhaustive computation**; no standalone proof trace |
| [`graph40-20-1rand`](https://llm4mip.github.io/instances/details/graph40-20-1rand/source.md) | -15 (15 cuts) | -15 published, graph identity not certified | Feasible; global optimality not locally certified |
| [`supportcase39`](https://llm4mip.github.io/instances/details/supportcase39/source.md) | **-1,085,083.856820570460** | -1,085,325.230699 root | **New strict incumbent** from Gaussian-boundary block search; global optimum open |
| [`ex1010-pi`](https://llm4mip.github.io/instances/details/ex1010-pi/source.md) | 233 | 224 solver | Exact kernelization; global optimum open |
| [`f2000`](https://llm4mip.github.io/instances/details/f2000/source.md) | 1,810 | 1,332 root | Feasible minimum-prime-implicant witness; global optimum open |
| [`graph40-40-1rand`](https://llm4mip.github.io/instances/details/graph40-40-1rand/source.md) | **-9 (9 cuts)** | **-9** | **Optimal, original-MPS/CNF/LRAT certificate** |
| [`genus-g61-25`](https://llm4mip.github.io/instances/details/genus-g61-25/source.md) | -40 (genus 10; MPS tolerance `1e-6`) | **-42 (exact; genus ≥9)** | Complete 44-face exclusion; 42-face target unresolved |
| [`genus-sym-g62-2`](https://llm4mip.github.io/instances/details/genus-sym-g62-2/source.md) | -38 (MPS tolerance `1e-6`) | **-40 (exact)** | Complete short-face catalogue and rational dual; optimum open |
| [`d20200`](https://llm4mip.github.io/instances/details/d20200/source.md) | 12,237 | 12,232 solver; 12,230 independently exact | Custom tree incomplete: 33 pending subtrees; no new bound |
| [`neos-3603137-hoteo`](https://llm4mip.github.io/instances/details/neos-3603137-hoteo/source.md) | no feasible point | CP and SAT UNKNOWN | Global feasibility open; no UNSAT proof |
| [`pythago7825`](https://llm4mip.github.io/instances/details/pythago7825/source.md) | — | published UNSAT theorem | **Infeasible, exact encoding/core crosswalk + published theorem**; proof archive not replayed locally |
| [`a2864-99blp`](https://llm4mip.github.io/instances/details/a2864-99blp/source.md) | **-257** | -257 published theorem | **Optimal, exact geometry crosswalk + published theorem**; theorem computation not replayed locally |

All minimization objectives use the signs present in the original MPS. For `cdc7-4-3-2`, objective `-307` represents a code of size 307.

## Latest studies and full-framework trials

The September 8 `sing` family study
covers all three currently open siblings. `sing11` raises the locally
reproducible lower bound to **18,853,382.0323116**, about 76,817.9 above the
archived COPT 10-hour PDF value. `sing5` closes all 68 one-block and six
selected multi-block neighborhoods conditionally; `sing11` closes all 74
one-block and six selected group neighborhoods; `sing17` closes all 50
one-block neighborhoods and isolates most LP fractionality in blocks 15/16.
The `sing17` objective decrease of about 0.000893823 keeps the same integer
pattern and is reported only as continuous numerical polishing. None of the
three global gaps is closed, so all remain open.

The latest `shs1042` package recovers 400 article networks and eight truck
networks. It strictly repairs the public solution at **11,070.7016616034**,
raises the locally reproducible full-model lower bound to **10,905.7397762548**,
and exactly rules out any `1e-5` improvement within categorical Hamming radius
two of the 1,728 small-domain truck decisions. Joint reoptimization of all
452,077 article integers also closes at the incumbent when the truck plan is
fixed. These results are conditional/local; global optimality remains open.

Two other recent packages close one instance exactly and one computationally.
[`neos-4355351-swalm`](https://llm4mip.github.io/instances/details/neos-4355351-swalm/source.md) reduces to a 10,531-state,
four-terminal directed Steiner problem with forbidden turns; exact integer-cost
subset DP and a zero-violation MPS witness meet at **33.45763**.
[`minutedispatchstrategy`](https://llm4mip.github.io/instances/details/minutedispatchstrategy/source.md) exposes six primary
binary schedules across 1,440 minutes and has a repository-side numerical
closure from Gurobi at **3,109.9034777596576** while its official MIPLIB status
remains `open`.  A nominally lower COPT window result is archived as a
numerical counterexample: its `7.58e-7` row violation disappears only by raising
the objective back to the strict value.

The September 7 packages add two structure-specific results.
[`ns1631475`](https://llm4mip.github.io/instances/details/ns1631475/source.md) is closed at **11,100** by recovering the
15-node all-pairs-flow ring directly from the original MPS and exhaustively
excluding cyclic cutwidth at most 21,900.  For
[`scpj4scip`](https://llm4mip.github.io/instances/details/scpj4scip/source.md), an exact dominance certificate shrinks the
99,947-column set-cover model to 6,510 equivalent columns, and independently
replayed branch/dual certificates exclude objectives 105 and 106.  Its strict
interval is **[107, 128]**; target 107 remains unresolved, and all long runs are
paused.

A further September 7 three-candidate study proves the independently replayed
global lower bound **283** for [`scpk4`](https://llm4mip.github.io/instances/details/scpk4/source.md). Exact domination
removes 86,293 of 100,000 columns, and a 27-node integer-dual branch certificate
excludes objective at most 282. The same study reconstructs
[`graphdraw-opmanager`](https://llm4mip.github.io/instances/details/graphdraw-opmanager/source.md) as an exact compact
48-rectangle model and solver-certifies the public layout against every strict
improvement moving at most four rectangles. For
[`milo-v12-6-r1-75-1`](https://llm4mip.github.io/instances/details/milo-v12-6-r1-75-1/source.md), 5,236 fixed-topology
tests found no improving local move and a 900-second Gurobi run reduced the
numerical gap to 2.4138%. Neither of the latter two results is a global proof.

The same September 7 proof-producing pass closes
[`graph40-40-1rand`](https://llm4mip.github.io/instances/details/graph40-40-1rand/source.md) at **-9**.  A full audit maps
all 360,900 original rows to cut packing, the deterministic 25,519-clause CNF
rules out ten cuts, and both `drat-trim` and an independent LRAT checker verify
the refutation.  The prior paper-identity caveat is no longer relevant to the
local optimum claim.

The September 7 investigation solves
[`fhnw-binschedule0`](https://llm4mip.github.io/instances/details/fhnw-binschedule0/source.md) at **15,958**, improving the
public 16,088 incumbent by 130. The proof eliminates the endpoint coordinates,
uses a maximum-matching/minimum-path-cover certificate to derive an endpoint
sum lower bound of 31,914, and applies the even load lattice; the lifted witness
passes all 58,085 original rows. The same interval-order route solves
[`fhnw-binschedule1`](https://llm4mip.github.io/instances/details/fhnw-binschedule1/source.md) at **55,158**, improving the
public 55,198 incumbent by 40. Its 773 forced endpoint items yield a certified
endpoint-sum lower bound of 110,316; a five-second CPU-only compact COPT oracle
constructs the matching witness, which passes all 772,872 original rows. The
same study improves
[`supportcase39`](https://llm4mip.github.io/instances/details/supportcase39/source.md) from -1,085,080.906934894484 to
**-1,085,083.856820570460** using exact-validated sliding 11x11 neighborhoods
on the recovered Gaussian projector grid. For `ex1010-pi`, proof-logging
RoundingSat and a new incumbent-private-row core were executed, but both timed
out without a VeriPB conclusion, so its 224--233 interval remains open.

The September 6 direct-API investigations added two self-contained global
optimum proofs: [`dfn-bwin-DBE`](https://llm4mip.github.io/instances/details/dfn-bwin-DBE/source.md) at 73,623.79 and
[`fhnw-binschedule2`](https://llm4mip.github.io/instances/details/fhnw-binschedule2/source.md) at 2,428. Six substantive
API research turns used 233,265 tokens. Both final verifiers parse the original
MPS directly with exact arithmetic and call no optimizer; raw API responses and
machine-specific runtime metadata were excluded from publication.

Two subsequent direct-API studies used seven substantive turns and 145,217
tokens. The later structural pass on
[`neos-3594536-henty`](https://llm4mip.github.io/instances/details/neos-3594536-henty/source.md) eliminates all 4,966
free signed-flow variables, leaving component balances and node parity. It
finds and exactly audits **401,092**, improving the official 401,223 value by
131, while independent zero-gap Gurobi and COPT runs close the reduced model.
The lower-bound evidence remains solver-based rather than a portable exact
certificate.
[`xmas10-2`](https://llm4mip.github.io/instances/details/xmas10-2/source.md) reproduced and audited the 497-cell path and
tested both an exact cell-only projection and solver-free window search, but
did not improve the official 497--511 interval.

The segmented direct-API study of
[`neos-4533806-waima`](https://llm4mip.github.io/instances/details/neos-4533806-waima/source.md) used nine substantive
turns and 180,370 tokens. It proved an exact 44,904-variable aggregation and a
four-disjoint-path coupling graph, then tested all four single-path and all six
two-path large neighborhoods under the global 30-minute solver cap. The public
4,870 solution was exactly audited, the global baseline reached numerical
lower bound 3,956, and no better incumbent or global proof was found.

The later [`bppc6-06`](https://llm4mip.github.io/instances/details/bppc6-06/source.md) investigation closes the remaining
target 207 and proves **OPT = 208**. An exact combinatorial weight equality
reduces the target to a 1,541,322-clause CNF; both `drat-trim` and an independent
positive-hint LRAT checker verified UNSAT, while the 208 witness has zero
original-MPS violation. The 2.65 GiB CNF/DRAT/LRAT files are retained outside
Git with byte sizes and SHA-256 hashes; compact mappings, code, and replay
results are archived in the instance directory.

The ten-instance publication, 2026-09-06
adds four previously unarchived instances and imports the latest results for six
existing ones. Four of these ten now have global conclusions: `assign1-10-4` (422),
`graph40-80-1rand` (-7), `bppc6-06` (208), and infeasible
`fhnw-binpack4-58`. The graph and later bppc optimum proofs are newly added to
this repository's global count. Complete compact certificates,
frozen mathematical source, and per-instance evidence are in the
curated study snapshot. Large incomplete trees
remain outside Git; their hashes and precise verification limitations are recorded.

The 2026-09-05 structural investigation of 15 open instances
supports global conclusions for **8 of the 15 instances**: self-contained local
optimum proofs for `neos-2629914-sudost` and `allcolor58`; specialized exact
exhaustive optimum computations for the three genus formulations; and exact
crosswalks to published global results for `pythago7825`, `a2864-99blp`, and
`circ10-3`. The other seven remain open. The report explicitly separates
self-contained certificates, exhaustive program outputs, and
literature-dependent transfers. Selected models, solutions, scripts, compact
certificates, and decisive logs are organized under the corresponding instance
directories; macOS metadata, compiled binaries, known-bad models, and
regenerable bulk search files were excluded.

The complete `fastxgemm` family package
now archives all three open N3 instances. Current strict UBs are `2147/1150/153`:
the first two are BILR-derived truncations and the third is the published BILR
construction. All are excluded from our primal-contribution count. This repository's
new optimization contributions are the global lower-bound proofs `93/90/90`; it also
archives provenance, exact audits, scoped searches, reproduction scripts, and logs.

The autonomous-workflow rerun on September 5, 18:47-19:11
used 175,930/200,000 tokens. Eleven structural diagnostics ran (six completed, five
errors; 60.94s combined runtime), but no optimization/search algorithm produced a new
candidate or proof. Eight web searches timed out. The prior verified incumbent 258
remains unchanged. A post-run original-MPS check excludes the proposed objective-zero
target. No Gurobi/COPT optimization or GPU work was used. This negative result does
not change coverage or globally verified counts; full failure analysis is linked above.

The 2026-09-05 `allcolor58` research-agent-v3 trial
used 191,290/200,000 tokens in about seven minutes and reproduced the public
incumbent 258 with zero violations. It obtained no improvement, new dual
bound, or optimality proof. Gurobi/COPT were restricted to structure reading;
the two custom runs only reproduced the incumbent and audited the formulation.
Repeated file reads consumed 92.9% of tokens as input, and a custom RHS parser
bug prevented trustworthy reconstruction before the token preflight stop.
This is an archived negative framework result, not another solved instance;
coverage and globally verified counts are unchanged. The framework source is
on the `research-agent-v3` branch,
while this trial's logs and results remain on `main`.

`neos-5045105-creuse` was the first archived run of the 5.5-hour / 300k-token
framework. Background search used 43,743 tokens, solving used 159,039, and
reporting used 42,219 (245,001 total). Seven Gurobi configurations were run on
`euler4`; the experiment improved its initial incumbent from 21.7142875688 to
**20.571410408673** and its observed dual bound from 19.0666684594 to
**19.932229270717**. It did **not** prove optimality. COPT was not run in this trial.
The incumbent is deliberately not listed as an official-result improvement:
its objective is slightly below the exact-looking MIPLIB value 20.57143 and it
has not yet passed a separate strict/exact feasibility check.

The subsequent 200k-token `pythago7825` trial used 75,377 billable tokens and
approximately four solver-hours. It found no verified incumbent and proved
neither feasibility nor infeasibility. This negative result motivated the
research-first framework on the `experiment-framework` branch: future runs must
execute a structure-specific Python/C++ method before additional parameter-only
solver runs. For `pythago7825`, the intended direction is a SAT encoding with
Cube-and-Conquer/CDCL rather than another MIP parameter sweep.

The 2026-09-04 four-instance batch studied `a2864-99blp`, `allcolor58`,
`pythago7825`, and a deliberately repeated `neos-2629914-sudost`. The public
solutions -257, 258, and 48,180 respectively passed independent exact model
checks. No new global optimum or infeasibility proof was produced. The repeated
`neos-2629914-sudost` run is archived under `framework-runs/2026-09-04` and does
not supersede the repository's existing exact optimality certificate. The batch
also exposed and fixed a framework accounting bug: custom algorithm metadata is
now read from the audited `method_result.json` artifact when enforcing the
algorithm-first completion gate.

## Repository layout

```text
common/                    shared readers, exact checkers, and audit utilities
docs/                      dated cross-instance reports and evidence packages
  comparisons/             frozen solver and workflow comparisons
  latex/                   group-meeting presentation sources and PDFs
  publications/            publication-ready HTML, LaTeX, and PDF packages
instances/<instance>/
  README.md                result and proof scope
  input/                   original compressed .mps.gz
  scripts/                 instance-specific analysis and search code
  solutions/               public, generated, and verified solutions
  artifacts/               recovered structures and exact certificates
  logs/                    raw solver output
  reports/                 long-form study notes
skills/                    reusable research protocols
studies/                   curated snapshots with frozen evidence
tools/                     repository-level replay and maintenance commands
```

Uncompressed `.mps` files are deliberately excluded: the compressed originals are sufficient and avoid storing duplicate data. The SHA-256 of every input appears in its instance README.
See the documentation guide for publication and audit
navigation. Historical evidence paths are intentionally stable; new material
should follow the documented layout rather than mass-moving old archives.

## Solver environment

Most recent experiments used Gurobi 13.0.1 on `euler4` and COPT 8.0.4 on `altman`, normally with 32 CPU threads. The recovered `neos-2629914-sudost` archive also contains Gurobi 13.0.2 macOS logs, while its exact certificate uses only the Python standard library. COPT runs on `altman` were CPU-only; GPU0 was not used. Solver licenses, SSH credentials, passwords, private keys, and machine-specific configuration are intentionally absent.

Python certificate scripts that use only the standard library are identified in the corresponding instance README. Solver-based scripts require the matching Python API and a valid local license.

## Reproducing and extending

Run commands from the repository root unless an instance README says otherwise. To refresh the checked-in experiment assets from the adjacent original workspace:

```powershell
.\tools\sync_from_workspace.ps1
```

When adding an instance, follow the same directory layout and clearly distinguish:

- a feasible solution from a near-feasible start;
- “no solution found within the time limit” from a proof of infeasibility;
- local/neighborhood certificates from a global optimality certificate;
- floating-point solver acceptance from exact row, bound, and integrality verification.

## Data provenance

The MPS inputs are MIPLIB instances. Instance-specific public solution and auxiliary-data sources are documented in the relevant README and artifacts. See [MIPLIB](https://miplib.zib.de/) for the upstream collection and metadata.

The current screening of relatively small upstream open instances is recorded in Small Open MIPLIB Candidates.

<!-- AUTO-EXPERIMENT-INDEX:START -->
## Archived controller-run index

Framework-indexed historical runs: **8**. This table is generated from each
controller run's original `instances/*/result.json` and records what that run
knew when it stopped. It does **not** reflect later exact investigations; in
particular, its `allcolor58`, `a2864-99blp`, and `pythago7825` rows are
superseded by the global conclusions in the manually curated table above.

| Instance | Status | Best primal | Verified primal | Best dual | Gap | Solvers |
|---|---|---:|---:|---:|---:|---|
| [`a2864-99blp`](https://llm4mip.github.io/instances/details/a2864-99blp/source.md) | feasible_verified_at_tolerance | -72 | -72 | -13841 | 191.236111111111 | copt, custom-python, gurobi |
| [`allcolor58`](https://llm4mip.github.io/instances/details/allcolor58/source.md) | feasible_solver_accepted | 0 | — | — | — | custom-cpp, custom-python |
| [`gsvm2rl11`](https://llm4mip.github.io/instances/details/gsvm2rl11/source.md) | feasible_verified_at_tolerance | 18539.1271131057 | 18539.1271619264 | 2096.75545782007 | 0.886901069018625 | copt, custom-python, gurobi |
| [`n3700`](https://llm4mip.github.io/instances/details/n3700/source.md) | feasible_verified_at_tolerance | 1244035.98328589 | 1247295 | 1063103.14706162 | 0.145440195183397 | copt, custom-python, gurobi |
| [`nag`](https://llm4mip.github.io/instances/details/nag/source.md) | feasible_verified_at_tolerance | 930 | 930 | 550.540540540541 | 0.408020924149956 | copt, gurobi |
| [`neos-3355120-tarago`](https://llm4mip.github.io/instances/details/neos-3355120-tarago/source.md) | feasible_verified_at_tolerance | -11110906.68929 | -11110906.68929 | -11123832.6769704 | 0.00116336029469853 | copt, custom-python, gurobi |
| [`pythago7825`](https://llm4mip.github.io/instances/details/pythago7825/source.md) | unknown | — | — | 0 | — | copt, custom-cpp, custom-python, gurobi |
| [`siena1`](https://llm4mip.github.io/instances/details/siena1/source.md) | feasible_verified_at_tolerance | 10449008.9 | 10449008.9 | 10219502.1953496 | 0.021964447235795 | copt, custom-python, gurobi |
<!-- AUTO-EXPERIMENT-INDEX:END -->
