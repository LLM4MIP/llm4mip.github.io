# 19. nag

**Adopted lower bound: ≈550.5405405405405; old COPT PDF lower bound: 465; numerical difference: 85.5405405405405.**

**Verdict: passed. Evidence type: traceable original MPS and runner plus historical global numerical solver support.**

Solve the original MPS directly and review its global ObjBound and terminal log, without a new manual mathematical reduction.

**Proof argument:**

1. The retained run snapshot model.mps.gz matches the specified original MPS byte-for-byte, both compressed and decompressed. The runner ASTs are identical across the three instances. They read the model, set parameters, read .sol/.mst starts, and call optimize, with no variable LB/UB modifications, objective replacement, added constraints, or custom callback.

2. This model has 5840 rows and 2884 columns, minimization, zero objective constant, and unchanged original variable domains. The fingerprint after adding the archived Start matches the log, helping distinguish a Start from a fixing. Parameters: MIPFocus=2, Cuts=2, Presolve=2, Symmetry=2, DualReductions=0, Heuristics=0.05; 32 threads; a start is supplied.

3. The code reads ObjBound and writes result.json, agreeing with the terminal best bound to the displayed precision. It ends with TIME_LIMIT after approximately 3600 seconds, gap=42.6520%. This records a global numerical lower bound for the original problem. A time limit does not prove optimality but does not invalidate retaining the lower bound. Approximately 960 is this run’s incumbent; 550.54054 is the global lower bound. Comparison with the old-PDF primal=930 therefore creates no bound-order contradiction.

**Checks actually performed:** Previously executed the byte-for-byte original-input/snapshot/JSON/log comparison and reviewed the runner. Earlier executions also checked model identity after reading the model and adding the Start. This report rereads that code, parameters, and terminal log without a new solve. Added snapshot logs duplicate the local historical records and are not a second independent computation.

**Scope and qualifications:** Accepted under the standard allowing reasonable global numerical solver results. Internal cuts and the entire branch tree were not independently checked, and no commercial-solver numerical rerun was performed. API decimals are numerical records, not digit-by-digit exact certificates. Improvement over the old COPT PDF cannot be attributed to an individual parameter and does not prove an equal-budget performance advantage.

**Key sources:**

- Original runner snapshot (source path: `docs/dual-bound-audit-2026-09-14/evidence/snapshots/euler4/gurobi-20260903-135908-06dcd3f6/run_gurobi.py`)
- Actual input snapshot (source path: `docs/dual-bound-audit-2026-09-14/evidence/snapshots/euler4/gurobi-20260903-135908-06dcd3f6/model.mps.gz`)
- Global terminal log (source path: `instances/nag/runs/gurobi-20260903-135908-06dcd3f6/solver.log`)
- API and parameters (source path: `instances/nag/runs/gurobi-20260903-135908-06dcd3f6/result.json`)
- Previous original-model-plus-Start identity reconstruction (source path: `docs/dual-bound-audit-2026-09-14/checks/strict_round2_model_identity.json`)
