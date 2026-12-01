# MIPLIB Open Problem Experiments

2026-09-14 dual-bound audit: 20-instance results and proof chains (source path: `docs/dual-bound-audit-2026-09-14/README.md`). New exact global bounds: **graphdraw-mainerd ≥ 31,882** and **graphdraw-opmanager ≥ 58,950**, with portable rational certificates. The audit distinguishes exact proofs, literature transfers, and solver numerical evidence; remaining provenance/numerical questions are retained.

Reproducible experiments on difficult and open MIPLIB instances. Each directory under `instances/` contains one instance, its MPS input or verified download provenance, solver logs, feasible solutions or certificates, instance-specific scripts, and a concise statement of what has and has not been proved.

Structure-driven research methodology: [deep review of how model structure led
to reformulations, cuts, heuristics, decompositions, and proof routes
(2026-09-11, Chinese)](docs/gpt-milp-structure-strategy-2026-09-11.zh.md) ·
reusable `milp-structure-research` skill (source path: `skills/milp-structure-research`).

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
ranked CSV snapshot (2026-09-04) (source path: `docs/open_instance_structural_triage_2026-09-04.csv`).
It covers all 217 open instances; rank 1 is the highest investigation priority.
The score columns are heuristic triage scores, not probabilities.

Continuation ranking for the **80 studied but globally unresolved** instances:
full evidence-based ranking (2026-09-09) (source path: `docs/unresolved-80-continuation-ranking-2026-09-09.md`).
It excludes the 32 archived global conclusions and ranks only instances that
already have repository evidence. The leading continuation targets are
`graph40-20-1rand`, `genus-sym-g62-2`, `genus-g61-25`, and `ns1828997`.
Scores are comparative priorities rather than calibrated solution probabilities;
portable certificates and concrete structure-specific routes are weighted above
small unsupported numerical solver gaps.

Latest direct-API batch: [ten-instance structural and algorithmic research
(2026-09-09)](docs/direct-api-ten-instance-2026-09-09.md). Ten previously
unarchived current-open instances were investigated with read-only Gurobi
structure extraction followed by segmented `research model` research calls and
instance-specific algorithms. The batch adds one computational global
conclusion, [`neos-2978205-isar`](instances/neos-2978205-isar/README.md) with
**OPT = -11.925808687**, and one strict primal improvement,
[`dws012-02`](instances/dws012-02/README.md) with **UB = 119443.31072434435**, an
improvement of **449.99998531942** over MIPLIB v36. The other eight instances
remain open or unresolved; their exact reductions, certified bounds, failed
proof searches, and evidence boundaries are archived without promoting
incomplete solver/SAT runs to proofs.

Latest attachment review: screening, verification and import report for nine groups of instances (2026-09-08) (source path: `docs/nice-could-import-2026-09-08.zh.md`) ·
Machine-readable summary (source path: `docs/nice-could-import-2026-09-08.json`). The attachments add
`gmut-76-40`、`dws012-01`、`core2586-950`、`pb-gfrd-pnc`、
`ger50-17-ptp-pop-3t` and `tokyometro`: six instances in total, all with independently verified feasible solutions,
but all still open. Additional work on `sing5`, `rmine11` and `fhnw-schedule-paira100`
provides numerical bounds, structural scripts or independent zero-gap checks; no new global optimality conclusion is added here.
Original MPS files were not imported with the attachments; the repository retains official MIPLIB download links and input hashes.

Latest `fastxgemm` family study: complete research package (2026-09-09) (source path: `studies/fastxgemm-family-2026-09-09`) ·
Machine-readable results (source path: `studies/fastxgemm-family-2026-09-09/RESULTS.csv`) ·
Third-party attribution notice (source path: `studies/fastxgemm-family-2026-09-09/THIRD_PARTY_NOTICE.md`).
The current three strict N3 intervals are R21 **[93,2147]**, R22 **[90,1150]**, and R23
**[90,153]**. R23 value 153 is a published BILR 2018 construction; R22/R21 values 1150/2147
are obtained by deleting fixed A terms from that external construction and conservatively classified as **external-derived**. All three
**are not GPT/project primal contributions; the project primal contribution count remains 0**. The project
optimization contributions are global lower bounds **84→93 / 84→90 / 84→90**; all three instances remain open.

0906 group meeting presentation (2026-09-06): PDF slides (source path: `docs/latex/group-meeting-miplib-results-2026-09-06.pdf`) · LaTeX source (source path: `docs/latex/group-meeting-miplib-results-2026-09-06.tex`) · Compilation instructions (source path: `docs/latex/README.md`).

Latest `sing` family study: complete report on three open instances (2026-09-08) (source path: `docs/sing-family-2026-09-08.zh.md`) ·
Machine-readable summary (source path: `docs/sing-family-2026-09-08.json`). For `sing5/11/17`, **0/3 obtained a new
global optimality proof**; `sing11` has a new reproducible lower bound, while `sing17` has only
numerical-scale primal polishing from continuous-variable reoptimization. All three instances remain open.
Complete historical Chinese-language audit through 0906: experimental results audit and lessons (2026-09-06) (source path: `docs/comprehensive-results-report-2026-09-06.zh.md`).
Latest `fhnw-schedule-pair` family study: complete report on five formulations (2026-09-08) (source path: `docs/fhnw-schedule-pair-family-2026-09-08.zh.md`) · [Results, logs and optimality lessons](docs/fhnw-schedule-pair-results-and-log-analysis-2026-09-08.zh.md) · Machine-readable summary (source path: `docs/fhnw-schedule-pair-family-2026-09-08.json`).
The family represents 3 underlying data sets; **5/5 MIPLIB instances have a solver-verified
global optimum, and 4/5 strict primal values improve the official headline**. Each conclusion has
an original-MPS substitution check and an independent rerun, but not a DRAT/LRAT or fully rational formal certificate; at the time of this
audit, MIPLIB still marked all five instances as `open`.
Latest `rmine` family study: structure, bounds and evidence audit for five currently open instances and historical calibration (source path: `docs/rmine-family-2026-09-08.zh.md`) ·
Machine-readable summary (source path: `docs/rmine-family-2026-09-08.json`).
For the current `rmine11/13/15/21/25`, **5/5 have no global optimum proof**; the repository separately retains
strict feasible upper bounds, COPT numerical lower bounds and independently replayable rational flow=cut global lower bounds.
`rmine11` retains the full pair/clique/triple-cover verification chain; `rmine15` retains
the pair/clique verification chain and an archived 0-cut triple-cover screening. The historically open `rmine14` also gained
a strictly feasible point and an exact closure certificate.
Ten-instance report: research results and proof grades (source path: `docs/ten-instance-results-2026-09-06.zh.md`).
Research on three additional candidates: results and proof grades (2026-09-07) (source path: `docs/selected-three-results-2026-09-07.zh.md`).
Unified conclusions and evidence limits for this five-instance round: parallel research results and evidence grades (2026-09-08) (source path: `docs/five-instance-results-2026-09-08.zh.md`).
Subsequent in-depth research: parallel in-depth report on five MIPLIB open instances (2026-09-08) (source path: `docs/five-instance-deep-research-2026-09-08.zh.md`).
This batch newly established [`fhnw-schedule-pairb200`](instances/fhnw-schedule-pairb200/README.md)
**OPT = -19.3699612046452058100 (solver-verified)**, and improved
the strict primal for [`rmine15`](instances/rmine15/README.md) to
**-5018.823005000000004879**; additional work on `s82`, `bley_xs1noM` and
`cmflsp40-36-2-10` provides explicitly graded structural, conditional or local conclusions.
Structure, background and solution evidence for the second five-instance group: nj/cvrpa parallel research results (2026-09-08) (source path: `docs/five-instance-results-2026-09-08-nj-cvrpa.zh.md`).
Further large-neighborhood research on `nj1`, `nj2` and the added `nj3`:
NJ three-model continuation and strict new upper bounds (2026-09-08) (source path: `docs/nj1-nj2-nj3-continuation-2026-09-08.zh.md`).
Structural recovery, strict feasibility audits and parallel experiments for six additional instances:
polygonpack/rmine/NEOS six-instance research results (2026-09-08) (source path: `docs/six-instance-results-2026-09-08-polygon-rmine-neos.zh.md`).
In this group, [`neos-5266653-tugela`](instances/neos-5266653-tugela/README.md) obtained a strict new upper bound of
**65,257.573990387**, improving the MIPLIB incumbent by **247.6265848893**;
[`rmine13`](instances/rmine13/README.md) obtained the portable exact interval
**[-3504.689959073912780, -3495.3706609999999806509]**. Global optimality remains unproved for all six instances.
The pre-import snapshot of the COPT 10-hour results contains two primal/dual-bound improvement tables for the then-studied 94 instances (source path: `docs/comparisons/copt-10h-vs-github-20260907/current-improvements-20260908.zh.md`)
and a machine-readable audit (source path: `docs/comparisons/copt-10h-vs-github-20260907/current-improvements-20260908.json`).
The original classification of bounds for 62 instances (source path: `docs/comparisons/copt-10h-vs-github-20260907`) and the complete numerical table (source path: `docs/comparisons/copt-10h-vs-github-20260907/full-table.md`)
retain the fixed early 62-instance comparison set. Their old fastxgemm values are frozen snapshots; current results
are given by the 2026-09-09 family research package (source path: `studies/fastxgemm-family-2026-09-09`).
These include `graph40-80-1rand` **OPT = -7**, `bppc6-06` **OPT = 208**, and
`genus-g61-25` **LB = -42**; the last instance has not been proved optimal.

