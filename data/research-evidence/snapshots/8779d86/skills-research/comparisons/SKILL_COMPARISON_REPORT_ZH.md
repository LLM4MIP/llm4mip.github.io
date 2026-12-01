# Complete Experimental Comparison of General, Primal and Dual Skills

Report date: 2026-09-20. Covers the same 20 minimization MIPLIB instances and COPT terminal replays for 18 of the Dual Skill instances.

## 1. Conclusions and scope

The available evidence supports these main conclusions: general skill improved several primal results and proof outputs; dedicated dual skill substantially strengthened final global Gurobi lower bounds on most instances; dedicated primal skill improved the general solutions on graphdraw and r4l4, but did not outperform general across the entire sample. The value of each skill depends on the instance, search objective, budget, starting information and numerical acceptance policy.

All main comparisons use historical **Gurobi** results, without selecting per-instance maxima across COPT and Gurobi. This aligns solver families, but historical Gurobi minor versions, thread counts and budgets still differ. The comparison is an auditable historical description, not a randomized controlled causal experiment changing only the skill. Existing COPT data are compared separately.


| Comparison (first arm versus second) | Metric | Wins / ties / losses | Explanation |
| --- | --- | --- | --- |
| general vs no research skill | Selected P; absolute threshold 1e-7 | 11 / 9 / 0 | 20 cases; includes 6 general tolerance-tier points |
| general vs no research skill | Original-global D | 8 / 0 / 12 | 20 cases; larger D is better |
| general vs no research skill | Common symmetric gap | 9 / 0 / 11 | 20 cases; smaller gap is better |
| primal vs general | Selected P; absolute threshold 1e-7 | 3 / 12 / 5 | Raw numerical counts over 20 cases; not directly a valid feasible-solution ranking |
| dual（Gurobi）vs general | Strongest accepted global D | 16 / 2 / 2 | 20 cases; numerical and independent-certificate evidence marked separately |
| dual (Gurobi) vs no research skill | Strongest accepted global D | 17 / 1 / 2 | Historical comparison over 20 cases |
| dual COPT terminal vs original Gurobi | Exact stored numerical D | 2 / 3 / 13 | 18 cases; same selected final routes replayed, with different hosts and some parameter meanings |
| dual COPT vs original COPT (10h) | Final D within the COPT family | 10 / 0 / 7 | 17 valid pairs; 1 original COPT abort; models and budgets not fully matched |


The clearest individual primal findings are: primal improves on general by 5 on graphdraw and 35,658 on r4l4; general improves on primal by approximately 0.6 on oparau. Both groups close the same instances, ns1456591 and sandon, with exact certificates: “2 + 2” does not mean 4 distinct solved problems.

This report gives no overall champion score combining P, D, evidence strength and time. Primal Skill did not search for global dual bounds, so those fields remain empty. Dual Skill supplies no complete primal results suitable for the same ranking as the other three arms. Missing metrics are neither zero nor failures.

## 2. Data sources and experiment identities

“No skill” means AI research without this dedicated structure-research skill. It still includes structural analysis, targeted experiments and general tools; it is not a default solver run on the original MPS. General was historically named milp-structure-research. Primal and Dual are mip-primal-improve and mip-dual-improve, respectively.

The supplied read-first Markdown file had a broken relative link from the current root. The complete corresponding release was found under worktrees/publish-primal-skill-20260920. The original dual experiment’s top-level report_zh.md belonged to the older general experiment and was explicitly excluded as a dual result source.


| Arm | Run ID / authoritative result | Historical solver | Scope and objective |
| --- | --- | --- | --- |
| No research skill | miplib20_controlled_20260911T1453CST; final 4 cases use batch5_clean_20260913T0052CST | Gurobi 13.0.1 / 13.0.2 | General research on 20 cases |
| general | controlled_miplib20_20260911_1451 | Mainly 13.0.1; local exception 13.0.2 | Structural research on 20 cases, covering P / D / proofs |
| primal | mip_primal_skill20_20260914T2328CST | Gurobi 13.0.2 | Feasible-solution improvement on 20 cases |
| Dual main experiment | miplib20_dual_skill_20260917T0231CST | Gurobi 13.0.2 | Global lower-bound improvement on 20 cases |
| Dual COPT replay | copt_replay_core/comparison.csv | COPT 8.0.4 | 18 selected final routes; terminal replay only |
| External COPT10h | Transcribed screenshot values retained in the replay package | Version unconfirmed | 18-case subset used here, with 17 valid D values; matched by name |


Model identity checks passed: compressed-model digests match instance by instance across all 20 general, primal and dual cases. The no-skill batches mix compressed and decompressed model digests; each matches the corresponding digest retained by primal. This checks stored SHA-256 chains and source files, without freshly decompressing and hashing every original MPS. External COPT10h lacks model SHA-256 values and cannot receive the same identity check. See model_identity_audit.csv.

All three historical skills have frozen versions. General: f8a09b104f0af3786b2e702f60dde3de7fd54a1aac581dff9bdd8a3325c84b4f; Primal: 1bab6d94a097dcb4f0506a4b03120aee57fa9c829ca7250ed066fd7782feb341; Dual: 61cc3bbe39f9b690ff6b0115cc7bb02475b786e6732af7de727b5b5280d16535. The current COPT-first policy was introduced later; it does not mean these historical experiments used COPT.

## 3. Comparison rules

All instances minimize: smaller feasible P is better, while a larger original-global lower bound D is better. Original signs, objective scales and constants are retained. Values are read as decimal strings and rational numbers, without first converting to binary64. A dagger (†) marks large numbers abbreviated only for readability; exact lexical values are retained in the CSV.

The main historical win/tie/loss counts use absolute objective difference 1e-7, matching the existing general comparison. A scale-sensitive analysis also uses max(1e-7, 1e-9 × max(1, |a|, |b|)). These thresholds distinguish numerical differences; they are not feasibility tolerances or mathematical proofs.

The common gap is (P − D) / max(1, |P|, |D|), calculated when P ≥ D. Missing endpoints and P < D are reported separately, rather than hidden by an absolute value. These gap percentages differ from solver logs using |P| as denominator and are not mixed directly.

Primal validity depends on the original-MPS witness, row residuals, bound and integrality violations, and acceptance threshold. Dual validity depends on original-global scope and mapping back. A restricted-neighborhood optimum is not an original-global D. Cutoff infeasibility requires a global exclusion argument and a lattice/objective-recovery rule. Stored validation conclusions retain their existing evidence grades; not every witness or certificate checker was rerun for this report.

## 4. General Skill versus no research skill

### 4.1 Per-instance results

P and D below come from each arm’s historical final records. “G tolerance point” means the selected general P belongs to a tolerance tier and cannot be treated as an incumbent accepted under a uniform strict policy.


| Instance | No-skill P | General P | G tolerance point | No-skill D | General D |
| --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 68609.5 | 68595.5 | No | 36415.8465747 | 36159.784210526326 |
| polygonpack4-10 | -53594508.70758318 | -53594508.70758325 | Yes | -93676649.5393 | -93676450.23559369 |
| scpm1 | 537 | 537 | No | 415 | 414 |
| ger50-17-trans-dfn-3t | 3969.433399999997 | 3969.433399999999 | No | 3917.155362335 | 3929.073502371996 |
| eva1aprime6x6opt | -18.100995280293148 | -18.101002981361386 | Yes | -239.4227696265 | -495.3702539490355 |
| cmflsp60-36-2-6 | 73891245.64760005 | 73891244.22159792 | Yes | 73188341.59842 | 71322258.264677 |
| r4l4-02-tree-bounds-50 | 499110528 | 499097063 | No | 480648435.4129 | 479452299.6156765 |
| sct1 | -187.52764944960393 | -187.52765083903063 | Yes | -200.2450490980 | -201.483830038592 |
| shipsched | 111919.9869111547 | 111919.8337342348 | Yes | 81014.60455187 | 79152.37747691161 |
| rocII-8-11 | -8.739844934961763 | -8.739845027008393 | Yes | -11.8377922287 | -11.854388559168083 |
| ns1856153 | 34.16347439886857 | 34.01697312588408 | No | 0.003362513402564 | 28.900000000000006 |
| dc1l | 1758647.6800999984 | 1758647.6801 | No | 1749186.534225 | 1748341.9142596035 |
| neos-5221106-oparau | 52.669999994631496 | 52.07 | No | 0.0 | 42.54 |
| zeil | 1081.3585000000078 | 1081.3585 | No | 815.3797428765 | 833.8312541332446 |
| cdma | -2.296609568000e+16 † | -2.477847840000e+16 † | No | -3.176344800000e+16 † | -6.382890198083e+16 † |
| ns1456591 | 988.1412834399998 | 988.14128344 | No | 473.415027263 | 988.14128344 |
| seqsolve1 | 4279 | 4277 | No | 4272 | 4269 |
| stockholm | 129 | 122 | No | 106 | 104 |
| supportcase22 | 110 | 110 | No | 1.4000000000000001 | 6.0 |
| neos-3682128-sandon | 34666770 | 34666770 | No | 21672926.242906883 | 34666770 |


