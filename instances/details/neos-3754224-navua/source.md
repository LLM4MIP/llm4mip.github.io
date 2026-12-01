> **Core reproducible result package.** The complete final original-model witness, validation, proof dependencies and selected solver evidence are published here. Full intermediate/failed-candidate archives remain unchanged locally. `python verify.py` reproduces the final original feasibility and exact lower bound; it provisions shared model/witness files into the proof bundle automatically. See scope and source hashes (`reports/core_publication_scope.json`).

# neos-3754224-navua

Strict original-model primal **166345.74718740067**; best global lower bound **56490.87734419854** (numerical_solver); gap **66.040083%**. Conclusion: **open**. Global optimality has not been established.

The numerical solver bound is **56490.87734419854**. The independently replayed rational lower bound is **55684.414902145356**. Exact fractions, model and solution hashes are in the result record (`reports/result-20261006.json`).

The strictly validated starting solution has objective 2108583.4751875894. The primal improvement is **1942237.728 (material_improvement)**. Repairing a public serialization establishes the baseline; it is not a research gain. Small numerical polishing is recorded separately from material improvement.

The official MIPLIB page lists a tolerance-feasible headline objective of **157909.0677610051** and documents numerical inconsistency. The downloaded public points failed the campaign exact-zero checks. The gain reported here is relative to the first strictly feasible repaired baseline, and **does not claim to beat the public headline**. See [official instance context](https://miplib.zib.de/instance_details_neos-3754224-navua.html).

A separately retained original-model point satisfies the requested absolute `1e-9` feasibility/integrality tolerance with objective **166345.22964259222**. It is distinct from the zero-residual witness above. Its complete checker record is `reports/tolerance_validation.json`, and the vector is `solution/tolerance_best.sol.gz`.

The fresh original-model 300s numerical lower bound was 56265.558896342001; the final numerical bound improves it by 225.318447857. Later adaptive research uses more time, so this reports progress rather than an equal-budget solver comparison.

Research notes and derivations: dual: proof (`reports/research_notes/dual/proof.md`).

This fresh experiment executed the primal and dual skills concurrently, with an allocation limit of eight physical cores per task including helpers and a shared 2–2.5 hour task budget. The primal summary (`reports/primal_summary.json`) and dual summary (`reports/dual_summary.json`) describe actual methods, timing, resource records, observed helper-affinity exceptions and corrections, failures and limits. The resource limit is the protocol, not a claim that every helper was correctly pinned from process creation. Frozen public-source provenance is in `input/provenance.json`.

Run `python verify.py`. It verifies package hashes, reassembles archived parts when present, checks the complete original feasible vector with exact rational zero tolerance, and independently replays the accepted exact dual certificate without a solver license. Numerical solver bounds retain their numerical evidence grade. `python verify.py --artifacts-only` checks packaging only. Optimizer reruns require the recorded solvers and a new explicit time window; no Lean formalization is claimed.

Archive records (`reports/archives.json`) identify the core dual proof bundle. The complete final primal witness and original model are provided in the outer package. The bundle retains all dependencies read by the proof checker, proof source and selected solver evidence. `verify.py` checks hashes, provisions shared files and replays the proof. Full intermediate and failed-trial archives remain local; their original hashes and the published scope are recorded in core publication scope (`reports/core_publication_scope.json`).

The experiment is excluded from historical MIPLIB-v36 and COPT10h comparison counts. Its fresh-baseline gains are reported separately; historical comparison status is `not_assessed`.

Large core files may be split into 8 MiB binary chunks for reliable transfer. `python verify.py` reassembles and checks their original SHA256 before any mathematical replay. Solution chunk order and original compressed hashes are in `reports/solution_parts.json` when present. Full trial archives remain local.