The latest research on 2026-09-07 proved [`ns1631475`](instances/ns1631475/README.md)
**OPT = 11,100**, and used the complete original-MPS audit, CNF and DRAT/LRAT chain to prove
[`graph40-40-1rand`](instances/graph40-40-1rand/README.md) **OPT = -9**。
On the same day, an exact structural reduction for [`neos-3594536-henty`](instances/neos-3594536-henty/README.md)
gave the computational optimum **401,092**. The original-space solution was strictly verified; the optimality lower bound comes from numerical branch-and-bound with two solvers,
which is not equivalent to a portable exact proof certificate.
The strict interval for [`scpj4scip`](instances/scpj4scip/README.md) is **[107, 128]**; the related long experiments have been paused.

Two additional studies on the same day: [`neos-4355351-swalm`](instances/neos-4355351-swalm/README.md)
rigorously recovers a four-terminal directed Steiner tree with forbidden turns and applies integer-cost state-graph dynamic programming,
proving **OPT = 33.45763**; [`minutedispatchstrategy`](instances/minutedispatchstrategy/README.md)
closed under feasibility/integrality tolerance `1e-9` with Gurobi 13.0.1 at
**UB = LB = 3109.9034777596576 (repository computational closure)**. A separate low-objective COPT candidate was
confirmed by exact recomputation to be a tolerance-induced false improvement caused by a `7.58e-7` constraint violation. Specifically, as of
2026-09-09, the MIPLIB website still marked this instance as `open`; the repository zero-gap run was produced on
2026-09-07, after the latest official `miplib2017-v36.solu` (2026-01-26), and had not been
included or confirmed as an official result by MIPLIB. The run did not improve the official primal; it loaded the public solution into the unmodified
official MPS as a MIP start, used nondefault parameters and Gurobi built-in general cuts,
and closed the lower bound without adding application-specific manual cuts. Equality of the bounds here therefore indicates only
a computational closure supported by repository evidence and not yet included officially, rather than withdrawal of the MIPLIB `open` label.

A new interval partial-order certificate on the same day proved [`fhnw-binschedule0`](instances/fhnw-binschedule0/README.md)
**OPT = 15,958**, improving the MIPLIB public feasible value 16,088 by 130;
[`fhnw-binschedule1`](instances/fhnw-binschedule1/README.md)
**OPT = 55,158**, improving the public feasible value 55,198 by 40;
[`supportcase39`](instances/supportcase39/README.md) obtained a new strict upper bound of
**-1,085,083.856820570460**。

An exact sibling-model audit for [`bley_xs1noM`](instances/bley_xs1noM/README.md) on the same day proved
that its rows, columns, matrix, objective and integrality are identical to `bley_xs1`, except that the upper bounds of 883 general integer variables
tighten from infinity to 100. The transferred public sibling solution is zero-tolerance feasible in the original `bley_xs1noM` MPS,
giving a new strict incumbent **3,855,895.86**, compared with the MIPLIB public value **3,873,690.77**,
an improvement of **17,794.91**. Global optimality remains open.

Parallel research on five instances was completed on the same day: [`cvrpb-n45k5vrpi`](instances/cvrpb-n45k5vrpi/README.md)
obtained a new strict solution **751** and closed optimality using mixed evidence: original-MPS coefficient-level projection, the CVRPLIB five-route optimum record, and
Gurobi exclusion of six or more routes, establishing **OPT = 751**;
[`ns1905797`](instances/ns1905797/README.md) was first archived and subsequently improved to the strict feasible solution **13.98258**, without an optimality proof.
[`mining`](instances/mining/README.md) obtained the strict interval
**[-835361895.5863052144840282387439, -833589149.2736538586882046]**，
[`z26`](instances/z26/README.md) obtained the strict interval **[-1646, -1198]**;
[`polygonpack4-7`](instances/polygonpack4-7/README.md) completed geometric-structure and numerical-tolerance audits;
the strict repaired value is **-51837707.95034043267785954996**, without improving the public incumbent.

A second five-instance parallel research group was completed on the same day: [`nj1`](instances/nj1/README.md) and
[`nj2`](instances/nj2/README.md) each obtained a first zero-tolerance feasible solution of the original MPS. The same partition method was subsequently
extended to [`nj3`](instances/nj3/README.md), and the common strict upper bound for the three models was improved to
**382.0606208032**; [`ns2122698`](instances/ns2122698/README.md) obtained the portable strict interval
**[62785.565316, 68750]**; [`scpl4`](instances/scpl4/README.md) used an independently replayed
69-node branch/dual certificate to raise the portable strict lower bound to **214**, giving the interval
**[214, 259]**. A terminal COPT cutoff exclusion independently reached the same lower bound as computational corroboration.
[`cvrpa-n64k9vrpi`](instances/cvrpa-n64k9vrpi/README.md) improved the MIPLIB incumbent 1617
to the strictly verified value **1401**, then combined a coefficient-level MPS projection, the CVRPLIB fixed-nine-route optimum record,
Gurobi/COPT route-count exclusions and an exact rational dual certificate for 17 or more routes to close at
**OPT = 1401 (mixed database/computational evidence)**; the complete lower-bound chain has no portable formal proof trace.

Additional research on the same day raised the independently checkable global lower bound for [`scpk4`](instances/scpk4/README.md) to
**283**, giving the strict interval **[283, 318]**;
[`graphdraw-opmanager`](instances/graphdraw-opmanager/README.md) exhaustively excluded all strict improvements
that move at most four rectangles; [`milo-v12-6-r1-75-1`](instances/milo-v12-6-r1-75-1/README.md)
used a 900-second global run to reduce the numerical gap to **2.4138%**. These last two outcomes are respectively a local solver conclusion and
a numerical computational result, rather than global optimality proofs.

Extended research on [`shs1042`](instances/shs1042/README.md) obtained a strict feasible solution
**11070.7016616034** and a locally reproducible lower bound **10905.7397762548** (gap **1.4901%**),
and exactly excluded improvement across 1,728 small-domain truck decisions at Hamming distance at most 2, using a `1e-5` improvement threshold.
These are structural and local-optimality conclusions; global optimality for `shs1042` remains open.

Instance-by-instance structural research was completed for the top five ranked candidates on the same day; see
Top-five ranked follow-up (source path: `docs/top-five-followup-results-2026-09-07.md`)。
That document and its supplementary scripts record a separate initial research round: at that time,
[`cvrpb-n45k5vrpi`](instances/cvrpb-n45k5vrpi/README.md) first obtained a complete feasible solution of 751,
while the other four instances had not produced new bounds. The five-instance conclusions above are subsequent strengthened results; the initial report is retained as a historical and
independent review record and does not override the later optimality argument, strict bounds or feasible solution for `ns1905797`.

Earlier structural research proved [`neos-4360552-sangro`](instances/neos-4360552-sangro/README.md)
**OPT = -8**: after removing identically empty layers from the 48-layer model, the exact interval chain was infeasible in a stronger relaxation at A=9,
while the expanded A=8 witness passed the Decimal audit of all 46,012 original constraints.

Historical Chinese-language overview: experimental results summary (through 2026-09-02) (source path: `docs/current-results-zh.md`)

## Verified global conclusions

The following table is the authoritative short list of globally closed results
in this repository. Historical controller statuses in individual archives may
predate these later exact investigations and do not override this table.