### 4.2 Interpretation

Historical numerical counts for selected P are 11 general wins, 9 ties and 0 losses. Removing the 6 general tolerance-tier instances leaves 14 cases with 7 wins, 7 ties and 0 losses. This excludes sensitive instances; it is not a new strict ranking with uniform witness validation. The 6 cases are polygonpack4-10, eva1aprime6x6opt, cmflsp60-36-2-6, sct1, shipsched and rocII-8-11.

Against each arm’s frozen public records, general reports 4 new strict primal improvements: graphdraw, r4l4, ns1856153 and oparau; no research skill reports 2. General also closes ns1456591 and sandon exactly, versus 0 for no research skill. “New” refers only to the frozen experimental record, not official acceptance or a worldwide first.

For global D, however, general has 8 wins and 12 losses; for common gap it has 9 wins and 11 losses. Thus general improves feasible solutions, structural research and proof output, but does not uniformly improve bounds or remaining gaps. For graphdraw, P improves from 68609.5 to 68595.5 while D falls from 36415.8465747 to 36159.784210526326, slightly worsening the final common gap. This illustrates differing priorities within a finite budget.

## 5. General versus Primal Skill: upper bounds

### 5.1 Per-instance P and raw numerical comparisons

Wins and losses describe primal relative to general at threshold 1e-7. The raw comparison displays the numbers faithfully; the explanation determines whether they support a valid improvement claim.


| Instance | General P | Primal P | Raw numerical result | Evidence interpretation |
| --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 68595.5 | 68590.5 | Win | Primal is lower by 5; stored row/integrality residuals are 0. |
| polygonpack4-10 | -53594508.70758325 | -53594508.707583256 | Tie | Difference approximately 6e-9 within the same tolerance tier; no new discrete improvement counted. |
| scpm1 | 537 | 537.0 | Tie | Both are 537. |
| ger50-17-trans-dfn-3t | 3969.433399999999 | 3969.4334 | Tie | Difference approximately 1e-12; treated as equal. |
| eva1aprime6x6opt | -18.101002981361386 | -18.100996765491708 | Loss | General selected P is a tolerance point; strict fixed-pattern references differ, precluding a direct ranking. |
| cmflsp60-36-2-6 | 73891244.22159792 | 73891245.26398355 | Loss | Acceptance tiers differ; general strict reference is 73891245.64760002. |
| r4l4-02-tree-bounds-50 | 499097063 | 499061405.0 | Win | Primal is lower by 35658; stored row/integrality residuals are 0. |
| sct1 | -187.52765083903063 | -187.52765083903063 | Tie | Same tolerance point; general strict-repair reference is -187.52764944960396. |
| shipsched | 111919.8337342348 | 111919.99954622652 | Loss | General selected P is a tolerance point, with strict reference 111920; raw numerical ranking is inappropriate. |
| rocII-8-11 | -8.739845027008393 | -8.739844934961763 | Tie | Difference 9.204663e-8; general 1e-9 witness equals the primal point. |
| ns1856153 | 34.01697312588408 | 34.01697312588409 | Tie | Difference approximately 1e-14; treated as equal. |
| dc1l | 1758647.6801 | 1758647.6800999984 | Tie | Difference approximately 1.6e-9; treated as equal. |
| neos-5221106-oparau | 52.07 | 52.66999999999962 | Loss | General is lower by approximately 0.6, a clear historical local advantage. |
| zeil | 1081.3585 | 1081.3584999996644 | Tie | Difference approximately 3.36e-10; treated as equal. |
| cdma | -2.477847840000e+16 † | -2.477847840000e+16 † | Loss | Absolute difference 5.9324 against objective scale approximately 2.48e16; scale-sensitive tie, without a clear win/loss claim. |
| ns1456591 | 988.14128344 | 988.1403051801293 | Win | Primal is approximately 0.00097826 below the proved optimum; not counted as a valid win. |
| seqsolve1 | 4277 | 4277.0 | Tie | Both are 4277. |
| stockholm | 122 | 122.0 | Tie | Both are 122. |
| supportcase22 | 110 | 110.0 | Tie | Both are 110. |
| neos-3682128-sandon | 34666770 | 34666770.0 | Tie | Same value 34666770; this primal run did not search for an exact proof. |


### 5.2 Supported conclusions

Raw counts are 3 primal wins, 12 ties and 5 losses. The scale-sensitive threshold gives 3 wins, 13 ties and 4 losses, with only cdma changing to a tie. Both retain the smaller numerical ns1456591 point, so neither is a strict feasible-solution ranking.

Conservatively excluding the 6 general tolerance-tier cases, the large-scale cdma difference and the ns1456591 conflict with the exact optimum removes 8 cases. On the remaining 12, stored evidence and threshold 1e-7 give primal **2 wins, 9 ties and 1 loss**. This is an interpretable historical subset, not a uniformly revalidated 20-instance conclusion. The 2 wins are graphdraw and r4l4; the 1 loss is oparau.

Within the primal runs, 20/20 retained numerically validated solutions. There were 13 primal updates across 6 instances, of which the original report classified 4 as meaningful, alongside numerical polishing. These measure progress from the primal run’s starting point, not from general’s final result. Raw primal P versus no skill gives 10 wins, 9 ties and 1 loss; shipsched is the only numerically worse case and is also tolerance-tier sensitive.

The ns1456591 anomaly must remain visible: general/dual prove original-model optimum 988.14128344, while primal retains numerical point 988.1403051801293. Its feasibility violation near 1e-6 explains an objective below the exact optimum. This historical strict comparison cannot treat it as a better valid incumbent or clamp its negative gap against exact D to zero.

## 6. General versus Dual Skill: lower bounds

### 6.1 Final global Gurobi bounds

The table uses dual’s strongest_accepted_dual. Complete CSV fields separately retain the numerical best and independently certified best. The last column is independently checkable without the original solver search tree; it may be weaker than the numerical bound. Empty entries mean no evidence at that level. For ns1856153, the exact certified value is 7936/707; the source summary’s decimal is display only.


| Instance | General D | Dual Gurobi D | Dual versus General | Independently certified D |
| --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 36159.784210526326 | 53510.5 | Win | 35762.0 |
| polygonpack4-10 | -93676450.23559369 | -76521127.37712 | Win | — |
| scpm1 | 414 | 416 | Win | 414 |
| ger50-17-trans-dfn-3t | 3929.073502371996 | 3934.3152 | Win | — |
| eva1aprime6x6opt | -495.3702539490355 | -96.70380539695806 | Win | — |
| cmflsp60-36-2-6 | 71322258.264677 | 73054818.85442139 | Win | — |
| r4l4-02-tree-bounds-50 | 479452299.6156765 | 483755247.8932753 | Win | 476622475 |
| sct1 | -201.483830038592 | -199.81870652161473 | Win | — |
| shipsched | 79152.37747691161 | 85777.6824670317 | Win | 0 |
| rocII-8-11 | -11.854388559168083 | -11.82 | Win | -12 |
| ns1856153 | 28.900000000000006 | 32.6971654879775 | Win | 7936/707 |
| dc1l | 1748341.9142596035 | 1748926.03079 | Win | — |
| neos-5221106-oparau | 42.54 | 24.71937119987213 | Loss | 15.11 |
| zeil | 833.8312541332446 | 817.284526478749 | Loss | 813.5094878037870948029898… |
| cdma | -6.382890198083e+16 † | -2.700669263025e+16 † | Win | -6.382890201000e+16 † |
| ns1456591 | 988.14128344 | 988.14128344 | Tie | 988.14128344 |
| seqsolve1 | 4269 | 4275.0 | Win | 3737.0 |
| stockholm | 104 | 106.0 | Win | 87 |
| supportcase22 | 6.0 | 6.4 | Win | 6.0 |
| neos-3682128-sandon | 34666770 | 34666770 | Tie | 34666770 |


