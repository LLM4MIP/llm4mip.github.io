# 12. neos-3594536-henty

**Adopted lower bound: ≈401092; old COPT PDF lower bound: 397821.689; numerical difference: 3270.311.**

**Verdict: passed. Evidence type: exact structural reduction plus historical numerical closure by two solvers.**

Normalize the free integer pairs, eliminate free flow, and reduce to a component-balance and parity model.

**Proof argument:**

1. Check all original 22924 variable domains, 11348 zero-RHS node balances, and 4966 disjoint covering pairs x_e+y_e≥1. Each pair consists of free unbounded integer variables with opposite incidence and the same positive cost w_e. Other directed flows have integer lower bounds l.

2. For an arbitrary original point, subtract floor((x+y−1)/2) from both variables in each pair. This preserves x−y and the balances, normalizes x+y to 1 or 2, and does not increase cost. The free integer domains make this valid for every original feasible point.

3. Set q=z−l≥0, r=x+y−1∈{0,1}, and k=x−1∈Z. Then Aq+B(1−r)+2Bk=b and the objective is exactly 347717+cᵀq+wᵀr. Summing over required-edge components gives component balance; reducing each node equation modulo 2 gives the parity conditions.

4. For the reverse direction, component balance and parity ensure that a=(b−Aq−B(1−r))/2 is an integer vector summing to 0 in each component. Assign integer k along a spanning tree, leaf by leaf, to solve Bk=a and reconstruct the original variables at identical cost. The reduction and original problem have the same optimum.

5. The reviewed global reduced model includes the constant 347717. Historical Gurobi and COPT logs both close numerically at 401092. Under the standard accepting numerical solver conclusions, 401092 transfers directly to the original MPS; the constant must not be added again.

**Checks actually performed:** A new standard-library checker independently reconstructed all 29306 reduced variables, 18024 equalities, 72294 nonzero coefficients, and the objective from the original MPS. It compared these item by item with the original global model-building code and exited with code 0. Also checked reverse reconstruction of the original 401092 witness and cost nonincrease for a nonnormalized example. Universality follows from the arbitrary-point proof above, not from examples.

**Scope and qualifications:** The reduction is exact; the value 401092 is supported by historical global solvers. Agreement between two solvers and a feasible 401092 point is not an independent exact lower-bound certificate. Those solvers were not rerun in this review. Neither the improve-only cutoff branch nor the weaker 400947 value replaces the original claim.

**Key sources:**

- Complete reduction proof and execution scope (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/HENTY_REDUCTION_FINAL.zh.md`)
- Independent reduction checker (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/henty_reduction_audit.py`)
- Executed check results (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/henty_reduction_audit.json`)
- Global Gurobi terminal log (source path: `instances/neos-3594536-henty/experiments/component-parity-optimal-20260907/solver.log`)
- Global COPT terminal log (source path: `instances/neos-3594536-henty/experiments/component-parity-optimal-20260907/copt-solver.log`)
