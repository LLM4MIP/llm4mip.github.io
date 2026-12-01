# `allcolor58` experiment archive

## Exact objective-42 certificate (2026-09-05)

The instance is now **solved locally with a self-contained exact certificate**:

```text
OPT = 42.
```

Every configuration capacity is even and assignment counts are integral, so
the total shipment to each store is even. Exactly 42 stores have odd total
demand. Each needs at least one unit of overstock or understock, of cost at
least one, proving the global lower bound 42. The saved witness attains that
bound with one unit of overstock at each odd-demand store and no other
deviation.

Two independent exact audits check all 84,376 variables and 197,154 original
MPS rows with zero violations. Gurobi also accepts the witness from a partial
start at objective 42, but the exact validators are the primary evidence.

- Compressed MPS SHA-256: `CECF7B32C4333A8CF3A838387AFB8D00092067C3E56BD72B48B031DF66A58397`
- Exact objective-42 witness SHA-256: `73D5C1F5504E552298467399D2CFB1B8DBA79C9703AFD8E339F65A5E6C45A23D`
- Full proof and reproduction instructions:
  [`reports/objective-42-certificate.md`](reports/objective-42-certificate.md)
- Machine-readable independent audit:
  `artifacts/objective-42-independent-audit.json`

The MIPLIB page still listed objective 258 when this study was performed. The
local result is not described as an official leaderboard update until accepted
upstream.

## Archived autonomous rerun (2026-09-05, 18:47-19:11)

The audited autonomous rerun (source path: `instances/allcolor58/framework-runs/20260905-184627/operator-audit.md`)
used 175,930/200,000 tokens and performed eleven structural diagnostics (six completed,
five errors; 60.94s actual custom runtime). It produced no new accepted solution,
bound improvement or proof. Eight web searches timed out. The previously checked
incumbent remains 258. No Gurobi/COPT optimization or GPU work was used.
The post-run original-MPS audit also rules out the agent's proposed objective-zero
target; this is not an optimality proof or a claimed public-bound improvement.

## Archived structure-only trial: research-agent-v3 (2026-09-05)

The new structure-only campaign (source path: `instances/allcolor58/framework-runs/20260905-151556/operator-audit.md`)
reproduced the public incumbent 258, with a fresh zero-tolerance check finding
no violations. It did not improve the incumbent, establish a new dual bound,
or prove optimality. It used 191,290 of 200,000 tokens in about seven minutes;
92.9% were input tokens. Only a reproduction program and a structural audit
ran (9.808 seconds combined); no new optimization algorithm was executed.
The audit's custom parser skipped indented `rhs` records and its reported
violations are invalid. Gurobi/COPT performed no optimization. Full logs,
sources, and the post-run diagnosis are preserved in the linked archive.

The older report below is retained as history: its objective-0 candidates
are invalid, and the accepted incumbent is 258, as explained in the audit correction.

> **Post-run audit correction (2026-09-04):** the official public solution with
> objective **258** was downloaded and independently checked against all
> 197,154 original rows, bounds, and integrality conditions with zero
> violations. The objective-0 candidates generated in this run remain invalid;
> they do not improve the verified public incumbent. No optimality proof was
> obtained.

## Archived controller result at a glance

The following subsection describes the earlier controller run only. It is
retained for audit history and is superseded by the exact objective-42
certificate above.

That earlier archive recorded a **partial result** for the MIPLIB instance
`allcolor58`.

- Objective sense: minimization.
- Best solver-accepted objective: **0**.
- Independently tolerance-verified incumbent: **none**.
- Recorded dual bound: **none**.
- Relative gap: **not available**.
- Optimality proved: **no**.
- Infeasibility proved: **no**.

The objective-0 solution files produced by custom methods were rejected by the controller's separate tolerance-based verification. They must not be treated as verified feasible solutions or as optimality proofs.

## Numerical comparison

The reconstructed background record contains no sourced public numerical primal or dual target. Accordingly, this experiment claims:

- no verified public primal-bound improvement;
- no sourced public dual-bound improvement;
- no public gap reduction; and
- no verified experiment-internal numerical improvement over a generic baseline.

No Gurobi or COPT run appears in the final experiment ledger, so there is no numerical short internal generic-solver baseline. The objective-0 candidates are experiment-internal, solver-accepted candidates only.

## Model

The instance is a sparse linear mixed-integer minimization problem with 84,376 variables, 197,154 constraints, and 515,184 nonzeros. It has 80,780 general integer and 3,596 continuous variables, no declared binaries, and no quadratic, SOS, or general constraints. All nonzero objective coefficients are positive integers. The sparse short-row structure, small integral coefficients, and large zero-cost support motivated custom constructive, propagation, repair, and proof-oriented methods.

## Experiment summary

The final ledger contains ten custom executions:

- 9 Python runs and 1 C++ run;
- 8 successful program terminations, 1 error, and 1 failure;
- 113.494353 seconds of aggregate custom runtime;
- 0 seconds of recorded direct Gurobi/COPT runtime;
- 100% custom and 0% direct-solver share of recorded compute; and
- 63.770185 seconds for the longest custom run.

A successful custom-program termination is only evidence that declared algorithmic work completed. It is not evidence of feasibility, optimality, or infeasibility. Three runs reported objective 0; all three failed independent verification. No run reported a usable dual bound or independently checked certificate.

The compressed summary does not safely identify the exact number of distinct algorithm families or whether the formal scaled-run gate was met. Those values are not guessed; consult `method_selection.md`, `strategy.md`, and the archived run records for any more specific controller-recorded designation.

## Reproducibility

Custom programs ran CPU-only in a network-disabled sandbox using Python's standard library or C++17. Inputs and configured tools were mounted read-only, with private writable output and controller-enforced time, memory, file-size, and thread limits. CaDiCaL and DRAT-trim were configured capabilities; no checked proof from them is part of the final result. Exact machine hardware, tool versions, random seeds, and numeric sandbox limits were not present in the compressed reporting summary and are not invented here. The ledger records empty custom parameter dictionaries.

See:

- `final_report.md` for the full interpretation, run table, failure diagnosis, compute accounting, and recommended next experiment;
- `background.md` for model structure and the public-bound sourcing boundary;
- `method_selection.md` and `strategy.md` for algorithm design records, where available;
- `experiments.md` for the controller-generated human-readable ledger;
- `experiments.json` for the controller-generated machine-readable ledger; and
- `result.json` for the controller-generated final result.

## Recommended continuation

The next useful experiment is an exact row-by-row discrepancy and repair pipeline, not another blind rerun of the same constructor. It should independently parse the original model, locate every violated bound and row using exact arithmetic where possible, repair only affected constraint components, and reparse the serialized solution before submission. A subsequent SAT/PB encoding of the objective-0 face should be used for proof only if its mapping is auditable and any UNSAT certificate is independently checked.