### 6.2 Results and mechanisms

Dual has 16 stronger bounds, 2 ties and 2 weaker bounds versus general. The ties are the exact closures ns1456591 and sandon; weaker bounds are oparau (24.71937119987213 vs 42.54) and zeil (817.284526478749 vs 833.8312541332446). Versus no research skill, dual is stronger on 17, tied on 1 and weaker on 2: stockholm ties, while cmflsp60-36-2-6 and dc1l are weaker. Dedicated dual research does not dominate historical general research on every case.

Against their respective 300-second original-Gurobi numerical baselines, dual’s main runs improve numerically on 20/20 cases, with 109 accepted updates. Independently certified sequences improve on 9/20, with 51 updates. Final independently certified values exist for 14/20, versus 6/20 without one. Final certificate availability differs from improvement during the run. The two exact closures match P and D on the original MPS.

These results are more than passing an MPS directly to Gurobi. The workflow reads the original model, audits objectives and domains, runs a 300-second probe, derives relaxations/projections/valid cuts/symmetries or cutoff exclusions, verifies mappings, calls solvers, recovers original-space bounds, and records numerical and independent-certificate trajectories separately. Many strongest final bounds rely on floating-point Gurobi search, but structural work determines the solved model and valid transfer to the original problem. Other routes add globally valid strengthening directly to the original model.

Clear structural examples include graphdraw component projections and valid cuts; polygon conflict relaxations; ns1856153 connectivity projection; scpm1 cutoff infeasibility and objective lattice; ns1456591 route projection, complete DP and original-MPS lift; and sandon finite-state/configuration structure and exact rational certificates. Proof postprocessing alone cannot convert a numerical search tree into an independently exact tree proof.

Gurobi contributes substantially to the strongest numerical bounds. However, the data lack complete equal-budget ablations of a long original-model run, the same structural model, and full workflows across solvers. Gains therefore cannot be decomposed into percentages attributable to skill and solver. COPT replays further show backend sensitivity of the same structural route; see Section 8.

## 7. Gap and complementary primal/dual bounds

The next table shows the gaps of the no-skill and general runs, plus the post-hoc combination of final primal P with final dual-Gurobi D. The combination is neither an individual arm’s result nor a single 150-minute experiment. Search comes from two runs of approximately 150 minutes per instance, with model design and evidence consolidation counted separately. Rows containing tolerance points are numerical diagnostics, not uniformly strict feasible gaps.


| Instance | No-skill gap % | General gap % | Post-hoc Primal + Dual gap % | Combination status |
| --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 46.923026 | 47.285486 | 21.985552 | Post-hoc combination, not an independent run |
| polygonpack4-10 | 42.787761 | 42.787639 | 29.961162 | Numerical diagnostic; tolerance-tier P |
| scpm1 | 22.718808 | 22.905028 | 22.532588 | Post-hoc combination, not an independent run |
| ger50-17-trans-dfn-3t | 1.317015 | 1.016767 | 0.884716 | Post-hoc combination, not an independent run |
| eva1aprime6x6opt | 92.439735 | 96.345965 | 81.282022 | Numerical diagnostic; tolerance-tier P |
| cmflsp60-36-2-6 | 0.951268 | 3.476712 | 1.131970 | Numerical diagnostic; tolerance-tier P |
| r4l4-02-tree-bounds-50 | 3.698999 | 3.936061 | 3.066989 | Post-hoc combination, not an independent run |
| sct1 | 6.350918 | 6.926699 | 6.151104 | Numerical diagnostic; tolerance-tier P |
| shipsched | 27.613819 | 29.277613 | 23.358039 | Numerical diagnostic; tolerance-tier P |
| rocII-8-11 | 26.169975 | 26.273338 | 26.058841 | Numerical diagnostic; tolerance-tier P |
| ns1856153 | 99.990158 | 15.042412 | 3.879850 | Post-hoc combination, not an independent run |
| dc1l | 0.537978 | 0.586005 | 0.552791 | Post-hoc combination, not an independent run |
| neos-5221106-oparau | 100.000000 | 18.302285 | 53.067455 | Post-hoc combination, not an independent run |
| zeil | 24.596723 | 22.890396 | 24.420576 | Post-hoc combination, not an independent run |
| cdma | 27.696465 | 61.179845 | 8.250600 | Post-hoc combination, not an independent run |
| ns1456591 | 52.090350 | 0.000000 | — | P < exact D; excluded |
| seqsolve1 | 0.163590 | 0.187047 | 0.046762 | Post-hoc combination, not an independent run |
| stockholm | 17.829457 | 14.754098 | 13.114754 | Post-hoc combination, not an independent run |
| supportcase22 | 98.727273 | 94.545455 | 94.181818 | Post-hoc combination, not an independent run |
| neos-3682128-sandon | 37.482130 | 0.000000 | 0.000000 | Post-hoc combination, not an independent run |


Reported P/D yield nonnegative combined numerical gaps for 19 cases; ns1456591 is excluded because P < D. Replacing P with the existing exact feasible value 988.14128344 gives exact zero gap, but explicitly changes its source and cannot be presented as a proof obtained by this primal run. Sandon matches an existing exact closure and does not add another solved instance.

General has stronger D for oparau and zeil, suggesting value in retaining general structural routes in future portfolios. This report does not substitute those bounds and relabel them as independent dual-skill results; every arm retains its original final values.

## 8. Dual COPT versus original COPT, and Gurobi replay diagnostics

### 8.1 Dual COPT versus original COPT (10-hour baseline)

“Original COPT” is the previously supplied, transcribed and checked 10-hour baseline table. “Dual COPT” is the terminal replay of 18 final structural models in COPT 8.0.4. This differs from the no-research-skill AI + Gurobi arm. The original COPT version is unconfirmed; only the solver family is aligned.

**Across 18 replays, Dual COPT is stronger on 10, tied on 0, weaker on 7, and unpaired on 1: the paired win rate is 10/17 = 58.82%.** Original COPT aborted on cdma after 0.1 seconds without a valid lower bound, so it is not counted as a Dual COPT win. The two exact closures had no COPT terminal runs and are excluded from this denominator.


| Instance | Original COPT D | Dual COPT D | D improvement (second minus first) | Dual COPT comparison | Terminal time limit, seconds |
| --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 36314.1643 | 53513.5 | 17199.3357 | Stronger | 1800 |
| polygonpack4-10 | -93676573.4 | -76521127.37712 | 17155446.02288 | Stronger | 60 |
| scpm1 | 415.555435 | 416 | 0.444565 | Stronger | 1800 |
| ger50-17-trans-dfn-3t | 3831.36744 | 3804.3084 | -27.05904 | Weaker | 1800 |
| eva1aprime6x6opt | -140.895641 | -495.3861144006825 | -354.4904734006825 | Weaker | 2400 |
| cmflsp60-36-2-6 | 72075510.1 | 73054377.92989132 | 978867.82989132 | Stronger | 1080 |
| r4l4-02-tree-bounds-50 | 478217938 | 479851927.2511892 | 1633989.2511892 | Stronger | 3000 |
| sct1 | -202.560756 | -203.6909587469025 | -1.1302027469025 | Weaker | 3600 |
| shipsched | 67029.7019 | 65764.27180253016 | -1265.43009746984 | Weaker | 2550 |
| rocII-8-11 | -11.889881 | -11.8200000000000002842170… | 0.069880999999999715782905… | Stronger | 1500 |
| ns1856153 | 0 | 18.500000000000004 | 18.500000000000004 | Stronger | 2200 |
| dc1l | 1751049.95 | 1748766.82965 | -2283.12035 | Weaker | 800 |
| neos-5221106-oparau | 0 | 24.672961932591758 | 24.672961932591758 | Stronger | 1500 |
| zeil | 834.502247 | 820.6945892684043 | -13.8076577315957 | Weaker | 2400 |
| cdma | — | -4.779538473995e+16 † | — | — | 900 |
| seqsolve1 | 4268.52039 | 4256 | -12.52039 | Weaker | 1200 |
| stockholm | 93.5364881 | 94 | 0.4635119 | Stronger | 900 |
| supportcase22 | 0.88353308 | 6.4 | 5.51646692 | Stronger | 600 |


