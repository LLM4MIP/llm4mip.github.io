# 6. cvrpa-n64k9vrpi

**Adopted lower bound: 1401; old COPT PDF lower bound: 0; numerical difference: 1401.**

**Verdict: passed. Evidence type: exact original-MPS projection, external result, numerical exclusions, and an exact large-fleet certificate.**

Cover every K=9…63, activating the nonmerge exclusions in the order 9, then 10, then 11.

**Proof argument:**

1. Prove coefficient by coefficient that every original-MPS integer point projects to routes of capacity 100 whose integer cost does not exceed the original objective. The 63 positive-demand customers have total demand 848, so the number of nonempty routes lies in 9…63. All 4096 distances and the other data match A-n64-k9.

2. K=9: use CVRPLIB’s fixed-9-vehicle optimum 1401. Check c(i,j)≤c(i,0)+c(0,j) for every pair, with minimum slack 3. Two routes whose combined load is ≤100 can be merged without increasing cost. Therefore any 10-route candidate costing ≤1400 must be pairwise nonmergeable; otherwise it would yield a route set excluded by the K=9 result.

3. K=10: review the successful Gurobi nonmerge model. Total demand implies load ≥8 for every route and at most 1 single-customer route. The small-demand-set cuts and nonmerge cuts are valid for all relevant candidates. The integer callback fully identifies overloaded routes, cycles, and mergeable routes. Only the terminal INFEASIBLE result excludes every improving 10-route solution.

4. K=11: conditional on the preceding exclusion, any improving solution must likewise be nonmergeable and is excluded by the successful COPT nonmerge run. K=12…16 are each excluded by their respective successful global cutoff≤1400 infeasibility runs.

5. K≥17: at most 46 customer edges remain. In the relaxation with degree≤2, at most 46 edges, and 0≤x≤1, an exact rational dual gives route cost≥2943/2=1471.5>1400. This exhausts every K. An original objective<1401 would project to integer route cost≤1400, a contradiction.

**Checks actually performed:** The portable cvrpa_projection, cvrpa_primal, and cvrpa_Kge17 checks all exited with code 0; the route-merging premises were also recomputed. Reviewed the models, objective elimination, singleton links, and cut derivations in the archived executed-scripts. Read the successful K10 Gurobi terminal log (333634 nodes, approximately 380.254 seconds), the successful K11 COPT terminal log, and the K12…16 terminal logs.

**Scope and qualifications:** The mixed evidence supports 1401. The external fixed-9-vehicle computation and commercial-solver exclusions were not rerun completely in this review. Time limits for plain K10/K11 neither prove infeasibility nor refute the separate successful nonmerge runs. Bounds from fixed-route completion subproblems do not enter the global proof.

**Key sources:**

- All route counts and the nonmerge premise chain (source path: `instances/cvrpa-n64k9vrpi/analysis/route-count-proof.md`)
- Successful K10 log (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/gurobi-k10-nonmerge/gurobi-customer-edge-cutoff.log`)
- Successful K11 log (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/copt-k11-nonmerge/copt-standard-cvrp.log`)
- Successful K12 log (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/copt-k12/copt-standard-cvrp.log`)
- Successful K13 log (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/copt-k13/copt-standard-cvrp.log`)
- Successful K14 log (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/copt-k14/copt-standard-cvrp.log`)
- Successful K15 log (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/gurobi-k15/gurobi-customer-edge-cutoff.log`)
- Successful K16 log (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/gurobi-k16/gurobi-customer-edge-cutoff.log`)
- Exact large-fleet dual checker (source path: `instances/cvrpa-n64k9vrpi/experiments/check_degree_relaxation_dual.py`)
