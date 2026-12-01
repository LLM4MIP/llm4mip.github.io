# rwth-timetable

Strict feasible objective **772258** (exact `772258`), improved by `89` from the strict baseline `772347`. The instance remains **open**. The numerical global lower bound is **755608.6597750485**. The independently exact lower bound is `32171958061240614245542896542639654827435626291/50000000000000000000000000000000000000000` (approximately 643439.16122481228491085793085279310). These are separate evidence grades; no optimality or integer-objective rounding claim is made.

Primal work continued through the two-hour search window using missing-course and relationship neighborhoods, public timetable recombination, enrollment exchanges, shared-period neighborhoods, and repair of projected timetable hints on the original model. Only completed routes and original-model validations count as evidence. The complete point passes exact zero-tolerance checks for 923,564 variables, 440,134 rows, and 317,079 declared integer domains. See the primal summary (`reports/primal_summary.json`) and strict validation (`reports/primal_validation.json`).

Every value in the canonical complete solution has a terminating decimal representation; no p/q entries are needed. The complete solution (`solution/best.sol.gz`) is the canonical strict witness. The decimal companion (`solution/best_decimal.sol.gz`) is for solver interoperability. The separately checked decimal companion also passes exact zero-tolerance feasibility. The representation record (`reports/solution_representation.json`) binds both hashes and reports their actual validation grades.

Dual work combines a room-cost projection, exact-audited conflict cliques, solver tree bounds, and rational LP certificate repair. The verifier replays every final exact certificate and selects their maximum. See the dual summary (`reports/dual_summary.json`), proof (`reports/proof.md`), and result record (`reports/result-20261005.json`).

Run `python verify.py --out /path/outside/package/receipt.json`, optionally with `--tmp-dir /path/to/scratch`. Only Python's standard library is needed. Verification checks all public hashes, complete original rational feasibility at zero tolerance, the native primal archive manifest, and all dual parts before safe extraction and isolated no-solver certificate replay. The numerical tree is not rerun.

- Original model (`input/rwth-timetable.mps.gz`) and provenance (`input/provenance.json`)
- Primal archive: file 1 (`artifacts/research_primal.zip`); reassembly recipe (`reports/primal_replay_recipe.json`)
- Dual archive: part 1 (`artifacts/research_dual.tar.gz.part001`); part 2 (`artifacts/research_dual.tar.gz.part002`)
- Reassembly recipe (`reports/dual_replay_recipe.json`) and verifier (`verify.py`)

These role archives are their frozen publication copies: primal console metadata and dual .prm LicenseID lines were sanitized by the role packagers, with private-source and archive hashes recorded in their native manifests. This builder does not modify either archive. All objective numbers, algorithm parameters, models, witnesses and certificates remain covered by their recorded hashes. Non-secret workspace paths remain as provenance. Per-process CPU/RSS accounting is partial; interruptions and failed routes remain in the research evidence.

This adaptive research is excluded from frozen benchmark counts (`comparison_eligible=false`). This is executable rational verification, not a Lean formalization.