The 10 stronger cases are graphdraw-grafo2, polygonpack4-10, scpm1, cmflsp60-36-2-6, r4l4-02-tree-bounds-50, rocII-8-11, ns1856153, neos-5221106-oparau, stockholm and supportcase22.

The 7 weaker cases are ger50-17-trans-dfn-3t, eva1aprime6x6opt, sct1, shipsched, dc1l, zeil and seqsolve1.


Differences use original objective units; positive values strengthen the global lower bound. Every non-aborted original COPT pair records 36000 seconds. Dual COPT gives the terminal-arm limit, not the complete skill research time. Instance scales differ, so absolute improvements cannot be summed as total benefit. Exact values and pairing status are in dual_copt_vs_original_copt.csv.

### 8.2 Other skills and backend replay

No complete historical general-COPT or primal-COPT main experiment exists for all 20 cases. A three-arm general/primal/dual comparison within COPT is therefore unavailable. The supported same-family comparison is the frozen dual route’s COPT terminal against external COPT10h displayed bounds. It is an auxiliary comparison with weaker provenance: the screenshot lacks version, hardware, model hashes and complete logs, and budgets differ.

The first two backend-result columns address changing only the final solver. COPT10h supplies the historical same-family display comparison. The replay protocol excludes the two exact closures; they are not inserted into the COPT arm.


| Instance | Terminal time limit, seconds | Original Gurobi D | COPT terminal D | COPT vs Gurobi (exact stored comparison) | COPT10h D |
| --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 1800 | 53510.5 | 53513.5 | Stronger | 36314.1643 |
| polygonpack4-10 | 60 | -76521127.37712 | -76521127.37712 | Tie | -93676573.4 |
| scpm1 | 1800 | 416 | 416 | Tie | 415.555435 |
| ger50-17-trans-dfn-3t | 1800 | 3934.3152 | 3804.3084 | Weaker | 3831.36744 |
| eva1aprime6x6opt | 2400 | -96.70380539695806 | -495.3861144006825 | Weaker | -140.895641 |
| cmflsp60-36-2-6 | 1080 | 73054818.85442139 | 73054377.92989132 | Weaker | 72075510.1 |
| r4l4-02-tree-bounds-50 | 3000 | 483755247.8932753 | 479851927.2511892 | Weaker | 478217938 |
| sct1 | 3600 | -199.81870652161473 | -203.6909587469025 | Weaker | -202.560756 |
| shipsched | 2550 | 85777.6824670317 | 65764.27180253016 | Weaker | 67029.7019 |
| rocII-8-11 | 1500 | -11.82 | -11.8200000000000002842170… | Weaker | -11.889881 |
| ns1856153 | 2200 | 32.6971654879775 | 18.500000000000004 | Weaker | 0 |
| dc1l | 800 | 1748926.03079 | 1748766.82965 | Weaker | 1751049.95 |
| neos-5221106-oparau | 1500 | 24.71937119987213 | 24.672961932591758 | Weaker | 0 |
| zeil | 2400 | 817.284526478749 | 820.6945892684043 | Stronger | 834.502247 |
| cdma | 900 | -2.700669263025e+16 † | -4.779538473995e+16 † | Weaker | Unavailable: abort |
| seqsolve1 | 1200 | 4275 | 4256 | Weaker | 4268.52039 |
| stockholm | 900 | 106 | 94 | Weaker | 93.5364881 |
| supportcase22 | 600 | 6.4 | 6.4 | Tie | 0.88353308 |


At exact stored precision, COPT versus the original strongest Gurobi bound gives 2 stronger, 3 tied and 13 weaker results. At the main absolute threshold 1e-7, this becomes 2 stronger, 4 tied and 12 weaker. The difference is rocII-8-11, whose binary64 cutoff differs from decimal -11.82 by approximately 2.84e-16. These threshold-specific counts must remain separate.

Across 18 cases, COPT terminal versus external COPT10h gives 10 stronger, 7 weaker and 1 unavailable. The cdma abort and ±1e20 sentinels are excluded. Better displayed bounds from shorter terminal runs do not establish a speedup: terminal models came from earlier Gurobi research, and historical model/resource identity is incomplete. Earlier model-search costs are not free.

None of the 12 retained independently certified fallbacks exceeds its COPT terminal result. Every replacement strongest value therefore comes from COPT; the old Gurobi numerical bound was not silently retained. Combining COPT’s stronger graphdraw and zeil with the remaining Gurobi values would create a fictitious single-solver arm.

Graphdraw has a particular numerical sensitivity: COPT’s raw 53513.00000000001 rounds upward on a 0.5 lattice to 53513.5. The raw value is only marginally above a lattice point, so this final 0.5 step depends on the numerical bound’s reliability. The historical accepted value, raw number and rule are retained without upgrading them to an independent exact proof. Even raw approximately 53513 exceeds Gurobi’s 53510.5, but a strict guarantee requires error control or a checkable certificate.

The replay fixes final models, per-instance terminal-arm limits, 8 threads and bound recovery. The main host changes from euler4 (Xeon 8358 / Ubuntu 20.04) to altman (Xeon 8469C / Ubuntu 22.04); solver and some parameter meanings also change, and Gurobi guided route selection. This supports neither a general claim that Gurobi is stronger than COPT nor a same-machine symmetrically tuned benchmark.

## 8A. Added: best skill portfolios versus Gurobi and COPT gaps

Portfolio A selects the lowest valid P and highest valid D across general, primal and dual; portfolio B uses only primal and dual. The main table includes existing dual Gurobi and COPT terminal results, with Gurobi-only sensitivity results separately. Both are post-hoc envelopes, not single skill runs or experimental scores from one solver arm.

Primal skill did not search D; missing values are not zero. Both exact dual closures include feasible original-MPS lifts, so exact P for ns1456591 and sandon can enter either portfolio. The ns1456591 primal-skill candidate 988.1403051801293 is below the proved optimum and is excluded in this historical strict portfolio; exact feasible 988.14128344 is used instead. This source substitution is explicit in the CSV. Other P values retain historical numerical acceptance tiers, without fresh uniform validation, so combined gaps are not all strictly certified.

The Gurobi baseline remains the 20-instance no-research-skill AI + Gurobi results, **not new fixed-time pure-Gurobi original-MPS runs**. COPT uses its original 10-hour table and recalculates gap from each P/D pair. ±1e20 and aborts are missing values, not numbers. Win/tie/loss uses gap-fraction difference 1e-9, equal to 1e-7 percentage points. Mean improvements use only the shared subset with both gaps available; missing cases are not zero.

### 8A.1 Summary


| Portfolio | Candidate scope | Baseline | Smaller / equal / larger gap | Unavailable comparison | Mean gap reduction (percentage points) |
| --- | --- | --- | --- | --- | --- |
| Best three-skill portfolio | All existing backends | No research skill / Gurobi | 18 / 0 / 2 | 0 | 17.622885 |
| Best three-skill portfolio | All existing backends | Original COPT 10h | 16 / 0 / 1 | 3 | 24.271846 |
| Best three-skill portfolio | Gurobi and independent certificates only | No research skill / Gurobi | 18 / 0 / 2 | 0 | 17.622667 |
| Best three-skill portfolio | Gurobi and independent certificates only | Original COPT 10h | 16 / 0 / 1 | 3 | 24.271589 |
| Best primal + dual portfolio | All existing backends | No research skill / Gurobi | 18 / 0 / 2 | 0 | 15.823879 |
| Best primal + dual portfolio | All existing backends | Original COPT 10h | 16 / 0 / 1 | 3 | 24.200378 |
| Best primal + dual portfolio | Gurobi and independent certificates only | No research skill / Gurobi | 18 / 0 / 2 | 0 | 15.807893 |
| Best primal + dual portfolio | Gurobi and independent certificates only | Original COPT 10h | 16 / 0 / 1 | 3 | 24.181571 |


