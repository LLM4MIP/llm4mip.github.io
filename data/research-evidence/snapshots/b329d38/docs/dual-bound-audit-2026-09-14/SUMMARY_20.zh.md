# Lower-bound review for 20 MIPLIB instances

Compiled on 2026-09-14. This report summarizes earlier reviews, exact certificate replays, literature checks, and follow-up checks for the last two instances. Compilation used the saved records for the 20 instances without new solver runs. The execution records document what was reviewed and support the recorded verification decisions.

The review checked the assumptions and model correspondence for published theorems. A reduction had to cover every original feasible solution or give a replacement of no greater cost. Plausible global solver logs were accepted when their model scope was established. The evidence column distinguishes independent exact certificates, transfers of published results, and numerical support.

All 20 instances were reviewed and have a reported bound. The evidence includes 9 local exact combinatorial or certificate proofs, 2 transfers of published results, and 2 CVRP cases that combine external fixed-fleet results with model proofs and computational exclusions. The remaining 7 include numerical global solver evidence. A total of 19 passed their respective criteria. The review adopted a new numerical bound for minutedispatchstrategy while retaining the unresolved discrepancy with the feasible value in the old PDF. The cmflsp result passed the numerical log criterion, and the original global runner remains unavailable.

The old COPT lower bounds are from the frozen tmptxs67slf.pdf and the dual column saved in case_index.json. Differences are descriptive comparisons with that archived baseline. The symbol “≈” identifies numerical evidence, and API values are reported at their recorded precision. The five fhnw cases use corrected exact values. The two graphdraw cases use new global certificates completed in a follow-up.

|No.|Instance|Adopted lower bound|Lower bound in the old COPT PDF|Evidence|Finding|
|---:|---|---:|---:|---|---|
|1|[circ10-3](cases/circ10-3.zh.md)|242|141|Transfer of a published computation|Pass|
|2|[a2864-99blp](cases/a2864-99blp.zh.md)|-257|-282.960474|Exact transfer of a published theorem|Pass|
|3|[ramos3](cases/ramos3.zh.md)|156|146.482178|Exact combinatorial proof and exhaustive finite-model audit|Pass|
|4|[sorrell7](cases/sorrell7.zh.md)|-210|-223.02692|Exact combinatorial proof and full-model audit|Pass|
|5|[cvrpb-n45k5vrpi](cases/cvrpb-n45k5vrpi.zh.md)|751|0|Exact original-MPS projection, external fixed-fleet result, and numerical exclusion|Pass|
|6|[cvrpa-n64k9vrpi](cases/cvrpa-n64k9vrpi.zh.md)|1401|0|Exact original-MPS projection, external result, numerical exclusions, and exact larger-fleet certificate|Pass|
|7|[fhnw-schedule-paira100](cases/fhnw-schedule-paira100.zh.md)|-15.113116512593401992|-23.8016842|Exact branch dual certificate and exact original-MPS solution|Pass|
|8|[fhnw-schedule-paira200](cases/fhnw-schedule-paira200.zh.md)|-19.36996120464520581|-46.9081453|Exact branch dual certificate and exact original-MPS solution|Pass|
|9|[fhnw-schedule-pairb200](cases/fhnw-schedule-pairb200.zh.md)|-19.36996120464520581|-51.5610835|Exact branch dual certificate and exact original-MPS solution|Pass|
|10|[fhnw-schedule-paira400](cases/fhnw-schedule-paira400.zh.md)|-36.276966742368865136|-95.8844179|Exact branch dual certificate and exact original-MPS solution|Pass|
|11|[fhnw-schedule-pairb400](cases/fhnw-schedule-pairb400.zh.md)|-36.276966742368865136|-98.8384308|Exact branch dual certificate and exact original-MPS solution|Pass|
|12|[neos-3594536-henty](cases/neos-3594536-henty.zh.md)|≈401092|397821.689|Exact structural reduction and numerical closure by two solvers|Pass|
|13|[minutedispatchstrategy](cases/minutedispatchstrategy.zh.md)|≈3109.9034777596576|3109.78686|Original-model numerical closure with a recorded discrepancy|New numerical bound adopted, old PDF discrepancy unresolved|
|14|[graphdraw-mainerd](cases/graphdraw-mainerd.zh.md)|31882|31493.2257|Exact geometric projection and dual certificates for four direction branches|Pass|
|15|[graphdraw-opmanager](cases/graphdraw-opmanager.zh.md)|58950|56741.4457|Exact geometric projection and dual certificates for four direction branches|Pass|
|16|[cmflsp40-36-2-10](cases/cmflsp40-36-2-10.zh.md)|≈65928415.306808524|64134678.7|Original-model reconstruction and historical global numerical solver evidence|Pass under numerical criterion, original runner unavailable|
|17|[siena1](cases/siena1.zh.md)|≈10219502.195349596|10214130.1|Traceable original MPS and runner with historical global solver evidence|Pass|
|18|[neos-3355120-tarago](cases/neos-3355120-tarago.zh.md)|≈-11123832.676970437|-11712060.9|Traceable original MPS and runner with historical global solver evidence|Pass|
|19|[nag](cases/nag.zh.md)|≈550.5405405405405|465|Traceable original MPS and runner with historical global solver evidence|Pass|
|20|[sing11](cases/sing11.zh.md)|≈18853382.0323116|18776564.1|Original MPS and historical root-node numerical bound|Pass|

The full report records the proof chain for each instance (source path: `docs/dual-bound-audit-2026-09-14/PROOF_REVIEW_20.zh.md`).
