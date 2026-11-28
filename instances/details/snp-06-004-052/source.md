> **Core reproducible result package.** The complete final original-model witness, validation, proof dependencies and selected solver evidence are published here. Full intermediate/failed-candidate archives remain unchanged locally. `python verify.py` reproduces the final original feasibility and exact lower bound; it provisions shared model/witness files into the proof bundle automatically. See scope and source hashes (`reports/core_publication_scope.json`).

# snp-06-004-052

Strict original-model primal **1869531794.2449772**; best global lower bound **1869530183.5742903** (numerical_solver); gap **8.6153693e-05%**. Conclusion: **open**. Global optimality has not been established.

The numerical solver bound is **1869530183.5742903**. The independently replayed rational lower bound is **1869197590.1467428**. Exact fractions, model and solution hashes are in the result record (`reports/result-20261006.json`).

The strictly validated starting solution has objective 1869531794.2455568. The primal improvement is **0.000579389691833 (numerical_polish)**. Repairing a public serialization establishes the baseline; it is not a research gain. Small numerical polishing is recorded separately from material improvement.

The fresh original-model 300s numerical lower bound was 1869528415.5494137; the final numerical bound improves it by 1768.0248766. Later adaptive research uses more time, so this reports progress rather than an equal-budget solver comparison.

Research notes and derivations: primal: proof (`reports/research_notes/primal/proof.md`) · dual: README_evidence (`reports/research_notes/dual/README_evidence.md`).

This fresh experiment executed the primal and dual skills concurrently, with an allocation limit of eight physical cores per task including helpers and a shared 2–2.5 hour task budget. The primal summary (`reports/primal_summary.json`) and dual summary (`reports/dual_summary.json`) describe actual methods, timing, resource records, observed helper-affinity exceptions and corrections, failures and limits. The resource limit is the protocol, not a claim that every helper was correctly pinned from process creation. Frozen public-source provenance is in `input/provenance.json`.

Run `python verify.py`. It verifies package hashes, reassembles archived parts when present, checks the complete original feasible vector with exact rational zero tolerance, and independently replays the accepted exact dual certificate without a solver license. Numerical solver bounds retain their numerical evidence grade. `python verify.py --artifacts-only` checks packaging only. Optimizer reruns require the recorded solvers and a new explicit time window; no Lean formalization is claimed.

Archive records (`reports/archives.json`) identify the core dual proof bundle. The complete final primal witness and original model are provided in the outer package. The bundle retains all dependencies read by the proof checker, proof source and selected solver evidence. `verify.py` checks hashes, provisions shared files and replays the proof. Full intermediate and failed-trial archives remain local; their original hashes and the published scope are recorded in core publication scope (`reports/core_publication_scope.json`).

The experiment is excluded from historical MIPLIB-v36 and COPT10h comparison counts. Its fresh-baseline gains are reported separately; historical comparison status is `not_assessed`.

Large core files may be split into 8 MiB binary chunks for reliable transfer. `python verify.py` reassembles and checks their original SHA256 before any mathematical replay. Solution chunk order and original compressed hashes are in `reports/solution_parts.json` when present. Full trial archives remain local.