### 8A.2 Best three-skill portfolio: per-instance results

All percentages use (P−D)/max(1,|P|,|D|). Sources are listed as P source, then D source. Large-number abbreviations affect display only.


| Instance | Portfolio P | Portfolio D | P / D sources | Portfolio gap % | Gurobi baseline gap % | Original COPT gap % |
| --- | --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 68590.5 | 53513.5 | primal skill / dual skill COPT terminal | 21.981178 | 46.923026 | 66.972561 |
| polygonpack4-10 | -53594508.707583256 | -76521127.37712 | primal skill / dual skill Gurobi; dual skill COPT terminal | 29.961162 | 42.787761 | 44.664053 |
| scpm1 | 537.0 | 416 | primal skill; general skill / dual skill Gurobi; dual skill COPT terminal | 22.532588 | 22.718808 | 34.038820 |
| ger50-17-trans-dfn-3t | 3969.433399999999 | 3934.3152 | general skill / dual skill Gurobi | 0.884716 | 1.317015 | 11.982609 |
| eva1aprime6x6opt | -18.101002981361386 | -96.70380539695806 | general skill / dual skill Gurobi | 81.282016 | 92.439735 | 101.217109 |
| cmflsp60-36-2-6 | 73891244.22159792 | 73054818.85442139 | general skill / dual skill Gurobi | 1.131968 | 0.951268 | 3.245014 |
| r4l4-02-tree-bounds-50 | 499061405.0 | 483755247.8932753 | primal skill / dual skill Gurobi | 3.066989 | 3.698999 | 6.709762 |
| sct1 | -187.52765083903063 | -199.81870652161473 | primal skill; general skill / dual skill Gurobi | 6.151104 | 6.350918 | 15.668547 |
| shipsched | 111919.8337342348 | 85777.6824670317 | general skill / dual skill Gurobi | 23.357925 | 27.613819 | 48.635455 |
| rocII-8-11 | -8.739845027008393 | -11.82 | general skill / dual skill Gurobi | 26.058841 | 26.169975 | 60.264823 |
| ns1856153 | 34.01697312588408 | 32.6971654879775 | general skill / dual skill Gurobi | 3.879850 | 99.990158 | 100.000000 |
| dc1l | 1758647.6800999984 | 1748926.03079 | primal skill / dual skill Gurobi | 0.552791 | 0.537978 | 0.508531 |
| neos-5221106-oparau | 52.07 | 42.54 | general skill / general skill Gurobi | 18.302285 | 100.000000 | — |
| zeil | 1081.3584999996644 | 833.8312541332446 | primal skill / general skill Gurobi | 22.890396 | 24.596723 | 38.799674 |
| cdma | -2.477847840000e+16 † | -2.700669263025e+16 † | general skill / dual skill Gurobi | 8.250600 | 27.696465 | — |
| ns1456591 | 988.14128344 | 988.14128344 | general skill; dual skill exact feasible lift / dual skill Gurobi; general skill Gurobi | 0.000000 | 52.090350 | 64.846988 |
| seqsolve1 | 4277.0 | 4275.0 | primal skill; general skill / dual skill Gurobi | 0.046762 | 0.163590 | 2.344535 |
| stockholm | 122.0 | 106.0 | primal skill; general skill / dual skill Gurobi | 13.114754 | 17.829457 | 31.725191 |
| supportcase22 | 110.0 | 6.4 | primal skill; general skill / dual skill Gurobi; dual skill COPT terminal | 94.181818 | 98.727273 | — |
| neos-3682128-sandon | 34666770.0 | 34666770 | primal skill; general skill; dual skill exact feasible lift / dual skill Gurobi; general skill Gurobi | 0.000000 | 37.482130 | 37.890750 |


### 8A.3 Best primal + dual portfolio: per-instance results

All percentages use (P−D)/max(1,|P|,|D|). Sources are listed as P source, then D source. Large-number abbreviations affect display only.


| Instance | Portfolio P | Portfolio D | P / D sources | Portfolio gap % | Gurobi baseline gap % | Original COPT gap % |
| --- | --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 68590.5 | 53513.5 | primal skill / dual skill COPT terminal | 21.981178 | 46.923026 | 66.972561 |
| polygonpack4-10 | -53594508.707583256 | -76521127.37712 | primal skill / dual skill Gurobi; dual skill COPT terminal | 29.961162 | 42.787761 | 44.664053 |
| scpm1 | 537.0 | 416 | primal skill / dual skill Gurobi; dual skill COPT terminal | 22.532588 | 22.718808 | 34.038820 |
| ger50-17-trans-dfn-3t | 3969.4334 | 3934.3152 | primal skill / dual skill Gurobi | 0.884716 | 1.317015 | 11.982609 |
| eva1aprime6x6opt | -18.100996765491708 | -96.70380539695806 | primal skill / dual skill Gurobi | 81.282022 | 92.439735 | 101.217109 |
| cmflsp60-36-2-6 | 73891245.26398355 | 73054818.85442139 | primal skill / dual skill Gurobi | 1.131970 | 0.951268 | 3.245014 |
| r4l4-02-tree-bounds-50 | 499061405.0 | 483755247.8932753 | primal skill / dual skill Gurobi | 3.066989 | 3.698999 | 6.709762 |
| sct1 | -187.52765083903063 | -199.81870652161473 | primal skill / dual skill Gurobi | 6.151104 | 6.350918 | 15.668547 |
| shipsched | 111919.99954622652 | 85777.6824670317 | primal skill / dual skill Gurobi | 23.358039 | 27.613819 | 48.635455 |
| rocII-8-11 | -8.739844934961763 | -11.82 | primal skill / dual skill Gurobi | 26.058841 | 26.169975 | 60.264823 |
| ns1856153 | 34.01697312588409 | 32.6971654879775 | primal skill / dual skill Gurobi | 3.879850 | 99.990158 | 100.000000 |
| dc1l | 1758647.6800999984 | 1748926.03079 | primal skill / dual skill Gurobi | 0.552791 | 0.537978 | 0.508531 |
| neos-5221106-oparau | 52.66999999999962 | 24.71937119987213 | primal skill / dual skill Gurobi | 53.067455 | 100.000000 | — |
| zeil | 1081.3584999996644 | 820.6945892684043 | primal skill / dual skill COPT terminal | 24.105226 | 24.596723 | 38.799674 |
| cdma | -2.477847840000e+16 † | -2.700669263025e+16 † | primal skill / dual skill Gurobi | 8.250600 | 27.696465 | — |
| ns1456591 | 988.14128344 | 988.14128344 | dual skill exact feasible lift / dual skill Gurobi | 0.000000 | 52.090350 | 64.846988 |
| seqsolve1 | 4277.0 | 4275.0 | primal skill / dual skill Gurobi | 0.046762 | 0.163590 | 2.344535 |
| stockholm | 122.0 | 106.0 | primal skill / dual skill Gurobi | 13.114754 | 17.829457 | 31.725191 |
| supportcase22 | 110.0 | 6.4 | primal skill / dual skill Gurobi; dual skill COPT terminal | 94.181818 | 98.727273 | — |
| neos-3682128-sandon | 34666770.0 | 34666770 | primal skill; dual skill exact feasible lift / dual skill Gurobi | 0.000000 | 37.482130 | 37.890750 |


The original COPT data provide no finite gap for neos-5221106-oparau, cdma and supportcase22. Those cells remain empty; portfolio wins are not assumed.

Both portfolios have larger gaps than the Gurobi baseline on cmflsp60-36-2-6 and dc1l, and larger gaps than original COPT on dc1l. Equal win/loss counts do not make the portfolios identical: instance gaps and mean improvements differ.


### 8A.4 Interpretation and recalculation

Portfolio A contains all candidates available to B, so its gap cannot exceed B’s under identical validity screening and backend scope. This set inclusion does not by itself show that general is more efficient at equal budget. Both portfolios use cumulative search across runs and post-hoc selection. In particular, dual COPT reuses routes selected by earlier Gurobi research; terminal limits alone cannot establish speedup against original COPT’s 10 hours.

The Gurobi-only comparisons retain the main report’s common-solver-family scope. If a main-portfolio D comes from COPT, it is a mixed-backend envelope, not a pure Gurobi or pure COPT skill run. Original COPT model identity is matched only by name; budget, hardware and validation-level limitations remain.

