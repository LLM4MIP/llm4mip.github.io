# t1717

Strict original-model primal **158260.0**, numerical global dual **137323.70814993372**, gap **13.229048%**. The instance remains open. The independent exact lower bound is **135070**.

Strict repaired baseline: 158260. Primal improvement: 0. No primal gain after separately recorded public-solution integer canonicalization. Cheapest-support equivalence, valid subset/clique cuts and pair branching were audited. Numerical global bound is stronger than the independently exact135070 certificate.

All original rows, variable bounds and integer requirements are checked with exact rational arithmetic on the original MPS decimal literals. Exact values, hashes and the gap definition are in the result record (`reports/result-20261005.json`). This adaptive research is excluded from frozen MIPLIB-v36/COPT10h benchmark counts.

Run `python verify.py` from this directory. It verifies the publication manifest and complete original feasible vector, then extracts the dual archive into a temporary directory and replays its exact certificate without a solver license. Numerical branch-and-bound bounds remain archived solver evidence; this replay does not turn them into exact certificates or rerun the optimizers. Optimization reruns require the recorded COPT/Gurobi versions, changed historical time windows and an appropriate CPU allocation.

- Primal study and all source evidence (`artifacts/research_primal.zip`)
- Dual study and all source evidence (`artifacts/research_dual.zip`)
- Primal summary (`reports/primal_summary.json`) and dual summary (`reports/dual_summary.json`)
- Complete strict solution (`solution/best.sol.gz`) and original model (`input/t1717.mps.gz`)
- Frozen official provenance (`input/provenance.json`)

Each archive preserves its own research-directory layout and checker version. The separate publication checker adds audited indicator support for the cohort. The research used up to eight physical cores per role including helpers. Early helper-affinity sampling and cumulative CPU limitations remain disclosed in the underlying records. No Lean formalization is claimed.

The set-partitioning model admits an objective-preserving cheapest-column representative for every identical row support. Primal work uses route exchange, crossover and exact-cover repair. Dual work adds valid odd-set/clique inequalities and an audited pair extension. Restricted route-deletion neighborhoods prove only local closure, while the reported global bound comes from the unrestricted equivalent model.

Publication parameter metadata: public archive copies additionally remove only standalone numeric `LicenseID` lines from `.prm` files. Algorithm parameters and all mathematical artifacts are unchanged. See the transformation record (`reports/parameter_metadata_redaction.json`). `PUBLICATION_FILES.json` inside each affected archive describes its published bytes; prior manifests remain as provenance.
