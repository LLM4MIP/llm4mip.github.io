# lr1dr12vc10v70b-t360

Strict feasible objective **999429.32494537874570974**, improved by **1361.65477740292100017** from the independently checked baseline. The instance remains **open**. The numerical global lower bound is **985808.9916935659**; the independently exact lower bound is approximately **985662.423026476**. The numerical gap is **1.362811%**.

The exact primal is `49971466247268937285487/50000000000000000`. The strongest exact lower bound is `246415605756619018977312544620007139149/250000000000000000000000000000000` and comes from exhaustive integer count splitting. These values, hashes, baseline and separate numerical/exact gap definitions are in the result record (`reports/result-20261005.json`). No objective-lattice rounding or optimality claim is made.

Primal research continued throughout the two-hour search window, combining time-window and route neighborhoods with continuous inventory repair, terminal-service choices and DP-guided changes. Every accepted improvement was returned to the complete original model. The final witness passes exact rational zero-tolerance checks for all 193,525 variables and 56,160 constraints. See the primal summary (`reports/primal_summary.json`) and validation (`reports/primal_validation.json`).

Dual work audited integral inventory recourse, interval mixed-integer rounding cuts, canonical shortage bounds, exact Lagrangian port dynamic programs, and count-based relaxations. A complete two-leaf count split gives the strongest exact certificate. The stronger numerical tree bound remains archived solver evidence and is not promoted to an exact certificate. See the proof chain (`reports/proof.md`), dual summary (`reports/dual_summary.json`) and count-split check (`reports/exact_count_split_validation.json`).

Run `python verify.py --out /path/outside/package/receipt.json`. Only the Python standard library is required. Verification checks every published-file hash, the full original point, the sanitized primal member manifest, and all three dual parts; it reassembles the sanitized public dual archive and verifies its SHA-256 before safely extracting and replaying the full mathematical certificate chain. Replay typically takes about four minutes. Use `--tmp-dir` to choose a temporary workspace with sufficient disk space. No solver or solver license is needed, and the numerical tree is not rerun.

- Original model (`input/lr1dr12vc10v70b-t360.mps.gz`), provenance (`input/provenance.json`), and complete solution (`solution/best.sol.gz`)
- Primal research archive (`artifacts/research_primal.zip`)
- Dual archive parts: part 1 (`artifacts/research_dual.tar.gz.part001`), part 2 (`artifacts/research_dual.tar.gz.part002`), part 3 (`artifacts/research_dual.tar.gz.part003`)
- Reassembly and replay recipe (`reports/dual_replay_recipe.json`)
- Publication transformation receipt (`reports/archive_transformations.json`)
- Package verifier (`verify.py`)

The primal publication copy removes five confirmed numeric LicenseID log-banner lines and 28 standalone LicenseID parameter metadata lines; the dual publication copy removes eight standalone LicenseID parameter metadata lines. All models, solutions, mathematical certificates, source code, optimization log lines, and algorithm parameters retain their original bytes. The primal `PUBLICATION_TRANSFORMS.json` records original/public member hashes and `PUBLICATION_FILES.json` checks current bytes. The dual `PUBLICATION_TRANSFORMS.json` records its metadata-only changes, `RESEARCH_MANIFEST.json` preserves the original manifest, and `manifest.json` checks the current public bytes. Private original archives remain unchanged. The dual parts reproduce the sanitized public archive whose hash is recorded in the recipe.

This adaptive research is excluded from frozen MIPLIB-v36/COPT10h benchmark counts (`comparison_eligible=false`). The research used at most eight physical cores per role including helpers; recorded resource switches, partial CPU/RSS accounting, interruptions and failed routes remain disclosed. Generic methods from another lr1 instance were reused with original-model checks; no historical instance bound was imported. This is an executable rational certificate, not a Lean formalization.