| Instance | Global conclusion | Main method | Evidence level |
|---|---:|---|---|
| [`assign1-10-4`](instances/assign1-10-4/README.md) | **OPT = 422** | exact categorical counting bound + feasible witness | self-contained exact certificate |
| [`cvrpp-n16k8vrpi`](instances/cvrpp-n16k8vrpi/README.md) | **OPT = 450** | capacity-feasible route DP + exact partition | self-contained exact certificate |
| [`cvrpb-n45k5vrpi`](instances/cvrpb-n45k5vrpi/README.md) | **OPT = 751** | exact compiled-MPS projection + CVRPLIB five-route optimum + Gurobi exclusion for at least six routes | mixed database/computational global conclusion; no portable exact lower-bound trace |
| [`cvrpa-n64k9vrpi`](instances/cvrpa-n64k9vrpi/README.md) | **OPT = 1401** | exact compiled-MPS projection + CVRPLIB fixed-nine optimum + exact-route-count Gurobi/COPT exclusions + rational `K>=17` dual | mixed database/computational global conclusion; no portable complete lower-bound trace |
| [`dfn-bwin-DBE`](instances/dfn-bwin-DBE/README.md) | **OPT = 73,623.79** | exact spanning-tree subset DP + ten-edge cost exclusion | self-contained exact certificate |
| [`fhnw-binschedule2`](instances/fhnw-binschedule2/README.md) | **OPT = 2,428** | endpoint interval-order clique + parity | self-contained exact certificate |
| [`fhnw-binschedule0`](instances/fhnw-binschedule0/README.md) | **OPT = 15,958** | endpoint interval-order path cover + even-load lattice | self-contained exact certificate |
| [`fhnw-binschedule1`](instances/fhnw-binschedule1/README.md) | **OPT = 55,158** | endpoint interval-order path cover + colored matching witness | self-contained exact certificate |
| [`fhnw-schedule-paira100`](instances/fhnw-schedule-paira100/README.md) | **OPT = -15.113116512593402** | 196 conflict + 2,292 interval-energy cuts; independent zero-gap reread | computational global conclusion; original-MPS and row-semantic audits, no portable formal MIP proof |
| [`fhnw-schedule-paira200`](instances/fhnw-schedule-paira200/README.md) | **OPT = -19.369961204645204** | 708 conflict + 1,500 interval-energy cuts; independent zero-gap reread | computational global conclusion; original-MPS and cross-formulation audits, no portable formal MIP proof |
| [`fhnw-schedule-pairb200`](instances/fhnw-schedule-pairb200/README.md) | **OPT = -19.3699612046452058100** | audited interval-energy proof plus independent 200-binary release-suffix master | computational global conclusion; independently rerun and cross-formulation audited, no portable formal MIP proof |
| [`fhnw-schedule-paira400`](instances/fhnw-schedule-paira400/README.md) | **OPT = -36.27696674236886** | safe 400-binary release-suffix relaxation + Pair-A/Pair-B witness reconstruction | computational global conclusion; independent zero-gap reread and full-row audits, no portable formal MIP proof |
| [`fhnw-schedule-pairb400`](instances/fhnw-schedule-pairb400/README.md) | **OPT = -36.27696674236886** | independently rebuilt safe release-suffix relaxation + cross-formulation audit | computational global conclusion; two safe zero-gap runs and full-row audits, no portable formal MIP proof |
| [`neos-3594536-henty`](instances/neos-3594536-henty/README.md) | **OPT = 401,092** | exact component-balance/parity reduction + zero-gap Gurobi/COPT | computational global conclusion; no portable exact lower-bound certificate |
| [`neos-2978205-isar`](instances/neos-2978205-isar/README.md) | **OPT = -11.925808687** | exact symmetry quotient and mapping + zero-gap solve + independently audited lifted solution | computational global conclusion; no portable formal lower-bound trace |
| [`neos-3009394-lami`](instances/neos-3009394-lami/README.md) | **OPT = 5.5** | exact bottleneck matching + Hall deficiency | self-contained exact certificate |
| [`neos-2629914-sudost`](instances/neos-2629914-sudost/README.md) | **OPT = 48,180** | exact QAP reduction + cut-chain enumeration | self-contained exact certificate |
| [`allcolor58`](instances/allcolor58/README.md) | **OPT = 42** | parity lower bound + zero-tolerance witness | self-contained exact certificate |
| [`graph40-80-1rand`](instances/graph40-80-1rand/README.md) | **OPT = -7** | original-MPS audit + CNF/LRAT + witness | self-contained exact certificate |
| [`graph40-40-1rand`](instances/graph40-40-1rand/README.md) | **OPT = -9** | original-MPS audit + ten-cut CNF/LRAT + witness | self-contained exact certificate |
| [`bppc6-06`](instances/bppc6-06/README.md) | **OPT = 208** | exact tight-profile reduction + checked CNF/LRAT + witness | checked exact certificate; 2.65 GiB proof files retained by hash outside Git |
| [`neos-4360552-sangro`](instances/neos-4360552-sangro/README.md) | **OPT = -8** | exact active-layer quotient + A=9 interval-chain infeasibility | exact exhaustive computation; no standalone proof trace |
| [`ns1631475`](instances/ns1631475/README.md) | **OPT = 11,100** | original-MPS ring recovery + exact cyclic-cutwidth enumeration + witness | exact exhaustive computation; no standalone proof trace |
| [`neos-4355351-swalm`](instances/neos-4355351-swalm/README.md) | **OPT = 33.45763** | exact forbidden-turn state-Steiner subset DP + witness | self-contained exact certificate |
| [`minutedispatchstrategy`](instances/minutedispatchstrategy/README.md) | **UB = LB = 3,109.9034777596576 (repository computational closure)** | original official MPS + public MIP start + zero-gap Gurobi 13.0.1; no user cuts | not incorporated into or confirmed by MIPLIB; v36 records `=best=` and the current page remains `open`; no primal improvement and no portable exact lower-bound certificate |
| [`genus-sym-g31-8`](instances/genus-sym-g31-8/README.md) | **OPT = -23** | exhaustive orientable-genus computation + rotation | exact exhaustive computation; no standalone proof trace |
| [`genus-g31-8`](instances/genus-g31-8/README.md) | **OPT = -23** | same graph, exhaustive genus computation + rotation | exact exhaustive computation; no standalone proof trace |
| [`genus-sym-grafo5708-48`](instances/genus-sym-grafo5708-48/README.md) | **OPT = -21** | exhaustive orientable-genus computation + rotation | exact exhaustive computation; no standalone proof trace |
| [`circ10-3`](instances/circ10-3/README.md) | **OPT = 242** | exact MPS/TTP crosswalk + published exhaustive result | literature-dependent theorem transfer |
| [`a2864-99blp`](instances/a2864-99blp/README.md) | **OPT = -257** | exact finite-geometry crosswalk + published theorem | literature-dependent theorem transfer |
| [`fhnw-binpack4-58`](instances/fhnw-binpack4-58/README.md) | **infeasible** | exact projection-area contradiction | self-contained exact certificate |
| [`pythago7825`](instances/pythago7825/README.md) | **infeasible** | exact NAE-SAT crosswalk + published UNSAT theorem | literature-dependent theorem transfer |

## Coverage status

Snapshot date: **2026-09-09**.

**Current count: against the 217-instance MIPLIB Open snapshot from 2026-09-04, this repository has studied 112 current-open instances, plus the historical MIPLIB 2010 calibration `rmine14` (113 instance directories total). Thirty-two current-open instances have global conclusions: 30 optimal and 2 infeasible. Ten conclusions contain non-portable computational lower-bound evidence: eight zero-gap MILP conclusions and the route-count exclusions used for `cvrpb-n45k5vrpi` and `cvrpa-n64k9vrpi`.**

