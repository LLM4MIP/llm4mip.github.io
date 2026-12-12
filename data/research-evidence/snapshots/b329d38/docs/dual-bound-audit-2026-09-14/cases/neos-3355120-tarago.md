# 18. neos-3355120-tarago

**Adopted lower bound: ≈-11123832.676970437; old COPT PDF lower bound: -11712060.9; numerical difference: 588228.223029563.**

**Verdict: passed. Evidence type: traceable original MPS and runner plus historical global numerical solver support.**

Solve the original MPS directly and review its global ObjBound and terminal log, without a new manual mathematical reduction.

**Proof argument:**

1. The retained run snapshot model.mps.gz matches the specified original MPS byte-for-byte, both compressed and decompressed. The runner ASTs are identical across the three instances. They read the model, set parameters, read .sol/.mst starts, and call optimize, with no variable LB/UB modifications, objective replacement, added constraints, or custom callback.

2. This model has 86633 rows and 7800 columns, minimization, zero objective constant, and unchanged original variable domains. The fingerprint after adding the archived Start matches the log, helping distinguish a Start from a fixing. Parameters: MIPFocus=3, Heuristics=0.01; 16 threads; a start is supplied.

3. The code reads ObjBound and writes result.json, agreeing with the terminal best bound to the displayed precision. It ends with TIME_LIMIT after approximately 8400 seconds, gap=0.1163%. This records a global numerical lower bound for the original problem. A time limit does not prove optimality but does not invalidate retaining the lower bound. In particular, check the sign convention for negative objectives: the lower bound −11123832.67697 lies below the incumbent of approximately −11110906.68929.

**Checks actually performed:** Previously executed the byte-for-byte original-input/snapshot/JSON/log comparison and reviewed the runner. Earlier executions also checked model identity after reading the model and adding the Start. This report rereads that code, parameters, and terminal log without a new solve. Added snapshot logs duplicate the local historical records and are not a second independent computation.

**Scope and qualifications:** Accepted under the standard allowing reasonable global numerical solver results. Internal cuts and the entire branch tree were not independently checked, and no commercial-solver numerical rerun was performed. API decimals are numerical records, not digit-by-digit exact certificates. Improvement over the old COPT PDF cannot be attributed to an individual parameter and does not prove an equal-budget performance advantage.

**Key sources:**

- Original runner snapshot (source path: `docs/dual-bound-audit-2026-09-14/evidence/snapshots/host-a/gurobi-20260903-191942-b870c1ab/run_gurobi.py`)
- Actual input snapshot (source path: `docs/dual-bound-audit-2026-09-14/evidence/snapshots/host-a/gurobi-20260903-191942-b870c1ab/model.mps.gz`)
- Global terminal log (source path: `instances/neos-3355120-tarago/runs/gurobi-20260903-191942-b870c1ab/solver.log`)
- API and parameters (source path: `instances/neos-3355120-tarago/runs/gurobi-20260903-191942-b870c1ab/result.json`)
- Previous original-model-plus-Start identity reconstruction (source path: `docs/dual-bound-audit-2026-09-14/checks/strict_round2_model_identity.json`)
