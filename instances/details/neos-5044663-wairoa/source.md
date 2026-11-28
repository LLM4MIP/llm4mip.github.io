# neos-5044663-wairoa

Strict original-model primal **4654500.0**, numerical global dual **4654300**, gap **0.004297%**. The instance remains open. The independent exact lower bound is **4654200**.

Strict repaired baseline: 4654500. Primal improvement: 0. Public headline4654484.555290672 fails strict original feasibility. Its canonical strict repair is4654500, which was not improved. Numerical4654300 uses an audited objective100 lattice and cutoff transfer; independent exact certificate proves4654200.

All original rows, variable bounds and integer requirements are checked with exact rational arithmetic on the original MPS decimal literals. Exact values, hashes and the gap definition are in the result record (`reports/result-20261005.json`). This adaptive research is excluded from frozen MIPLIB-v36/COPT10h benchmark counts.

Run `python verify.py` from this directory. It verifies the publication manifest and complete original feasible vector, then extracts the dual archive into a temporary directory and replays its exact certificate without a solver license. Numerical branch-and-bound bounds remain archived solver evidence; this replay does not turn them into exact certificates or rerun the optimizers. Optimization reruns require the recorded COPT/Gurobi versions, changed historical time windows and an appropriate CPU allocation.

- Primal study and all source evidence (`artifacts/research_primal.zip`)
- Dual study and all source evidence (`artifacts/research_dual.tar.gz`)
- Primal summary (`reports/primal_summary.json`) and dual summary (`reports/dual_summary.json`)
- Complete strict solution (`solution/best.sol.gz`) and original model (`input/neos-5044663-wairoa.mps.gz`)
- Frozen official provenance (`input/provenance.json`)

Each archive preserves its own research-directory layout and checker version. The separate publication checker adds audited indicator support for the cohort. The research used up to eight physical cores per role including helpers. Early helper-affinity sampling and cumulative CPU limitations remain disclosed in the underlying records. No Lean formalization is claimed.

Primal experiments combine complete path representations, path recombination and original-variable neighborhoods. Dual work uses checked mixed-integer rounding cuts, network/reduced-cost bounds and a proved objective lattice of100. The numerical bound4654300 and independent exact bound4654200 both include their documented transfer back to the original model; neither closes the gap to4654500.

Publication copies omit numeric solver-license identifiers from log metadata. Their `PUBLICATION_TRANSFORMS.json` records each changed member; `PUBLICATION_FILES.json` verifies current member bytes. Older internal research manifests describe the original pre-publication bytes and remain provenance, not the current publication checksum authority. Models, feasible vectors, numerical optimization log lines, algorithm parameters, certificates and source code are unchanged. See transformation records (`reports/archive_transformations.json`).

Publication parameter metadata: public archive copies additionally remove only standalone numeric `LicenseID` lines from `.prm` files. Algorithm parameters and all mathematical artifacts are unchanged. See the transformation record (`reports/parameter_metadata_redaction.json`). `PUBLICATION_FILES.json` inside each affected archive describes its published bytes; prior manifests remain as provenance.