| Scope | Count |
|---|---:|
| Instances in the 2026-09-04 official MIPLIB [`open`](https://miplib.zib.de/tag_open.html) snapshot (not refreshed for this publication) | **217** |
| Current-open instances studied and archived | **112** |
| Historical MIPLIB 2010 calibration (`rmine14`) | **1** |
| Total instance directories in this repository | **113** |
| Structured execution/research records counted without summaries or checkpoints | **at least 2,231**; this includes 935 core optimization calls from the `sing` family study, while several later packages, including the 2026-09-09 direct-API batch, are not fully re-tallied |
| **Global conclusions supported by the archived evidence** | **32** = 30 optimal + 2 infeasible |
| └ Self-contained portable exact certificates | **13** = 12 optimal + 1 infeasible |
| └ Checked exact certificate with large proof files retained externally by hash | **1 optimal** |
| └ Specialized exact exhaustive computations, without standalone proof traces | **5 optimal** |
| └ Exact model/encoding crosswalks plus published theorems or exhaustive results | **3** = 2 optimal + 1 infeasible |
| └ Strict primal audits plus floating-point zero-gap MILP runs | **8 optimal** |
| └ Exact MPS projection + published benchmark optimum + solver route-count exclusion | **2 optimal** |
| Independently verified feasible current-open instances (tolerances stated), with global optimum still open | **75** |
| Solver-accepted feasible, pending strict independent verification | **1** |
| No feasible point found; global feasibility still unresolved | **4** |

Thus the archived evidence supports **30 global optima and 2 infeasibility
conclusions** among the 112 studied current-open instances. Thirteen are self-contained portable
certificates. `bppc6-06` has a checked CNF/LRAT proof whose 2.65 GiB full trace
is retained outside Git under frozen hashes. Three genus formulations,
`neos-4360552-sangro`, and `ns1631475` are proved optimal by specialized exact
exhaustive programs whose runs are reproducible but do not emit standalone
proof traces. Three global conclusions combine an exact local
MPS/encoding crosswalk with a published theorem or exhaustive computation.
`neos-3594536-henty`, `neos-2978205-isar`, `minutedispatchstrategy`, and all five
`fhnw-schedule-pair` formulations are the eight computational zero-gap conclusions:
their strict primal evidence is archived, while their lower bounds are supported
by floating-point MILP runs rather than portable exact proof traces. The five
formulations represent three underlying scheduling datasets; each proof freezes
or rebuilds the strengthening, repeats the zero-gap solve, audits the untouched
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
| [`allcolor58`](instances/allcolor58/README.md) | 258 | 6695 | 42 | +216 | E |
| [`circ10-3`](instances/circ10-3/README.md) | 256 | 360 | 242 | +14 | X |
| [`dws012-02`](instances/dws012-02/README.md) | 119893.31070966377 | unavailable | **119443.31072434435** | **+449.99998531942** | E |
| [`liu`](instances/liu/README.md) | 1083.984782 | 1110 | 1082 | +1.984782 | E |
| [`fhnw-binschedule0`](instances/fhnw-binschedule0/README.md) | 16088 | 16982 | 15958 | +130 | E |
| [`fhnw-binschedule1`](instances/fhnw-binschedule1/README.md) | 55198 | unavailable | 55158 | +40 | E |
| [`fhnw-schedule-paira200`](instances/fhnw-schedule-paira200/README.md) | -19.2298568218154 | -14.0242124 | -19.369961204645204 | +0.140104382829804 | C |
| [`fhnw-schedule-pairb200`](instances/fhnw-schedule-pairb200/README.md) | -19.24094384259708 | -14.017227 | -19.3699612046452058100 | +0.1290173620481258100 | C |
| [`fhnw-schedule-paira400`](instances/fhnw-schedule-paira400/README.md) | -35.54680465280395 | -1.31708288 | -36.27696674236886 | +0.73016208956491 | C |
| [`fhnw-schedule-pairb400`](instances/fhnw-schedule-pairb400/README.md) | -35.4584 | -22.6123308 | -36.27696674236886 | +0.81856674236886 | C |
| [`rmine15`](instances/rmine15/README.md) | -5018.819990999996 | -5000.12053 | -5018.823005000000004879 | +0.003014000004004879 | E |
| [`neos-5266653-tugela`](instances/neos-5266653-tugela/README.md) | 65505.2005752763 | 86978.0071 | 65257.573990387 | +247.6265848893 | E |
| [`supportcase39`](instances/supportcase39/README.md) | -1085080.906934894 | -1085031.14 | -1085083.856820570460 | +2.949885676460 | E |
| [`bley_xs1noM`](instances/bley_xs1noM/README.md) | 3873690.77 | 3893628.31 | 3855895.86 | +17794.91 | E |
| [`cvrpb-n45k5vrpi`](instances/cvrpb-n45k5vrpi/README.md) | 775 | 2017 | 751 | +24 | M |
| [`cvrpa-n64k9vrpi`](instances/cvrpa-n64k9vrpi/README.md) | 1617 | 3033 | 1401 | +216 | M |
| [`neos-3594536-henty`](instances/neos-3594536-henty/README.md) | 401223 | 401804 | 401092 | +131 | C |
| [`nag`](instances/nag/README.md) | 945 | 930 | 930 | +15 | T |
| [`sing17`](instances/sing17/README.md) | 36161699.37883251 | 39229290.5 | 36161699.3779386893546367410 | +0.0008938206453632590 | T |
| [`nj1`](instances/nj1/README.md) | `=unkn=` | unavailable | 382.0606208032 | first finite incumbent | E |
| [`nj2`](instances/nj2/README.md) | `=unkn=` | unavailable | 382.0606208032 | first finite incumbent | E |
| [`nj3`](instances/nj3/README.md) | `=unkn=` | unavailable | 382.0606208032 | first finite incumbent | E |
| [`ns1905797`](instances/ns1905797/README.md) | `=unkn=` | unavailable | 13.98258 | first finite incumbent | E |

This gives **19 numeric primal improvements plus 4 first finite incumbents**. `sing17` is included by the literal v36 comparison, but it is only a same-integer-pattern continuous-variable numerical polish (relative change about `2.47e-11`), not a structural improvement. Strict repairs that do not beat the MIPLIB v36 headline are intentionally excluded.

#### Externally sourced or derived primals — excluded from project contribution counts

The following gaps relative to the public archive are real and the converted
solutions are strictly feasible. R23 comes directly from BILR 2018; R22 and R21
are fixed-A truncations of that external construction. They are therefore **not
added to the 19+4 project primal count above**.

| Instance | MIPLIB public strict UB | Best verified external(-derived) UB | Archive gap | Project primal contribution? |
|---|---:|---:|---:|:---:|
| [`fastxgemm-n3r21s3t6`](instances/fastxgemm-n3r21s3t6/README.md) | 4111 | **2147** (BILR-derived) | 1964 | **no** |
| [`fastxgemm-n3r22s4t6`](instances/fastxgemm-n3r22s4t6/README.md) | 3102 | **1150** (BILR-derived) | 1952 | **no** |
| [`fastxgemm-n3r23s5t6`](instances/fastxgemm-n3r23s5t6/README.md) | 3090 | **153** (BILR 2018) | 2937 | **no** |

Our work on these primals is provenance recovery, derivation of the two truncations,
LP/MPS equivalence checking, strict conversion, and independent feasibility
verification—not authorship of the external parent construction.

#### Independent primal feasibility recheck (2026-09-08)

All 22 candidate vectors in the first, project-results table of this section were
independently rechecked against their paired original MPS files. COPT 8.0.4 accepted
the complete starts and, with every model variable fixed to the submitted value,
verified **22/22 feasible at `FeasTol=IntTol=1e-9`**; the recomputed objectives matched
all 22 recorded values. The official MIPLIB GMP checker independently passed all 20
ordinary MPS models, while the two extended indicator-MPS models passed both COPT and
a solver-independent exact `Decimal` replay with zero row, indicator, bound, or
integrality violations. See the [full feasibility-only report, hashes, scripts, and logs](docs/comparisons/miplib-v36-primal-copt-validation-20260908/README.md).
The separately attributed `fastxgemm` constructions have their own exact audits
in the family package (source path: `studies/fastxgemm-family-2026-09-09`). These rechecks certify
feasibility and objective values only; they do not by themselves prove novelty or
global optimality, and they do not change primal authorship.

### Dual-bound improvements over COPT 10h

The supplied COPT table used a 36,000-second time limit, 8 threads, and `RelGap=0`. It reports scalar `DualBound` values rather than dual vectors or formal certificates. For minimization, `Delta LB = GitHub LB - COPT DualBound`; a positive value is better. COPT values and deltas are approximate at the PDF's displayed precision.

| Instance | COPT 10h DualBound | GitHub global LB | Delta LB | Evidence |
|---|---:|---:|---:|---|
| [`assign1-10-4`](instances/assign1-10-4/README.md) | 377.444386 | 422 | +44.555614 | E |
| [`cvrpp-n16k8vrpi`](instances/cvrpp-n16k8vrpi/README.md) | 282.375839 | 450 | +167.624161 | E |
| [`dfn-bwin-DBE`](instances/dfn-bwin-DBE/README.md) | 56406.0914 | 73623.79 | +17217.6986 | E |
| [`fhnw-binschedule2`](instances/fhnw-binschedule2/README.md) | 2273.5 | 2428 | +154.5 | E |
| [`fhnw-binschedule0`](instances/fhnw-binschedule0/README.md) | 15642 | 15958 | +316 | E |
| [`fhnw-binschedule1`](instances/fhnw-binschedule1/README.md) | 52153 | 55158 | +3005 | E |
| [`neos-3009394-lami`](instances/neos-3009394-lami/README.md) | 1.92857143 | 5.5 | +3.57142857 | E |
| [`neos-2629914-sudost`](instances/neos-2629914-sudost/README.md) | 42387.0653 | 48180 | +5792.9347 | E |
| [`graph40-80-1rand`](instances/graph40-80-1rand/README.md) | -495.450445 | -7 | +488.450445 | E |
| [`graph40-40-1rand`](instances/graph40-40-1rand/README.md) | -68.9559386 | -9 | +59.9559386 | E |
| [`mining`](instances/mining/README.md) | -933493233 | -835361895.5863052144840282387439 | +98131337.41369478551597176126 | E |
| [`liu`](instances/liu/README.md) | 560 | 1074 | +514 | E |
| [`fastxgemm-n3r21s3t6`](instances/fastxgemm-n3r21s3t6/README.md) | 84 | **93** | **+9** | E |
| [`genus-g61-25`](instances/genus-g61-25/README.md) | -58 | -42 | +16 | E |
| [`genus-sym-g62-2`](instances/genus-sym-g62-2/README.md) | -54 | -40 | +14 | E |
| [`bppc6-06`](instances/bppc6-06/README.md) | 201 | 208 | +7 | X |
| [`neos-4360552-sangro`](instances/neos-4360552-sangro/README.md) | -12.0644768 | -8 | +4.0644768 | X |
| [`ns1631475`](instances/ns1631475/README.md) | 1659 | 11100 | +9441 | X |
| [`genus-sym-g31-8`](instances/genus-sym-g31-8/README.md) | -27 | -23 | +4 | X |
| [`genus-g31-8`](instances/genus-g31-8/README.md) | -27 | -23 | +4 | X |
| [`genus-sym-grafo5708-48`](instances/genus-sym-grafo5708-48/README.md) | -27 | -21 | +6 | X |
| [`circ10-3`](instances/circ10-3/README.md) | 141 | 242 | +101 | X |
| [`a2864-99blp`](instances/a2864-99blp/README.md) | -282.960474 | -257 | +25.960474 | X |
| [`ramos3`](instances/ramos3/README.md) | 146.482178 | 156 | +9.517822 | X |
| [`sorrell7`](instances/sorrell7/README.md) | -223.02692 | -210 | +13.02692 | X |
| [`cvrpb-n45k5vrpi`](instances/cvrpb-n45k5vrpi/README.md) | 0 | 751 | +751 | M |
| [`cvrpa-n64k9vrpi`](instances/cvrpa-n64k9vrpi/README.md) | 0 | 1401 | +1401 | M |
| [`fhnw-schedule-paira100`](instances/fhnw-schedule-paira100/README.md) | -23.8016842 | -15.113116512593402 | +8.688567687406598 | C |
| [`fhnw-schedule-paira200`](instances/fhnw-schedule-paira200/README.md) | -46.9081453 | -19.369961204645204 | +27.538184095354796 | C |
| [`fhnw-schedule-pairb200`](instances/fhnw-schedule-pairb200/README.md) | -51.5610835 | -19.3699612046452058100 | +32.1911222953547941900 | C |
| [`fhnw-schedule-paira400`](instances/fhnw-schedule-paira400/README.md) | -95.8844179 | -36.27696674236886 | +59.60745115763114 | C |
| [`fhnw-schedule-pairb400`](instances/fhnw-schedule-pairb400/README.md) | -98.8384308 | -36.27696674236886 | +62.56146405763114 | C |
| [`neos-3594536-henty`](instances/neos-3594536-henty/README.md) | 397821.689 | 401092 | +3270.311 | C |
| [`minutedispatchstrategy`](instances/minutedispatchstrategy/README.md) | 3109.78686 | 3109.9034777596576 | +0.1166177596576 | C |
| [`graphdraw-mainerd`](instances/graphdraw-mainerd/README.md) | 31493.2257 | **31882** | **+388.7743** | E |
| [`graphdraw-opmanager`](instances/graphdraw-opmanager/README.md) | 56741.4457 | **58950** | **+2208.5543** | E |
| [`cmflsp40-36-2-10`](instances/cmflsp40-36-2-10/README.md) | 64134678.7 | 65928415.30680852 | +1793736.60680852 | N |
| [`siena1`](instances/siena1/README.md) | 10214130.1 | 10219502.195349596 | +5372.095349596 | N |
| [`neos-3355120-tarago`](instances/neos-3355120-tarago/README.md) | -11712060.9 | -11123832.676970437 | +588228.223029563 | N |
| [`nag`](instances/nag/README.md) | 465 | 550.5405405405405 | +85.5405405405405 | N |
| [`sing11`](instances/sing11/README.md) | 18776564.1 | 18853382.0323116 | +76817.9323116 | N |

This gives **41 evidence-backed lower-bound improvements** against the supplied COPT
10h table. Evidence codes: `E` portable/self-contained exact; `X` checked exact,
specialized exhaustive, or literature-dependent global; `M` mixed
database/computational; `C` solver-closed computational; `N` global numerical solver
bound without a proof trace; `T` tolerance-verified primal without an exact feasibility
certificate. The 2026-09-08 comparison audit (source path: `docs/comparisons/copt-10h-vs-github-20260907/current-improvements-20260908.zh.md`)
and its JSON (source path: `docs/comparisons/copt-10h-vs-github-20260907/current-improvements-20260908.json`)
are a frozen 40-row snapshot; the independently proved R21 lower bound 93 imported
on 2026-09-09 is documented in the family study (source path: `studies/fastxgemm-family-2026-09-09`).

### Other bound/status improvements

The comparison baseline varies by row and is stated explicitly in the full
Chinese audit report (source path: `docs/comprehensive-results-report-2026-09-06.zh.md`).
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
| [`gmut-76-40`](instances/gmut-76-40/README.md) | **-14,169,477.7859 (strict repaired)** | **-14,171,086.31587 (solver)** | Exact-decimal primal audit; 0.0114% numerical gap; global optimum open |
| [`dws012-01`](instances/dws012-01/README.md) | **82,030.5522222395466198 (`1e-9` feasible)** | **44,641.72316928 (solver)** | Fixed-design recourse optimum and exact projection blueprint; 45.5792% numerical gap; global optimum open |
| [`core2586-950`](instances/core2586-950/README.md) | **944 (strict)** | **937 (solver)** | Exact set-cover reduction `OPT = 87 + OPT(hard)`; 0.7415% numerical gap; global optimum open |
| [`pb-gfrd-pnc`](instances/pb-gfrd-pnc/README.md) | **8,844 (strict)** | **8,566 (solver)** | Exact identical-column quotient removes 9,944 variables; 3.1434% numerical gap; global optimum open |
| [`ger50-17-ptp-pop-3t`](instances/ger50-17-ptp-pop-3t/README.md) | **5,224.5144 (strict)** | **5,183.93592586653 (solver)** | Exact flow scaling; conflicting Gurobi 13 zero-gap output rejected; 0.7767% numerical gap; global optimum open |
| [`tokyometro`](instances/tokyometro/README.md) | **8,263.1 (strict)** | **7,117.5 (solver)** | Translation and impossible-direction audit; 13.864% numerical gap; global optimum open |
| [`neos-2978205-isar`](instances/neos-2978205-isar/README.md) | **-11.925808687** | **-11.925808687** | **Optimal, computational global conclusion**; exact symmetry quotient and lift with no portable formal lower-bound trace |
| [`dws012-02`](instances/dws012-02/README.md) | **119443.31072434435 (new strict incumbent)** | **23459.58492171858** | Sibling-design transplant improves MIPLIB v36 by **449.99998531942**; global optimum open |
| [`core4284-1064`](instances/core4284-1064/README.md) | **1062** | **1055 (portable)** | Exact set-cover reduction and independently checked dual certificate; global optimum open |
| [`pb-grow22`](instances/pb-grow22/README.md) | **-449536** | **-449546 (solver)** | Exact symmetry quotient; numerical 10-unit interval without portable cutoff proof; global optimum open |
| [`ivu06`](instances/ivu06/README.md) | **142.864331576** | **135.900242315 (portable)** | Exact rational dual checked against all columns; global optimum open |
| [`core4872-1529`](instances/core4872-1529/README.md) | **1530** | **932 (portable)** | Independently replayed disjoint-row-packing certificate; global optimum open |
| [`ns1828997`](instances/ns1828997/README.md) | **8** | no new lower-bound-8 certificate | Exact 375-choice projection and cutoff-7 CNF; exact search remains unknown |
| [`neos-3634244-kauru`](instances/neos-3634244-kauru/README.md) | **1398.0156859 (strict)** | no new certified global bound | Equitable-minimax-clustering recovery; no incumbent improvement claimed |
| [`gmut-76-50`](instances/gmut-76-50/README.md) | **-14171397.8275 (strict)** | no new certified global bound | Public lower-looking witness is nonintegral; no incumbent improvement claimed |
| [`neos-3355323-arnon`](instances/neos-3355323-arnon/README.md) | no feasible witness | no infeasibility certificate | Exact order-CSP/CNF search remains unknown |
| [`assign1-10-4`](instances/assign1-10-4/README.md) | 422 | 422 | **Optimal, exact certificate** |
| [`fhnw-binpack4-58`](instances/fhnw-binpack4-58/README.md) | — | geometric contradiction | **Infeasible, exact certificate** |
| [`cvrpp-n16k8vrpi`](instances/cvrpp-n16k8vrpi/README.md) | 450 | 450 | **Optimal, exact dynamic program** |
| [`cvrpb-n45k5vrpi`](instances/cvrpb-n45k5vrpi/README.md) | **751 (new strict incumbent)** | **751** | **Optimal, mixed database/computational evidence**; no portable exact lower-bound trace |
| [`cvrpa-n64k9vrpi`](instances/cvrpa-n64k9vrpi/README.md) | **1,401 (new strict incumbent)** | **1,401** | **Optimal, mixed database/computational evidence**; exact MPS projection and rational 17+ bound, but no portable complete lower-bound trace |
| [`nj1`](instances/nj1/README.md) | **382.0606208032 (improved first strict incumbent)** | no new nontrivial strict global lower bound | Tree/compound search, 21 pair, 39 anchor-fixed triple, and 67 anchor-fixed quad closures, plus a zero-tolerance audit; global optimum open |
| [`nj2`](instances/nj2/README.md) | **382.0606208032 (improved first strict incumbent)** | no new nontrivial strict global lower bound | Exact lift, local-neighborhood closures, and zero-tolerance audit; global optimum open |
| [`nj3`](instances/nj3/README.md) | **382.0606208032 (first strict incumbent)** | no new nontrivial strict global lower bound | Exact `nj2 -> nj3` projection, label anchoring, local-neighborhood closures, and zero-tolerance audit; global optimum open |
| [`ns2122698`](instances/ns2122698/README.md) | **68,750 (strict repair)** | **62,785.565316 (strict)** | Exact primal/dual interval; global optimum open |
| [`scpl4`](instances/scpl4/README.md) | **259** | **214 (portable strict)** | Complete target-213 exact branch/dual replay; COPT terminal exclusion corroborates; global optimum open |
| [`ns1905797`](instances/ns1905797/README.md) | **13.98258 (new strict incumbent)** | **12.38858 (COPT, numerical)** | Serialized file passes zero-tolerance Fraction audit; 11.40% numerical gap; global optimum open |
| [`mining`](instances/mining/README.md) | **-833,589,149.2736538586882046** | **-835,361,895.5863052144840282387439 (strict)** | Exact certified interval; 0.2126642740% gap; global optimum open |
| [`z26`](instances/z26/README.md) | **-1,198** | **-1,646 (strict)** | Exact MPS-to-MIS interval; global optimum open |
| [`polygonpack4-7`](instances/polygonpack4-7/README.md) | **-51,837,707.95034043267785954996 (strict repair)** | no new global lower bound | Full submitted-MPS geometry audit; no strict incumbent improvement; global optimum open |
| [`polygonpack4-15`](instances/polygonpack4-15/README.md) | **-63,613,612.411253203798895776945039... (strict repair)** | no new global lower bound | Exact recovered geometry, radius/object neighborhoods and mask screening; no MIPLIB headline improvement; global optimum open |
| [`polygonpack5-15`](instances/polygonpack5-15/README.md) | **-55,494,687.647606651289167114364938... (strict repair)** | no new global lower bound | Improves the only audited official literal-zero solution but not the MIPLIB tolerance headline; global optimum open |
| [`set3-09`](instances/set3-09/README.md) | **176497.152425682499961401493852... (strict repair)** | no new certified global bound | BOM-aware Decimal reconstruction and period/item/Hamming neighborhoods; global optimum open |
| [`neos-5266653-tugela`](instances/neos-5266653-tugela/README.md) | **65,257.573990387 (new strict incumbent)** | no new certified global bound | Three-vehicle-block LNS and two exact original-MPS audits; improves MIPLIB by 247.6265848893; global optimum open |
| [`neos-3691541-lonja`](instances/neos-3691541-lonja/README.md) | **0.0918239856 (strict)** | no new certified global bound | Exact subset witnesses plus complete-hint CP-SAT; public lower-valued pattern fails zero-tolerance feasibility; global optimum open |
| [`dfn-bwin-DBE`](instances/dfn-bwin-DBE/README.md) | **73,623.79** | **73,623.79** | **Optimal, exact spanning-tree DP and cost exclusion** |
| [`fhnw-binschedule2`](instances/fhnw-binschedule2/README.md) | **2,428** | **2,428** | **Optimal, exact endpoint clique/parity certificate** |
| [`fhnw-binschedule0`](instances/fhnw-binschedule0/README.md) | **15,958** | **15,958** | **Optimal, exact interval-order path-cover certificate** |
| [`fhnw-binschedule1`](instances/fhnw-binschedule1/README.md) | **55,158** | **55,158** | **Optimal, exact interval-order path-cover certificate** |
| [`fhnw-schedule-paira100`](instances/fhnw-schedule-paira100/README.md) | **-15.113116512593402 (strict)** | **-15.113116512593402 (Gurobi + audited valid cuts)** | **Computational optimum**; official lower headline is nonintegral, so no numerical primal improvement is claimed |
| [`fhnw-schedule-paira200`](instances/fhnw-schedule-paira200/README.md) | **-19.369961204645204 (new strict incumbent)** | **-19.369961204645204 (Gurobi + audited valid cuts)** | **Computational optimum**; independent rerun and original-MPS audit |
| [`fhnw-schedule-pairb200`](instances/fhnw-schedule-pairb200/README.md) | **-19.3699612046452058100 (new strict incumbent)** | **-19.3699612046452058100 (Gurobi + audited valid cuts)** | **Computational optimum**; independent rerun and Pair-A cross-check, no portable formal lower-bound proof |
| [`fhnw-schedule-paira400`](instances/fhnw-schedule-paira400/README.md) | **-36.27696674236886 (new strict incumbent)** | **-36.27696674236886 (safe suffix master)** | **Computational optimum**; two master runs and Pair-A/Pair-B full-row audits |
| [`fhnw-schedule-pairb400`](instances/fhnw-schedule-pairb400/README.md) | **-36.27696674236886 (new strict incumbent)** | **-36.27696674236886 (independent safe suffix master)** | **Computational optimum**; two safe runs, cross-formulation audit, invalid old cuts explicitly rejected |
| [`rmine11`](instances/rmine11/README.md) | **-2508.404143999999991662 (strict)** | **-2521.353274311517894 (portable exact)** | 394 pair, 70 clique and 5 genuine triple-cover cuts plus flow=cut certificate; global optimum open |
| [`rmine13`](instances/rmine13/README.md) | **-3495.3706609999999806509 (strict repair)** | **-3504.689959073912780 (portable exact)** | Rounded public tolerance vector and closure flow=cut certificate; structured neighborhoods tested; global optimum open |
| `rmine14` | **-4276.1673149999999842439 (new strict incumbent)** | **-4310.694703815852333 (portable exact)** | Historical open instance; exact Decimal primal audit and closure flow=cut replay; global optimum open |
| [`rmine15`](instances/rmine15/README.md) | **-5018.823005000000004879 (new strict incumbent)** | **-5042.036233392018593 (portable exact)** | 34-block exchange; 121 pair and 61 clique cuts; exact primal and flow=cut audits; global optimum open |
| [`rmine21`](instances/rmine21/README.md) | **-10618.7507269999999491342 (strict repair)** | **-10679.232567260660741 (portable exact)** | Exact 1,441,651-row primal replay and closure flow=cut certificate; global optimum open |
| [`rmine25`](instances/rmine25/README.md) | **-15541.66927699999998289011 (strict repair)** | **-15667.918862520611901 (portable exact)** | Exact 2,953,849-row primal replay and cross-host closure certificate verification; global optimum open |
| [`neos-3594536-henty`](instances/neos-3594536-henty/README.md) | **401,092** | **401,092 (Gurobi/COPT)** | **Computational optimum**; exact primal audit, no portable exact lower-bound certificate |
| [`xmas10-2`](instances/xmas10-2/README.md) | -497 (497 cells) | 511 cells official; 515 study solver | Best known path reproduced; extensive cell-projection/LNS search; global optimum open |
| [`neos-4533806-waima`](instances/neos-4533806-waima/README.md) | 4,870 (exact audit) | 3,956 (solver) | Exact aggregation and path-component LNS completed; no improvement; global optimum open |
| [`t1722`](instances/t1722/README.md) | 108,953 (strict) | no new bound | Exact connected exchanges through five blocks and association-guided repair completed; global optimum open |
| [`bab3`](instances/bab3/README.md) | -656,214.95420 (strict) | no new bound | Exact fixed-unassigned 224-block categorical neighborhood closed; global optimum open |
| [`lr1dr02vc05v8a-t360`](instances/lr1dr02vc05v8a-t360/README.md) | 123,046.81611861245 (strict normalized) | no new bound | Route RVND/ILS and capacity-preserving compound exchanges tested; global optimum open |
| [`neos-3009394-lami`](instances/neos-3009394-lami/README.md) | 5.5 | 5.5 | **Optimal, exact Hall/matching certificate** |
| [`neos-2629914-sudost`](instances/neos-2629914-sudost/README.md) | 48,180 | 48,180 | **Optimal, exact QAP/cut-enumeration certificate** |
| [`allcolor58`](instances/allcolor58/README.md) | **42** | **42** | **Optimal, exact parity certificate and validated witness** |
| [`graph40-80-1rand`](instances/graph40-80-1rand/README.md) | **-7** | **-7** | **Optimal, original-MPS/CNF/LRAT certificate** |
| [`bppc6-06`](instances/bppc6-06/README.md) | **208** | **208** | **Optimal, tight-profile CNF/LRAT certificate and exact witness** |
| [`neos-4360552-sangro`](instances/neos-4360552-sangro/README.md) | **-8** | **-8** | **Optimal, exact active-layer quotient and A=9 relaxed infeasibility** |
| [`ns1631475`](instances/ns1631475/README.md) | **11,100** | **11,100** | **Optimal, exact cyclic-cutwidth enumeration and audited witness** |
| [`neos-4355351-swalm`](instances/neos-4355351-swalm/README.md) | **33.45763** | **33.45763** | **Optimal, exact state-Steiner DP and zero-violation witness** |
| [`minutedispatchstrategy`](instances/minutedispatchstrategy/README.md) | **3,109.9034777596576** | **3,109.9034777596576 (Gurobi)** | **Repository computational closure; official page still `open`**; strict primal audit, not yet incorporated into or confirmed by MIPLIB, and no portable exact lower-bound certificate |
| [`shs1042`](instances/shs1042/README.md) | **11,070.7016616034 (strict repair)** | **10,905.7397762548 (solver)** | 1.4901% local reproducible gap; article partition and truck-radius-2 neighborhoods closed; global optimum open |
| [`sing5`](instances/sing5/README.md) | **18,778,435.60767737 (strict)** | **18,462,676.77864 (locally reproducible solver LB; 1.6815% gap)** | Imported run improves the prior local LB by 19,778.272826703; archived PDF-only LB 18,605,207.3 remains stronger; runtime metadata is inconsistent; global optimum open |
| [`sing11`](instances/sing11/README.md) | **19,108,639.4603941927675439822 (strict repair)** | **18,853,382.0323116 (solver; 1.3358% gap)** | 1,200 s root-cut LB improves archived PDF-only LB by about 76,817.9; 74/74 blocks and 6 selected groups closed conditionally; global optimum open |
| [`sing17`](instances/sing17/README.md) | **36,161,699.3779386893546367410 (strict numerical polish)** | **35,556,219.47983733 (locally reproducible solver LB; 1.6744% gap)** | Same integer pattern and only 0.000893823 lower; 50/50 blocks closed conditionally; archived PDF-only LB 35,599,182.4 is stronger; global optimum open |
| [`scpj4scip`](instances/scpj4scip/README.md) | **128** | **107 (strict)** | Exact branch/dual certificates improved the lower bound; global optimum open; experiments paused |
| [`scpk4`](instances/scpk4/README.md) | **318** | **283 (strict)** | Exact domination and independently replayed target-282 branch/dual certificate; global optimum open |
| [`graphdraw-opmanager`](instances/graphdraw-opmanager/README.md) | **99,445.5** | **58,950 (exact global certificate)** | New global geometric proof; historical four-rectangle local exclusion remains separate; global optimum open |
| [`milo-v12-6-r1-75-1`](instances/milo-v12-6-r1-75-1/README.md) | **1,153,756.398205675** | **1,125,907.0416245167 (solver)** | 2.4138% numerical gap; 5,236 fixed-topology tests; global optimum open |
| [`comp12-2idx`](instances/comp12-2idx/README.md) | 277 | **165 (solver)** | Feasible; global optimum open; prior radius-10 local result retained |
| [`dano3mip`](instances/dano3mip/README.md) | 664.020833333333 | 578.2171855753 | Feasible; global optimum open |
| [`cdc7-4-3-2`](instances/cdc7-4-3-2/README.md) | -307 | -381 | Feasible; all exchanges through 4→5 ruled out |
| [`bley_xs1`](instances/bley_xs1/README.md) | 3,855,895.86 | 3,532,608.740610 | Feasible; global optimum open |
| [`bley_xs1noM`](instances/bley_xs1noM/README.md) | **3,855,895.86 (strict incumbent)** | **3,344,924.0428 (solver, 720 s)** | Equivalent Big-M strengthening improves same-budget numerical bound by 554.6058; global optimum open |
| [`s82`](instances/s82/README.md) | **-33.7970576238223 (strict public point)** | exact structural bound **max sum(A8)=36** | Full objective open; high-level acceptance count globally optimal and line 4 conditionally optimal |
| [`cmflsp40-36-2-10`](instances/cmflsp40-36-2-10/README.md) | **66,452,236.4536 (strict repair)** | **65,928,415.3068 (solver)** | 985 exact item/period neighborhoods closed; 0.7883% global gap; no strict primal improvement |
| [`datt256`](instances/datt256/README.md) | no feasible point | local infeasibility certificates | Global feasibility open |
| [`supportcase30`](instances/supportcase30/README.md) | no feasible point; best partial **987/1,024** | 37 covering rows remain | Global feasibility open |
| [`milo-v13-4-3d-4-0`](instances/milo-v13-4-3d-4-0/README.md) | 358,152.26219370891 | **221,230.41433552347 (solver)** | Same verified design; prior member-radius-7 result retained; global optimum open |
| [`gsvm2rl9`](instances/gsvm2rl9/README.md) | 7,438.181167767967 (strict) | 2,289.659530409 | Feasible; no official-target improvement within `z` radius 8; global optimum open |
| [`gsvm2rl11`](instances/gsvm2rl11/README.md) | 18,539.12716192643 (strict) | 2,096.755457820071 | Feasible; sparse-exchange prototypes tested; global optimum open |
| [`n3700`](instances/n3700/README.md) | 1,247,295 (strict) | 1,063,103.147061621 | Feasible; fixed-charge/network repair tested; global optimum open |
| [`siena1`](instances/siena1/README.md) | 10,449,008.9 (verified @ `1e-9`) | 10,219,502.195349596 | Feasible; structure-specific decomposition attempts tested; global optimum open |
| [`neos-3355120-tarago`](instances/neos-3355120-tarago/README.md) | -11,110,906.689290019 (verified @ `1e-9`) | -11,123,832.676970437 | Feasible; incumbent-centered binary exchange attempted; 0.1163% gap remains |
| [`liu`](instances/liu/README.md) | **1,082 (new strict solution)** | 1,074 (area + even-lattice certificate) | Feasible; target-1,080 critical-path study closes two restricted neighborhoods, but global optimum remains open |
| [`eva1aprime5x5opt`](instances/eva1aprime5x5opt/README.md) | -17.94807560443689 (strict) | -458.919072061 | Feasible; no `1e-6` improvement within bit radius 8; global optimum open |
| [`ramos3`](instances/ramos3/README.md) | 186 | 156 (covering-code bound) | Feasible; strict local optimality proved to bit radius 7; global optimum open |
| [`graphdraw-mainerd`](instances/graphdraw-mainerd/README.md) | 38,842 (exact reconstruction) | **31,882 (exact global certificate)** | New global geometric proof; historical six-rectangle local exclusion remains separate; global optimum open |
| [`sorrell7`](instances/sorrell7/README.md) | -198 (code size 198) | -210 published; -216 study solver | Feasible; any improvement must change at least 27 bits; global optimum open |
| [`neos-5045105-creuse`](instances/neos-5045105-creuse/README.md) | 20.571410408673 (Gurobi-accepted) | 19.932229270717 | Feasible under solver tolerances; combined observed gap 3.1071%; strict verification and global optimum open |
| [`nag`](instances/nag/README.md) | 930 (verified @ `1e-9`) | 550.540540540541 | Feasible under the stated tolerance; global optimum open |
| [`fastxgemm-n3r21s3t6`](instances/fastxgemm-n3r21s3t6/README.md) | **2,147 (external-derived; strictly verified)** | **93** | Strict interval `[93,2147]`; LB is our proof, UB is excluded from our primal count; global optimum open |
| [`fastxgemm-n3r22s4t6`](instances/fastxgemm-n3r22s4t6/README.md) | **1,150 (external-derived; strictly verified)** | **90** | Strict interval `[90,1150]`; LB is our proof, UB is excluded from our primal count; global optimum open |
| [`fastxgemm-n3r23s5t6`](instances/fastxgemm-n3r23s5t6/README.md) | **153 (BILR 2018; strictly verified)** | **90** | Strict interval `[90,153]`; LB is our proof, UB is excluded from our primal count; global optimum open |
| [`circ10-3`](instances/circ10-3/README.md) | **242** | 242 published | **Optimal, exact MPS crosswalk + published exhaustive result** |
| [`genus-sym-g31-8`](instances/genus-sym-g31-8/README.md) | **-23 (genus 3)** | -23 exhaustive result | **Optimal, specialized exact exhaustive computation**; no standalone proof trace |
| [`genus-g31-8`](instances/genus-g31-8/README.md) | **-23 (genus 3)** | -23 exhaustive result | **Optimal, same graph and exact exhaustive result**; no standalone proof trace |
| [`genus-sym-grafo5708-48`](instances/genus-sym-grafo5708-48/README.md) | **-21 (genus 4)** | -21 exhaustive result | **Optimal, specialized exact exhaustive computation**; no standalone proof trace |
| [`graph40-20-1rand`](instances/graph40-20-1rand/README.md) | -15 (15 cuts) | -15 published, graph identity not certified | Feasible; global optimality not locally certified |
| [`supportcase39`](instances/supportcase39/README.md) | **-1,085,083.856820570460** | -1,085,325.230699 root | **New strict incumbent** from Gaussian-boundary block search; global optimum open |
| [`ex1010-pi`](instances/ex1010-pi/README.md) | 233 | 224 solver | Exact kernelization; global optimum open |
| [`f2000`](instances/f2000/README.md) | 1,810 | 1,332 root | Feasible minimum-prime-implicant witness; global optimum open |
| [`graph40-40-1rand`](instances/graph40-40-1rand/README.md) | **-9 (9 cuts)** | **-9** | **Optimal, original-MPS/CNF/LRAT certificate** |
| [`genus-g61-25`](instances/genus-g61-25/README.md) | -40 (genus 10; MPS tolerance `1e-6`) | **-42 (exact; genus ≥9)** | Complete 44-face exclusion; 42-face target unresolved |
| [`genus-sym-g62-2`](instances/genus-sym-g62-2/README.md) | -38 (MPS tolerance `1e-6`) | **-40 (exact)** | Complete short-face catalogue and rational dual; optimum open |
| [`d20200`](instances/d20200/README.md) | 12,237 | 12,232 solver; 12,230 independently exact | Custom tree incomplete: 33 pending subtrees; no new bound |
| [`neos-3603137-hoteo`](instances/neos-3603137-hoteo/README.md) | no feasible point | CP and SAT UNKNOWN | Global feasibility open; no UNSAT proof |
| [`pythago7825`](instances/pythago7825/README.md) | — | published UNSAT theorem | **Infeasible, exact encoding/core crosswalk + published theorem**; proof archive not replayed locally |
| [`a2864-99blp`](instances/a2864-99blp/README.md) | **-257** | -257 published theorem | **Optimal, exact geometry crosswalk + published theorem**; theorem computation not replayed locally |

All minimization objectives use the signs present in the original MPS. For `cdc7-4-3-2`, objective `-307` represents a code of size 307.

## Latest studies and full-framework trials

The September 8 `sing` family study (source path: `docs/sing-family-2026-09-08.zh.md`)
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
[`neos-4355351-swalm`](instances/neos-4355351-swalm/README.md) reduces to a 10,531-state,
four-terminal directed Steiner problem with forbidden turns; exact integer-cost
subset DP and a zero-violation MPS witness meet at **33.45763**.
[`minutedispatchstrategy`](instances/minutedispatchstrategy/README.md) exposes six primary
binary schedules across 1,440 minutes and has a repository-side numerical
closure from Gurobi at **3,109.9034777596576** while its official MIPLIB status
remains `open`.  A nominally lower COPT window result is archived as a
numerical counterexample: its `7.58e-7` row violation disappears only by raising
the objective back to the strict value.

The September 7 packages add two structure-specific results.
[`ns1631475`](instances/ns1631475/README.md) is closed at **11,100** by recovering the
15-node all-pairs-flow ring directly from the original MPS and exhaustively
excluding cyclic cutwidth at most 21,900.  For
[`scpj4scip`](instances/scpj4scip/README.md), an exact dominance certificate shrinks the
99,947-column set-cover model to 6,510 equivalent columns, and independently
replayed branch/dual certificates exclude objectives 105 and 106.  Its strict
interval is **[107, 128]**; target 107 remains unresolved, and all long runs are
paused.

A further September 7 three-candidate study proves the independently replayed
global lower bound **283** for [`scpk4`](instances/scpk4/README.md). Exact domination
removes 86,293 of 100,000 columns, and a 27-node integer-dual branch certificate
excludes objective at most 282. The same study reconstructs
[`graphdraw-opmanager`](instances/graphdraw-opmanager/README.md) as an exact compact
48-rectangle model and solver-certifies the public layout against every strict
improvement moving at most four rectangles. For
[`milo-v12-6-r1-75-1`](instances/milo-v12-6-r1-75-1/README.md), 5,236 fixed-topology
tests found no improving local move and a 900-second Gurobi run reduced the
numerical gap to 2.4138%. Neither of the latter two results is a global proof.

The same September 7 proof-producing pass closes
[`graph40-40-1rand`](instances/graph40-40-1rand/README.md) at **-9**.  A full audit maps
all 360,900 original rows to cut packing, the deterministic 25,519-clause CNF
rules out ten cuts, and both `drat-trim` and an independent LRAT checker verify
the refutation.  The prior paper-identity caveat is no longer relevant to the
local optimum claim.

The September 7 investigation solves
[`fhnw-binschedule0`](instances/fhnw-binschedule0/README.md) at **15,958**, improving the
public 16,088 incumbent by 130. The proof eliminates the endpoint coordinates,
uses a maximum-matching/minimum-path-cover certificate to derive an endpoint
sum lower bound of 31,914, and applies the even load lattice; the lifted witness
passes all 58,085 original rows. The same interval-order route solves
[`fhnw-binschedule1`](instances/fhnw-binschedule1/README.md) at **55,158**, improving the
public 55,198 incumbent by 40. Its 773 forced endpoint items yield a certified
endpoint-sum lower bound of 110,316; a five-second CPU-only compact COPT oracle
constructs the matching witness, which passes all 772,872 original rows. The
same study improves
[`supportcase39`](instances/supportcase39/README.md) from -1,085,080.906934894484 to
**-1,085,083.856820570460** using exact-validated sliding 11x11 neighborhoods
on the recovered Gaussian projector grid. For `ex1010-pi`, proof-logging
RoundingSat and a new incumbent-private-row core were executed, but both timed
out without a VeriPB conclusion, so its 224--233 interval remains open.

The September 6 direct-API investigations added two self-contained global
optimum proofs: [`dfn-bwin-DBE`](instances/dfn-bwin-DBE/README.md) at 73,623.79 and
[`fhnw-binschedule2`](instances/fhnw-binschedule2/README.md) at 2,428. Six substantive
API research turns used 233,265 tokens. Both final verifiers parse the original
MPS directly with exact arithmetic and call no optimizer; raw API responses and
machine-specific runtime metadata were excluded from publication.

Two subsequent direct-API studies used seven substantive turns and 145,217
tokens. The later structural pass on
[`neos-3594536-henty`](instances/neos-3594536-henty/README.md) eliminates all 4,966
free signed-flow variables, leaving component balances and node parity. It
finds and exactly audits **401,092**, improving the official 401,223 value by
131, while independent zero-gap Gurobi and COPT runs close the reduced model.
The lower-bound evidence remains solver-based rather than a portable exact
certificate.
[`xmas10-2`](instances/xmas10-2/README.md) reproduced and audited the 497-cell path and
tested both an exact cell-only projection and solver-free window search, but
did not improve the official 497--511 interval.

The segmented direct-API study of
[`neos-4533806-waima`](instances/neos-4533806-waima/README.md) used nine substantive
turns and 180,370 tokens. It proved an exact 44,904-variable aggregation and a
four-disjoint-path coupling graph, then tested all four single-path and all six
two-path large neighborhoods under the global 30-minute solver cap. The public
4,870 solution was exactly audited, the global baseline reached numerical
lower bound 3,956, and no better incumbent or global proof was found.

The later [`bppc6-06`](instances/bppc6-06/README.md) investigation closes the remaining
target 207 and proves **OPT = 208**. An exact combinatorial weight equality
reduces the target to a 1,541,322-clause CNF; both `drat-trim` and an independent
positive-hint LRAT checker verified UNSAT, while the 208 witness has zero
original-MPS violation. The 2.65 GiB CNF/DRAT/LRAT files are retained outside
Git with byte sizes and SHA-256 hashes; compact mappings, code, and replay
results are archived in the instance directory.

The ten-instance publication, 2026-09-06 (source path: `docs/ten-instance-results-2026-09-06.zh.md`)
adds four previously unarchived instances and imports the latest results for six
existing ones. Four of these ten now have global conclusions: `assign1-10-4` (422),
`graph40-80-1rand` (-7), `bppc6-06` (208), and infeasible
`fhnw-binpack4-58`. The graph and later bppc optimum proofs are newly added to
this repository's global count. Complete compact certificates,
frozen mathematical source, and per-instance evidence are in the
curated study snapshot (source path: `studies/ten-instance-2026-09-06`). Large incomplete trees
remain outside Git; their hashes and precise verification limitations are recorded.

The 2026-09-05 structural investigation of 15 open instances (source path: `docs/top15-structural-investigation-2026-09-05.md`)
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

The complete `fastxgemm` family package (source path: `studies/fastxgemm-family-2026-09-09`)
now archives all three open N3 instances. Current strict UBs are `2147/1150/153`:
the first two are BILR-derived truncations and the third is the published BILR
construction. All are excluded from our primal-contribution count. This repository's
new optimization contributions are the global lower-bound proofs `93/90/90`; it also
archives provenance, exact audits, scoped searches, reproduction scripts, and logs.

The autonomous-workflow rerun on September 5, 18:47-19:11 (source path: `instances/allcolor58/framework-runs/20260905-184627/operator-audit.md`)
used 175,930/200,000 tokens. Eleven structural diagnostics ran (six completed, five
errors; 60.94s combined runtime), but no optimization/search algorithm produced a new
candidate or proof. Eight web searches timed out. The prior verified incumbent 258
remains unchanged. A post-run original-MPS check excludes the proposed objective-zero
target. No Gurobi/COPT optimization or GPU work was used. This negative result does
not change coverage or globally verified counts; full failure analysis is linked above.

The 2026-09-05 `allcolor58` research-agent-v3 trial (source path: `instances/allcolor58/framework-runs/20260905-151556/operator-audit.md`)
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
common/                    shared solution readers and exact MPS checker
docs/                      cross-instance reports
instances/<instance>/
  README.md                result and proof scope
  input/                   original compressed .mps.gz
  scripts/                 instance-specific analysis and search code
  solutions/               public, generated, and verified solutions
  artifacts/               recovered structures and exact certificates
  logs/                    raw solver output
  reports/                 long-form study notes
tools/sync_from_workspace.ps1
studies/ten-instance-2026-09-06/  curated ten-instance snapshot and frozen evidence
tools/replay_ten_certificates.py  no-search certificate replay
```

Uncompressed `.mps` files are deliberately excluded: the compressed originals are sufficient and avoid storing duplicate data. The SHA-256 of every input appears in its instance README.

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

The current screening of relatively small upstream open instances is recorded in Small Open MIPLIB Candidates (source path: `docs/open-small-candidates.md`).

<!-- AUTO-EXPERIMENT-INDEX:START -->
## Archived controller-run index

Framework-indexed historical runs: **8**. This table is generated from each
controller run's original `instances/*/result.json` and records what that run
knew when it stopped. It does **not** reflect later exact investigations; in
particular, its `allcolor58`, `a2864-99blp`, and `pythago7825` rows are
superseded by the global conclusions in the manually curated table above.

| Instance | Status | Best primal | Verified primal | Best dual | Gap | Solvers |
|---|---|---:|---:|---:|---:|---|
| [`a2864-99blp`](instances/a2864-99blp/README.md) | feasible_verified_at_tolerance | -72 | -72 | -13841 | 191.236111111111 | copt, custom-python, gurobi |
| [`allcolor58`](instances/allcolor58/README.md) | feasible_solver_accepted | 0 | — | — | — | custom-cpp, custom-python |
| [`gsvm2rl11`](instances/gsvm2rl11/README.md) | feasible_verified_at_tolerance | 18539.1271131057 | 18539.1271619264 | 2096.75545782007 | 0.886901069018625 | copt, custom-python, gurobi |
| [`n3700`](instances/n3700/README.md) | feasible_verified_at_tolerance | 1244035.98328589 | 1247295 | 1063103.14706162 | 0.145440195183397 | copt, custom-python, gurobi |
| [`nag`](instances/nag/README.md) | feasible_verified_at_tolerance | 930 | 930 | 550.540540540541 | 0.408020924149956 | copt, gurobi |
| [`neos-3355120-tarago`](instances/neos-3355120-tarago/README.md) | feasible_verified_at_tolerance | -11110906.68929 | -11110906.68929 | -11123832.6769704 | 0.00116336029469853 | copt, custom-python, gurobi |
| [`pythago7825`](instances/pythago7825/README.md) | unknown | — | — | 0 | — | copt, custom-cpp, custom-python, gurobi |
| [`siena1`](instances/siena1/README.md) | feasible_verified_at_tolerance | 10449008.9 | 10449008.9 | 10219502.1953496 | 0.021964447235795 | copt, custom-python, gurobi |
<!-- AUTO-EXPERIMENT-INDEX:END -->
