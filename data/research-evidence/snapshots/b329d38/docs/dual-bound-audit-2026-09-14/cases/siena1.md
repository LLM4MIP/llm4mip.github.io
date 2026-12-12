# 17. siena1

**Adopted lower bound: ≈10219502.195349596; old COPT PDF lower bound: 10214130.1; numerical difference: 5372.095349596.**

**Verdict: passed. Evidence type: traceable original MPS and runner plus historical global numerical solver support.**

Solve the original MPS directly and review its global ObjBound and terminal log, without a new manual mathematical reduction.

**Proof argument:**

1. The retained run snapshot model.mps.gz matches the specified original MPS byte-for-byte, both compressed and decompressed. The runner ASTs are identical across the three instances. They read the model, set parameters, read .sol/.mst starts, and call optimize, with no variable LB/UB modifications, objective replacement, added constraints, or custom callback.

2. This model has 2220 rows and 13741 columns, minimization, zero objective constant, and unchanged original variable domains. The fingerprint after adding the archived Start matches the log, helping distinguish a Start from a fixing. Parameters: MIPFocus=3; 16 threads; a start is supplied.

3. The code reads ObjBound and writes result.json, agreeing with the terminal best bound to the displayed precision. It ends with TIME_LIMIT after approximately 7200 seconds, gap=2.1964%. This records a global numerical lower bound for the original problem. A time limit does not prove optimality but does not invalidate retaining the lower bound. A large RHS warning remains a numerical-precision qualification.

**Checks actually performed:** Previously executed the byte-for-byte original-input/snapshot/JSON/log comparison and reviewed the runner. Earlier executions also checked model identity after reading the model and adding the Start. This report rereads that code, parameters, and terminal log without a new solve. Added snapshot logs duplicate the local historical records and are not a second independent computation.

**Scope and qualifications:** Accepted under the standard allowing reasonable global numerical solver results. Internal cuts and the entire branch tree were not independently checked, and no commercial-solver numerical rerun was performed. API decimals are numerical records, not digit-by-digit exact certificates. Improvement over the old COPT PDF cannot be attributed to an individual parameter and does not prove an equal-budget performance advantage.

**Key sources:**

- Original runner snapshot (source path: `docs/dual-bound-audit-2026-09-14/evidence/snapshots/host-a/gurobi-20260903-173713-7765ec0a/run_gurobi.py`)
- Actual input snapshot (source path: `docs/dual-bound-audit-2026-09-14/evidence/snapshots/host-a/gurobi-20260903-173713-7765ec0a/model.mps.gz`)
- Global terminal log (source path: `instances/siena1/runs/gurobi-20260903-173713-7765ec0a/solver.log`)
- API and parameters (source path: `instances/siena1/runs/gurobi-20260903-173713-7765ec0a/result.json`)
- Previous original-model-plus-Start identity reconstruction (source path: `docs/dual-bound-audit-2026-09-14/checks/strict_round2_model_identity.json`)
