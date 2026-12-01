# 20. sing11

**Adopted lower bound: ≈18853382.0323116; old COPT PDF lower bound: 18776564.1; numerical difference: 76817.9323116.**

**Verdict: passed. Evidence type: original MPS plus historical global numerical solver support at the root.**

Built-in cuts at the original problem’s root provide a global ObjBound; bounds from the 74-block LNS are not used.

**Proof argument:**

1. gurobi_probe.py reads the original MPS directly, and apply_sparse_start only sets Start. Filling omitted entries with zero and rounding integer start values do not change variable domains. Checked 105858 rows, 175352 columns, 479075 nonzero coefficients, the original objective sense, and zero constant; reconstruction with the original start gives the matching fingerprint.

2. The historical environment is Gurobi13.0.2 on Windows: TimeLimit=1200, Threads=4, Seed=512, Presolve=2, Cuts=3, MIPFocus=3, Symmetry=2, Heuristics=0, NodeLimit=1. These govern the search strategy; NodeLimit does not restrict the feasible set to a local neighborhood.

3. The root still relaxes the entire original problem. Checked that the terminal value is indeed the global best bound and that API ObjBound=18853382.0323116. The run ends with TIME_LIMIT, 1 node, 355822 simplex iterations, and gap1.3358%. Retain this global numerical original-problem bound.

**Checks actually performed:** Reread the root-run source, sparse start, parameters, and terminal log. The original-MPS-plus-Start fingerprint had previously been checked. Explicitly exclude the 74-block neighborhood search and its conditional bounds from this argument.

**Scope and qualifications:** Accepted under the numerical solver standard; optimality is not claimed. The 13.0.2 root LP was not replayed. Neither the number of root cuts nor an old multiplier file is presented as a complete exact dual certificate.

**Key sources:**

- Original root-run and Start code (source path: `instances/sing11/scripts/gurobi_probe.py`)
- Historical parameters and API values (source path: `instances/sing11/artifacts/sing11-gurobi-rootcuts-1200s.json`)
- Global root terminal log (source path: `instances/sing11/logs/sing11-gurobi-rootcuts-1200s.log`)
- Original start (source path: `instances/sing11/input/sing11-public-2019-odh-cplex.sol.gz`)
- Model-identity reconstruction records (source path: `docs/dual-bound-audit-2026-09-14/checks/strict_round2_model_identity.json`)