skill_portfolio_gap_comparison.csv contains all 80 rows (two portfolios × two backend scopes × 20 cases), excluded raw candidates, each bound’s source and per-instance percentage-point changes against both baselines. skill_portfolio_gap_summary.json contains the 8 summary rows. No new optimization run was started.


## 9. Budgets, resources and protocol differences


| Arm | Per-instance budget/resources | Total active minutes | Total solver minutes |
| --- | --- | --- | --- |
| No research skill | Actual active time approximately 90–108 minutes; B1–4 use 16 threads/SoftMemLimit=96, B5 uses 8 threads/32 | 1862.1535 | 1791.3151 |
| general | B1 40–120 active, B2–5 90–150 active; 8 threads/SoftMemLimit=32 | 1729.5301 | 1010.2245 |
| primal | 150 wall minutes per case; 12 threads/SoftMemLimit=80; process address space 80 GiB | 2627.1180 | 2559.1227 |
| dual | Planned 150 wall minutes per case; 8 threads/SoftMemLimit=56 | 2148.0705 known for 15 cases; 5 cases unknown | 1986.3834 |
| COPT terminal | 60–3600 seconds per case; 8 threads; selected terminal replay only | Not the complete skill research time | See per-instance time limits; limits are not actual elapsed time |


SoftMemLimit retains its parameter values. Some historical documents label them GiB, but unit labels are inconsistent; they are not interpreted as one shared operating-system hard memory cap. Primal’s 80 GiB address-space cap is a separate control.

Stored per-instance wall time totals 3000.0015 minutes for primal and 3011.8495 for dual. These sum instance times, not calendar time for four parallel instances. Original protocol logs explain dual postprocessing/reporting delays and early closures: a 150-minute budget does not imply every metadata file was written at exactly 150.000 minutes. Active, cumulative solver and wall times cannot be added into one duration; solver time is also not thread CPU time.

General has less total active time than the dedicated arms; B1 actually ran only approximately 42–58 minutes. Primal uses more threads and memory, while the first 16 no-skill cases use more threads again. Final bounds therefore cannot be attributed solely to skill. Run dates, public/external incumbents, local seed changes and host exceptions also vary, so greater prior information in later experiments remains possible.

Recorded protocol deviations accompany the results. The primal scpm1 controller overlaps by approximately 35.2 seconds; one snapshot shows 5 search processes for 4 instances. Stale checkpoint status and duplicated ger50 timing observations are retained. Dual records SSH reconnections, model staging, interrupted processes and delayed metadata writes per case. These do not automatically invalidate stored objectives, but limit interpretation as perfectly aligned budget experiments.

## 10. Methods, evidence and workflow handoff

The workflow freezes instances, public references and skill versions; fixes five batches of four; reads original models and baselines; lets each skill design structural experiments for its objective; validates in original space or transfers a global bound; records trajectories, failures and protocol deviations; closes and freezes the runs; then compares them by instance and model digest. COPT is used only for terminal replay after dual structural research is complete.

General emphasizes broad structure recognition, targeted neighborhoods, relaxations and proofs. Primal emphasizes valid feasible solutions, constructing/transferring and repairing discrete patterns, and structural neighborhoods. Dual emphasizes global relaxations, valid cuts, decomposition, exhaustive case/cutoff exclusion, and separate numerical/certificate trajectories. Per-case methods appear in the appendix; a shared “structure research” label does not mean identical algorithms.

This analysis locates authoritative sources, checks the 20-case model-digest chain, reads exact numbers, standardizes comparison directions and gaps, counts outcomes under two thresholds, isolates COPT, marks missing/conflicting data and freezes input SHA-256 values. It starts no new optimization and does not revalidate every original witness. It is a reanalysis of archived experimental evidence, not a newly generated solving certificate.

## 11. Overall assessment and future controlled experiments

The historical data support three findings: general visibly helps feasible solutions and exact proofs, but not every lower bound versus no skill; focused dual research substantially improves Gurobi global bounds on most cases; primal adds value on particular cases, without evidence of overall superiority from small decimal gains. The evidence favors choosing or combining skills by objective, not a universal ranking.

For causal evaluation, fix a complete COPT 8.0.4 experiment comparing no-skill/general/primal/dual under identical machines, threads, memory, per-instance wall time, starts, frozen public-information dates, agent models and tools. Run the corresponding Gurobi experiment separately; compare within solver first and analyze cross-solver interactions afterward. Use multiple predetermined seeds/repeats and retain failures and timeouts.

Record P/D trajectories at 30/60/90/120/150 minutes, freezing witness tolerances, objective-difference thresholds, model hashes and evidence grades in advance. A common explicitly budgeted measurement process can supply the endpoint a dedicated skill does not search, without silently giving one arm extra search. Direct original-model solving must be a separate baseline from no-research-skill AI. Only then report equal-budget gaps, time-to-target, integrals and paired uncertainty. Because trajectories and acceptance policies differ here, these performance quantities and significant causal effects are not estimated.

## Appendix A: per-instance methods and evidence entry points

The following method labels are retained verbatim from original result tables so later AI analyses can match logs. Detailed successful and unsuccessful routes require the corresponding instance records.


### graphdraw-grafo2

General：objective-graph degree and disconnected-component restricted LNS with original-MPS replay

Primal：center-free;center-free:compact-order-release;center-free:cost-connected;center-free:order-release;coordinate-aux-completion;geometry-VNS;local-branching;local-branching:pair-hamming;norel;norel:compact-geometry;primal-baseline;primal-baseline:component-placement

Dual：edge-disjoint star projections; exact per-component 61Z lattices; complete component-support accounting; globally valid component cuts in the full model; bound-focused branch-and-cut

Dual strongest-bound evidence: completed floating-point Gurobi global bound on a replay-validated global strengthening, followed by separately proved exact 0.5 objective-lattice rounding


### polygonpack4-10

General：projection-equivalent canonical slice links plus core local branching

Primal：['untouched-model incumbent transfer and primal warm start', 'matrix-backed minimal pair-slice representation', 'integer-fixed continuous recourse', 'fixed rotation core with free slice completion', 'constructed polygon insertion/drop rotation designs', 'constructed polygon selection envelopes with all candidate rotations free', 'connected geometry neighborhoods enlarged from 2 to 8 objects', 'binary-domain local branching', 'unrestricted NoRel primal restarts', 'bounded public-layout current kick and rotation-core crossover']

Dual：canonical one-hot slices; exhaustive triple conflicts; validated four-, five-, and six-polygon conflict-master separation

Dual strongest-bound evidence: replay-validated numerical global lower bound from a valid conflict relaxation


### scpm1

General：exact rational LP-dual replay plus deterministic cost-1 RWLS

Primal：['diversification', 'local-branching', 'mixed_cost_compound_pivot', 'norel', 'primal-baseline', 'rins', 'row_weighted_cost_one']

Dual：exact nonnegative row aggregation and integer DP; exact rational LP-dual reduced-cost filtering; verified cutoff equivalence; complete bound-focused cutoff infeasibility

Dual strongest-bound evidence: numerical complete Gurobi cutoff infeasibility transferred through an independently verified exact reduced-cost cutoff map; exact 414 certificate tracked separately


### ger50-17-trans-dfn-3t

General：audited rounded logical cutset strengthening

Primal：LP_guided_primal_dictionary_selection;diversification;norel;semantic_capacity_LNS:LP_guided_global_dictionary;semantic_capacity_LNS:compact_global_dictionary;semantic_capacity_LNS:diverse_capacity;semantic_capacity_LNS:fixed_integer_continuous_recourse;semantic_capacity_LNS:high_cost;semantic_capacity_LNS:physical_coupling;semantic_capacity_LNS:recombination

Dual：rounded multicommodity balance/capacity cuts; full-model branch-and-cut; exact 1/5000 objective lattice; public feasible cutoff after validation

Dual strongest-bound evidence: global numerical Gurobi bound on replay-validated strengthening with exact objective-lattice rounding


### eva1aprime6x6opt

General：material-choice structure recovery, strict fixed-pattern recourse, conflict cliques, symmetry-aware exact/local neighborhoods, redundant indicators, cardinality shell, and strict untouched-original control

