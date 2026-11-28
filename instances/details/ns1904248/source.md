# ns1904248

Strict original-model primal **35.26253512665094**, numerical global dual **23.69999969999989**, gap **32.789859%**. The instance remains open. The independent exact lower bound is **14.130475165555**.

Strict repaired baseline: 37.017633016848471. Primal improvement: 1.75509789019753. Primal improvement is measured against the strictly repaired public baseline, not the infeasible public serialization. Raw objectives of weakened derived models are not original primal improvements.

All original rows, variable bounds and integer requirements are checked with exact rational arithmetic on the original MPS decimal literals. Exact values, hashes and the gap definition are in the result record (`reports/result-20261005.json`). This adaptive research is excluded from frozen MIPLIB-v36/COPT10h benchmark counts.

Run `python verify.py` from this directory. It verifies the publication manifest and complete original feasible vector, then extracts the dual archive into a temporary directory and replays its exact certificate without a solver license. Numerical branch-and-bound bounds remain archived solver evidence; this replay does not turn them into exact certificates or rerun the optimizers. Optimization reruns require the recorded COPT/Gurobi versions, changed historical time windows and an appropriate CPU allocation.

- Primal study and all source evidence (`artifacts/research_primal.zip`)
- Dual study and all source evidence (`artifacts/research_dual.zip`)
- Primal summary (`reports/primal_summary.json`) and dual summary (`reports/dual_summary.json`)
- Complete strict solution (`solution/best.sol.gz`) and original model (`input/ns1904248.mps.gz`)
- Frozen official provenance (`input/provenance.json`)

Each archive preserves its own research-directory layout and checker version. The separate publication checker adds audited indicator support for the cohort. The research used up to eight physical cores per role including helpers. Early helper-affinity sampling and cumulative CPU limitations remain disclosed in the underlying records. No Lean formalization is claimed.

Primal search alternates changes to the discrete geometric connectivity with continuous-coordinate repair, then checks the complete original vector. Dual work uses a checked Boolean/connectivity projection, sorted one-dimensional projections and exact rational LP certificates, together with subset, triple and forest inequalities. The exact projection certificate and the stronger numerical MIP tree are distinct evidence.

The sparse-array mapping replay requires NumPy and SciPy (`requirements.txt`). The original feasible-point check and rational bound arithmetic themselves use the Python standard library. No optimizer or optimizer license is imported by the replay.

Publication parameter metadata: public archive copies additionally remove only standalone numeric `LicenseID` lines from `.prm` files. Algorithm parameters and all mathematical artifacts are unchanged. See the transformation record (`reports/parameter_metadata_redaction.json`). `PUBLICATION_FILES.json` inside each affected archive describes its published bytes; prior manifests remain as provenance.
