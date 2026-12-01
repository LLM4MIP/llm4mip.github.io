> Subsequent execution update (2026-09-14): the CVRPB projection and original 751-witness checks passed again. An additional 60-second local Gurobi replay ended with TIME_LIMIT and did not reproduce the historical INFEASIBLE status. The earlier “not rerun” statement describes the execution scope when the report was compiled. See the latest reproduction record (source path: `docs/dual-bound-audit-2026-09-14/evidence/cvrpb-reproduction/REPRODUCTION.zh.md`).

# 5. cvrpb-n45k5vrpi

**Adopted lower bound: 751; old COPT PDF lower bound: 0; numerical difference: 751.**

**Verdict: passed. Evidence type: exact original-MPS projection, external fixed-fleet result, and historical numerical exclusion.**

Cover every route count: use the external 751 result for K=5 and the successful Gurobi exclusion for K≥6.

**Proof argument:**

1. The successor variables of an original-MPS integer point form a permutation. Removing the fixed depot-connector arcs yields customer paths. Positive-demand/time propagation excludes customer-only cycles, and the load constraints ensure capacity≤100 on every path. The original arrival-time objective is ≥ the projected integer route cost.

2. The 44 customers have total demand 486, so 5≤K≤44 nonempty routes are required. The complete coordinates, demands, capacity, and distance matrix match B-n45-k5. CVRPLIB’s fixed-5-vehicle optimum 751 is used only for the K=5 case.

3. For K≥6, review the global CVRP model with 990 edge variables: customer degree 2, depot degree≥12, and cost≤750. Depot edges allow 0…2 to include single-customer routes. The capacity cuts x(δ(S))≥2ceil(demand(S)/100) are valid, and the integer callback excludes customer cycles and overloaded paths. The model is not restricted to a neighborhood.

4. The successful Gurobi run terminates INFEASIBLE, excluding every route set with K≥6 and cost≤750. Any original objective<751 would project to integer cost≤750, contradicting either the K=5 or K≥6 exclusion. Thus the original objective is ≥751.

**Checks actually performed:** The portable cvrpb_projection and cvrpb_primal replays both exited with code 0. Checked the compiled-MPS alias equalities and 176 selector structures. Reviewed the actual proof script and cut validity and read the successful Gurobi terminal log: 12347 nodes, approximately 25.58 seconds. The complete 751 original-MPS point was also checked exactly.

**Scope and qualifications:** Accepted under the standard allowing external results and reasonable solver logs. Neither the external fixed-5-vehicle computation nor the K≥6 commercial search was reoptimized in this review. Altman’s time-limited original-MPS COPT log is not a successful exclusion; objective 0 in a cutoff-feasibility model is not a route lower bound.

**Key sources:**

- Complete route-count proof (source path: `instances/cvrpb-n45k5vrpi/analysis/optimality-proof.md`)
- Global CVRP model and callback (source path: `instances/cvrpb-n45k5vrpi/experiments/prove_standard_cvrp.py`)
- Successful Gurobi terminal log (source path: `instances/cvrpb-n45k5vrpi/logs/gurobi-free-fleet-kge6-proof.log`)
- Compiled-MPS projection checker (source path: `instances/cvrpb-n45k5vrpi/experiments/audit_compiled_mps_projection.py`)