Primal：active_core_exchange;component_insert_eject_recourse;equilibrium_connected;fixed_integer_recourse;packing_connected;parent_union_equilibrium_extension;parent_union_recombination;public_design_crossover;public_pattern_lp_completion;public_pattern_lp_completion_1;public_pattern_lp_completion_2;public_pattern_lp_completion_3;recourse_connected;warm_primal_baseline;whole_core_norel;whole_core_primal

Dual：exact binary-alias extraction; integral set-packing conflict graph; 6676 maximal-clique cuts; generic-cut suppression; objective-support priority branching; targeted indicator diagnostics

Dual strongest-bound evidence: global numerical Gurobi bound on a replay-validated clique-cut strengthening with objective-priority branching


### cmflsp60-36-2-6

General：exact fixed-pattern LP recourse plus declared Y/Z neighborhoods and untouched-original confirmation

Primal：DP_partial_core_repair;continuous_interval_path_column_master;coupled_period_setup_window;full_interval_arc_difference_flow_reformulation;integer_fixed_continuous_recourse;integer_fixed_continuous_recourse_gap0;unrestricted_primal_NoRel_restart;verified_setup_design_crossover;verified_transfer_primal_pilot;whole_family_horizon_release

Dual：original-model branch-and-cut; capacity Lagrangian probe; exact activation-prefix, family-activation, and active-period OR extensions

Dual strongest-bound evidence: replay-validated numerical global lower bound on an exact active-period extension


### r4l4-02-tree-bounds-50

General：five independently audited BFS fundamental-cycle inequalities plus Gurobi 13.0.1

Primal：accepted_new_integer_pattern_full_continuous_recourse;all_original_chord_L1_period_deviation_with_continuous_recourse;coefficient_proved_phase_propagation_with_tree_lift;finite_choice_all_event_binary_selection_with_original_tree_lift;fixed_shift_all_event_binary_selection_with_original_tree_lift;full_original_diversification;full_original_norel;full_original_rins;integer_pattern_continuous_recourse;native_integer_row_graph_joint_lns;new_pattern_incumbent_transfer_full_original_rins;pesp_connected_event_incident_chord_lns;pesp_verified_chord_pattern_recombination;precise_fixed_period_pattern_continuous_recourse;warm_original_primal_baseline

Dual：exact spanning-tree elimination of PESP potentials; bound-focused branch-and-cut on the exact projection; exact edge-disjoint cycle-congruence packing with independent integer replay

Dual strongest-bound evidence: numerical Gurobi bound on an independently verified exact-equivalent fixed-tree PESP projection; exact cycle-congruence certificate tracked separately


### sct1

General：structure-guided exact fixed-outside neighborhoods, local branching, exact LP dual certification, and an original-model global control

Primal：LP_selected_group_repair;bounded_original_primal_baseline;bounded_worsening_diverse_center;coupled_resource_groups;distinct_verified_pattern_coherent_crossover;enlarged_selector_bridge_groups;fixed_integer_recourse;full_original_primal_diversification;high_degree_gate_and_assignment_groups;objective_penalty_completion_groups;original_active_choice_alternation_exchange;original_binary_hamming_local_branching_repair;original_reward_choice_insertion_exchange;penalty_gate_ejection;tight_resource_groups;verified_solution_crossover;verified_solution_crossover__full_core_fallback

Dual：exact activation-integrality strengthening for 818 variables; full-model branch-and-cut; validated public start/cutoff; group-OR diagnostic

Dual strongest-bound evidence: global numerical Gurobi bound on an independently replayed optimal-value-preserving strengthening


### shipsched

General：precedence-pattern recourse, paper-motivated scheduling neighborhoods, independently verified directed-cycle inequalities, and matched global branch-and-cut controls

Primal：canal_event_corridor;checked_parent_whole_pair_recombination;multi_ship_expanded_order_star;multi_ship_order_star;pair_state_anchor_recourse;post_pilot_full_core_norel;public_pattern_original_recourse_1;public_pattern_original_recourse_2;public_pattern_original_recourse_4;temporal_pair_conflict_search;warm_primal_baseline;whole_core_norel

Dual：exact event-chain tight-M reformulation; triangle and fixing cuts; indicator representation; exact zero-offset core projection; measured full-model branch-and-cut fallback; validated public cutoff/start diagnostic

Dual strongest-bound evidence: global numerical Gurobi bound on the untouched original model, kept separate from an exact objective-domain floor


### rocII-8-11

General：strict public-pattern repair, audited temporal restrictions, and final untouched-original control

Primal：configuration_marginal_extension;control_beam_fixed_configuration_original_recourse;coupled_confidence_period_configuration_window;public_ID2_integer_core_continuous_repair;unrestricted_confidence_control_NoRel_restart;unrestricted_primal_NoRel_waiting_structure;verified_public_transfer_primal_pilot

Dual：exact objective-cardinality certificate; exhaustive P#0#10 split; ordered confidence-endpoint hull; successive cutoff exclusion

Dual strongest-bound evidence: replay-validated numerical global lower bound over an exhaustive binary split


### ns1856153

General：exact connectivity projection; transpose/tree optimum-value equivalence; incumbent-cutoff interval big-M tightening

Primal：coupled_flow_tree_placement_master;dependency_closed_multi_coordinate_LNS;full_original_RINS_diversification;integer_pattern_continuous_recourse;matrix_proved_compact_gate_core;perspective_forest_tree_placement_master;spanning_tree_exchange_original_LP;warm_original_primal_baseline

Dual：exact projection from staged Boolean connectivity to undirected cutsets; branch-and-cut on the all-cutset model; exact cluster contraction, spanning-tree enumeration, and matching certificate

Dual strongest-bound evidence: numerical Gurobi bound on an independently verified exact-equivalent all-cutset connectivity projection; exact 7936/707 combinatorial certificate tracked separately


### dc1l

General：exact structural quotient and rational certificate chain, audited restricted neighborhoods, and matched untouched-original control

Primal：bounded_full_original_primal_baseline;crew_cover_connected_replacement;fixed_crew_original_continuous_recourse;forced_crew_cover_original_repair;original_full_norel_crew_diversification;original_full_rins_crew_recombination

Dual：exact slack-substitution cover projection; duplicate-column aggregation; sign-valid Lagrangian relaxation; exact 1/100000 objective lattice; validated public cutoff/start

Dual strongest-bound evidence: numerical Gurobi bound on replayed Lagrangian relaxation with exact original-objective lattice rounding


### neos-5221106-oparau

General：incumbent-capped exact mode-4 projection plus exact route exchange and assignment-radius search

Primal：bottleneck_complete_route_refit;bottleneck_pair_route_exchange;diverse_verified_pool_whole_core_norel;initial_whole_core_norel;whole_core_norel_route_escape;whole_core_primal;whole_core_rins

Dual：exact tight-M/service equivalence; route-cost projection; size-2/3/4 subtour cuts; customer-count and demand flows; cheapest-mode aggregation; exact assignment dual; strengthened full-model branch-and-cut

Dual strongest-bound evidence: global numerical Gurobi bound on an original-equivalent replayed full formulation, kept separate from an exact assignment-dual/lattice certificate


### zeil

General：exact w projection with support cuts

Primal：fixed_initial_best_integer_continuous_recourse;matrix_exact_positive_part_projection_benders;matrix_exact_positive_part_projection_benders_feasible_incumbent_search;original_NoRel_fallback;original_NoRel_primal_pilot;public_timetable_integer_crossover_difference;public_timetable_recombination_union;semantic_timetable_choice_group_destroy;tight_peak_interval_precedence_connected_LNS;unrestricted_original_NoRel_diversification

Dual：cumulative-chain SOS equivalence; continuous and explicit-binary representation probes; exact LP-dual certificates; exact weighted-window closure/min-cut relaxation; bound-focused branch-and-cut

Dual strongest-bound evidence: replay-validated numerical global lower bound on an equivalent chain-SOS formulation


### cdma

General：public-pattern repair plus OR-hull bounded-box Lagrangian certificate and bounded structural falsification

