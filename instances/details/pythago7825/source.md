# `pythago7825` experiment

## Exact infeasibility theorem transfer (2026-09-05)

**Global conclusion: the MIP is infeasible.**

The model is exactly the degree-one-reduced core of the standard Boolean
Pythagorean-triples formula `F_7825`: every retained Pythagorean triple must be
non-monochromatic, and reversing the degree-one eliminations extends any core
coloring to the full formula. The local checker matches all 3,745 variables and
14,672 MPS rows to the 7,336-triple reduced core.

The published UNSAT theorem for `F_7825`, combined with this exact encoding
crosswalk, therefore proves the MIP infeasible. The approximately 200 TB DRAT
proof and its compressed reconstruction certificate were not replayed or
redistributed here, so this is a **literature-dependent theorem transfer**, not
a self-contained local proof archive. See the
15-instance structural report (`../../docs/top15-structural-investigation-2026-09-05.md#2-pythago7825`)
for the evidence boundary and sources.

The controller run below predates this exact crosswalk and is retained as
experiment history; its `unknown` status describes that run only.

> **Batch-3 accounting note (2026-09-04):** the 14,400 solver-seconds quoted
> below aggregate historical runs already present in this directory. The new
> batch-3 controller launched no additional Gurobi or COPT job for this
> instance, so the batch itself stayed within the global 1,800-second solver
> allowance. The new work was solver-independent NAE-SAT/hypergraph search and
> proof experimentation; it still produced neither a coloring nor a checked
> infeasibility certificate.

## Archived controller result at a glance

**Archived run status: unknown (partial negative result).**

No feasible solution passed tolerance-based verification, and no infeasibility or optimality proof was obtained. The best solver dual bound was `0`; there is no verified finite primal bound, so the final relative gap is undefined.

The instance is a zero-objective binary feasibility model with 3,745 variables and 14,672 three-term constraints. Complementary row pairs require every 3-element hyperedge to contain both colors, making the model a 3-uniform hypergraph 2-coloring problem, equivalently monotone NAE-3SAT.

## Bound comparison

- Public primal improvement: **no**.
- Sourced public dual improvement: **no**; final dual `0` equals the documented public dual `0`.
- Improvement over short internal baselines: **no**.
- Gap reduction: **no claim possible**, because no verified primal bound exists.
- Public record: **none**.

A custom C++ run reported `9`, but the controller did not verify it as a feasible MIP objective. Since every feasible solution would have objective `0`, the value is treated only as a residual-violation search score.

## Execution summary

| Category | Runs | Successful custom runs | Runtime (s) | Share |
|---|---:|---:|---:|---:|
| Direct Gurobi/COPT | 6 | — | 14,400.190 | 98.924% |
| Custom C++/Python | 7 | 3 | 156.578 | 1.076% |
| Total | 13 | 3 | 14,556.768 | 100% |

The short generic baseline was one approximately 900-second run from each solver, totaling 1,800.053 seconds. Later direct runs totaled 12,600.138 seconds and did not improve it. The longest successful/scaled custom run lasted 91.468 seconds.

All four Gurobi runs and both COPT runs stopped at time limits. These terminations are not proofs. No independently checked SAT/DRAT certificate was produced.

## Algorithm design

The custom work used the solver-independent hypergraph/NAE-SAT abstraction rather than hiding a generic MIP solve:

- a C++ coloring/local-search method minimized monochromatic hyperedges and reached a residual score of 9;
- Python methods exercised preprocessing, encoding, and proof-oriented tooling;
- several proof-pipeline revisions failed through runtime or solver-integration errors;
- CaDiCaL and `drat-trim` were configured as trusted capabilities, but no checked certificate resulted.

There were seven custom launches, three with controller status `success`. The compressed report does not expose enough information to certify every configured algorithm-first threshold or the exact number of distinct algorithm families; the proof target was not achieved. Successful completion of a custom run is not equivalent to feasibility or proof.

## Reproducibility

Custom code ran CPU-only in controller-enforced bubblewrap sandboxes with no network, read-only model/source/tool inputs, and private writable output. Python standard library and C++17 were available. Time, memory, output size, and threads were controller-controlled. The compressed summaries do not expose reliable CPU/RAM details, exact sandbox limits, random seeds, or Gurobi/COPT version strings, so these are not invented here. Per-run parameters and statuses are preserved in `experiments.json` and summarized in `experiments.md`.

See `final_report.md` for the structural analysis, individual terminations, verification boundary, failure diagnoses, runtime accounting, and recommended next experiment.

## Recommended continuation

Use a validated monotone NAE-SAT encoding with deterministic variable mapping and color-complement symmetry breaking. Seed it with the best local-search coloring and apply exact repair or incremental CDCL to the residual conflict core. Any UNSAT result must include a proof independently checked with `drat-trim`; any SAT assignment must be translated back and tolerance-verified against the original MIP.
