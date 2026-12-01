# supportcase23

Strict original-model primal **-12160.659354160929**, numerical global dual **-12345.87023419769**, gap **1.523033%**. The instance remains open. The independent exact lower bound is **-12426.92156976**.

Strict repaired baseline: -12160.659354160929. Primal improvement: 0. Public starting material required exact repair/canonicalization. No substantive primal improvement. Numerical dual is separate from the weaker independently replayed rational branch certificate.

All original rows, variable bounds and integer requirements are checked with exact rational arithmetic on the original MPS decimal literals. Exact values, hashes and the gap definition are in the result record (`reports/result-20261005.json`). This adaptive research is excluded from frozen MIPLIB-v36/COPT10h benchmark counts.

Run `python verify.py` from this directory. It verifies the publication manifest and complete original feasible vector, then extracts the dual archive into a temporary directory and replays its exact certificate without a solver license. Numerical branch-and-bound bounds remain archived solver evidence; this replay does not turn them into exact certificates or rerun the optimizers. Optimization reruns require the recorded COPT/Gurobi versions, changed historical time windows and an appropriate CPU allocation.

- Primal study and all source evidence (`artifacts/research_primal.zip`)
- Dual study and all source evidence (`artifacts/research_dual.tar.gz`)
- Primal summary (`reports/primal_summary.json`) and dual summary (`reports/dual_summary.json`)
- Complete strict solution (`solution/best.sol.gz`) and original model (`input/supportcase23.mps.gz`)
- Frozen official provenance (`input/provenance.json`)

Each archive preserves its own research-directory layout and checker version. The separate publication checker adds audited indicator support for the cohort. The research used up to eight physical cores per role including helpers. Early helper-affinity sampling and cumulative CPU limitations remain disclosed in the underlying records. No Lean formalization is claimed.

The structural reduction fixes dominated time binaries, retains the shared/scenario decisions, and adds exactly checked facets. Primal experiments searched coupled neighborhoods with continuous repair. Dual evidence combines valid facets, optimization-based bound tightening and a complete rational branch partition; the numerical search-tree bound is stronger than that independently certified partition bound.

Publication copies omit numeric solver-license identifiers from log metadata. Their `PUBLICATION_TRANSFORMS.json` records each changed member; `PUBLICATION_FILES.json` verifies current member bytes. Older internal research manifests describe the original pre-publication bytes and remain provenance, not the current publication checksum authority. Models, feasible vectors, numerical optimization log lines, algorithm parameters, certificates and source code are unchanged. See transformation records (`reports/archive_transformations.json`).

Publication parameter metadata: public archive copies additionally remove only standalone numeric `LicenseID` lines from `.prm` files. Algorithm parameters and all mathematical artifacts are unchanged. See the transformation record (`reports/parameter_metadata_redaction.json`). `PUBLICATION_FILES.json` inside each affected archive describes its published bytes; prior manifests remain as provenance.