Primal：all_original_binary_local_branching_radius_2;all_original_binary_local_branching_radius_32;all_original_binary_local_branching_radius_8;all_original_binary_local_branching_radius_96;cold_original_NoRel_and_primal_search;cold_original_feasibility;external_ID4_rounded_integer_pattern_original_continuous_recourse;full_original_diversification_seed_route;full_original_norel_seed_route;objective_guided_row_closure_LNS_width_1800;objective_guided_row_closure_LNS_width_800;original_row_coupled_binary_LNS;public_diff_closure1000;public_diff_closure2500;public_diff_closure400;public_diff_exact;public_lb16;public_lb192;public_lb64;unrestricted_original_RINS_diversification;unrestricted_original_partition_12_buckets;verified_diverse_253a3665c1b5_181c54207732_closure2000;verified_diverse_253a3665c1b5_181c54207732_closure800;verified_diverse_253a3665c1b5_181c54207732_diff;verified_diverse_253a3665c1b5_181c54207732_lb24;verified_diverse_253a3665c1b5_181c54207732_lb96;verified_diverse_cdaecf089b46_181c54207732_closure2000;verified_diverse_cdaecf089b46_181c54207732_closure800;verified_diverse_cdaecf089b46_181c54207732_diff;verified_diverse_cdaecf089b46_181c54207732_lb24;verified_diverse_cdaecf089b46_181c54207732_lb96;verified_diverse_cfab57f2018e_181c54207732_closure2000;verified_diverse_cfab57f2018e_181c54207732_closure800;verified_diverse_cfab57f2018e_181c54207732_diff;verified_diverse_cfab57f2018e_181c54207732_lb24;verified_diverse_cfab57f2018e_181c54207732_lb96

Dual：full original-model baseline; binary and normalized continuous projections; full-feasible-set conservative objective scaling; bound-focused Gurobi trees; exact rational LP-Lagrangian certificate

Dual strongest-bound evidence: numerical Gurobi global bound transferred through an independently verified pointwise objective lower estimator on the identical full feasible set; exact LP-Lagrangian certificate tracked separately


### ns1456591

General：exact route quotient; Held-Karp/set-partition DP; rational complete-master dual; original-MPS lift

Primal：clean_fixed_integer_original_continuous_recourse;initial_original_primal_baseline;matrix_proved_multi_route_block_exchange;unrestricted_original_norel_diversification;unrestricted_original_rins_transfer

Dual：exact 20-layer symmetry canonicalization; metric route projection; exact reverse/forward Held-Karp route enumeration; exact set-partition DP; integer route-master dual; exact lift to untouched MPS

Dual strongest-bound evidence: exact scaled-integer route-projection dual certificate with matching route partition lifted to the untouched original MPS


### seqsolve1

General：structure-audited activation/rounding/Hall strengthenings with untouched-MPS baseline and exact witness replay

Primal：active_pairday_integer_hour_recourse;fixed_z_active_pair_weekday_recourse;mapping_failed_whole_core_diversification;mapping_failed_whole_core_rins;shortage_site_complete_person_block_11;shortage_site_complete_person_block_13;shortage_site_complete_person_block_14;shortage_site_complete_person_block_15;shortage_site_complete_person_block_16;shortage_site_complete_person_block_17;shortage_site_complete_person_block_2;shortage_site_complete_person_block_24;shortage_site_complete_person_block_27;shortage_site_complete_person_block_3;shortage_site_complete_person_block_32;shortage_site_complete_person_block_4;shortage_site_complete_person_block_8;verified_public_integer_difference_crossover;whole_core_diversification;whole_core_norel;whole_core_norel_between_person_blocks;whole_core_primal_baseline;whole_core_rins

Dual：fixed original baseline; exact capacity max-flow/min-cut relaxation; person-z packing; odd-capacity pairday CG and tight-M; person/site day-subset Hall packing; integer-target cutoff exclusion

Dual strongest-bound evidence: numerical_solver_dual_plus_independently_replayed_exact_equivalence_mapping_and_exact_objective_lattice_rounding


### stockholm

General：untouched-original audit plus exact-recourse monotone combinatorial Benders

Primal：active_toll_incident_cluster_destroy;all_public_signature_union;incident_expansion_of_public_differences;matrix_backed_toll_support_combinatorial_benders;matrix_backed_toll_support_local_benders_continuation;official4_positive_support_fixed_continuous_recourse;official4_rounded_binary_fixed_continuous_recourse;original_NoRel_fallback;original_NoRel_primal_pilot;public1_signature_difference;public2_signature_difference;public3_signature_difference;public4_signature_difference;unrestricted_original_NoRel_diversification

Dual：original-model cut-focused branch-and-cut; exact same-OD path-cover replay; disjoint packing; iterative integer/fractional cover separation; exact rational cover-LP dual weighting; equivalent full-model strengthening

Dual strongest-bound evidence: replay-validated numerical global lower bound on an untouched/equivalent full model


### supportcase22

General：DEC-master violated-original-row generation with independent subset audit and exact 1/5 objective lattice; exact alias/support quotient; scoped neighborhoods

Primal：degree_completion_high12p5;degree_completion_high25;degree_completion_high50;degree_completion_high75;full_original_NoRel;full_original_RINS;full_original_diversification;full_original_primal_baseline;majority_defect_closure_d10;majority_defect_closure_d100;majority_defect_closure_d1000;majority_defect_closure_d25;majority_defect_closure_d50;majority_repair_full_dictionary;majority_repair_public_varying274;majority_repair_varying_plus_violation337;post_degree_full_original_NoRel;post_degree_full_original_RINS;post_repair_full_original_NoRel;post_repair_full_original_RINS;post_repair_full_original_diversification;weighted_boolean_repair_seed0;weighted_boolean_repair_seed1;weighted_boolean_repair_seed2;weighted_boolean_repair_seed3;weighted_boolean_repair_seed4;weighted_boolean_repair_seed5;weighted_boolean_repair_seed6;weighted_boolean_repair_seed7

Dual：fixed original baseline; objective-support lattice lifting; complete objective cutoffs; exact interval propagation with equality substitution; exhaustive 140-way 27/5-cost branch certificate; exact objective-support pattern shells

Dual strongest-bound evidence: global_numerical_solver_cutoff_exclusion_plus_exact_objective_support


### neos-3682128-sandon

General：complete machine-configuration enumeration with exact rational duals and an exact original-MPS lift

Primal：sandon_active_penalty_two_hop;sandon_anonymous_block_00_one_hop;sandon_anonymous_block_01_one_hop;sandon_anonymous_block_02_one_hop;sandon_anonymous_block_03_one_hop;sandon_anonymous_block_04_one_hop;sandon_anonymous_block_05_one_hop;sandon_anonymous_block_06_one_hop;sandon_anonymous_block_07_one_hop;sandon_anonymous_block_08_one_hop;sandon_changed_y_two_hop;sandon_named_core_one_hop;sandon_public_difference_one_hop;sandon_public_equal_objective_difference;sandon_y_block_00_one_hop;sandon_y_block_01_one_hop;sandon_y_block_02_one_hop;sandon_y_block_03_one_hop;sandon_y_block_04_one_hop;sandon_y_block_05_one_hop;sandon_y_block_06_one_hop;sandon_y_block_07_one_hop;whole_core_diversification;whole_core_diversification_escape;whole_core_norel;whole_core_primal_baseline;whole_core_primal_escape;whole_core_rins;whole_core_rins_escape

Dual：objective-lattice rounding; exact setup and assignment relaxations; deadline/machine finite-state DP; sequence decomposition; forced machine-4 prefix; fixed-sequence aggregate start cuts

Dual strongest-bound evidence: exact rational structural certificate and exhaustive finite-state DP with an independently exact-checked feasible original-MPS solution


## Appendix B: authoritative sources and recalculation files


- Existing general versus no-skill comparison and source notes
- General experiment report
- No-research-skill summary report
- Primal experiment handoff
- Dual entry point
- Authoritative Dual Gurobi report
- COPT terminal replay report



per_instance_comparison.csv retains all exact objective strings, differences, decisions, residuals, times, methods and paths. model_identity_audit.csv records per-instance identity chains; metrics.json gives recalculated summaries; source_manifest.json freezes input SHA-256. build_report.py regenerates tables and this report from local authoritative sources. Missing values remain empty or unavailable, never 0. Neither source files nor report outputs overwrite historical frozen records.
