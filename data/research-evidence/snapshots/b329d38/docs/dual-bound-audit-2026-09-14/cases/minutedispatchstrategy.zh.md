# 13. minutedispatchstrategy

**Adopted lower bound: ≈3109.9034777596576; old COPT PDF lower bound: 3109.78686; numerical difference: 0.1166177596576.**

**Verdict: new numerical bound adopted; old-PDF discrepancy remains unresolved. Evidence type: original model plus historical global numerical solver closure; historical discrepancy retained as a qualification.**

Solve the original MPS directly and use its global ObjBound; recompute the existing witnesses exactly to examine tolerances.

**Proof argument:**

1. The solve branch of run_gurobi.py reads the original MPS directly and sets only the Start. It does not apply the integer-variable LB/UB fixings of the fixed branch. This global baseline therefore covers the original feasible set without a manual reduction or local restriction.

2. The terminal global status is OPTIMAL. The API records ObjBound=3109.9034777596576, an incumbent of the same value, and gap=0. The original model has 80194 rows and 41761 columns, is a minimization problem, and has objective constant 0.

3. The unchanged original model and reviewed global solver result support retaining approximately 3109.90347776 as a numerical lower bound. Residual calculations on the primal point cross-check numerical quality; they do not substitute a primal witness for a dual proof.

**Checks actually performed:** Independently recomputed all rows for 6 existing points. The strict global solution has maximum row residual approximately 1.109×10⁻¹¹. Another COPT-window solution has objective 3109.903146813258 but maximum row violation approximately 7.576×10⁻⁷ and is indeed not exactly feasible. Checked the original global runner, tolerance 1e-9, and historical terminal log without restarting optimization.

**Scope and qualifications:** The new lower bound is adopted under the user’s decision. However, the frozen old-PDF primal=3109.90308 lies approximately 0.00039776 below it, and that particular original solution is still missing. A residual in a different COPT solution cannot explain that specific old record. The historical discrepancy remains unresolved; no validated counterexample was found. Adopting the value is a usage decision, not a declaration that the unresolved issue has been proved closed.

**Key sources:**

- Global and fixed-branch code (source path: `instances/minutedispatchstrategy/scripts/run_gurobi.py`)
- Global terminal log (source path: `instances/minutedispatchstrategy/experiments/baseline-gurobi/gurobi.log`)
- API values (source path: `instances/minutedispatchstrategy/experiments/baseline-gurobi/summary.json`)
- Independent full checks of six original-model points (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/two_case_recheck/solution_audit.json`)
- Latest complete recheck (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/two_case_recheck/RECHECK.zh.md`)
