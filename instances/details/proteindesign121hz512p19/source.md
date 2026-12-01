# proteindesign121hz512p19

**Exact optimum: 3382.** The complete public-best witness is reproduced with zero primal improvement. An exact lower certificate independently excludes every objective at most 3381, establishing equality of the original lower and upper bounds.

The original model has 2,589,931 integer variables and 301 equalities. Its 12 position choices, each with 198 labels, induce 12 unary and 66 pair cost tables. Every original column, row and integer nonnegative domain is covered by the source audit. Integer reparameterization and a complete 63-node exclusion tree are checked by two separate arbitrary-precision implementations. The second also passes 250 small brute-force soundness tests. See the proof (`reports/proof.md`), source audit (`reports/original_source_audit.json`), and independent review (`reports/independent_review.json`).

Primal work tested COPT adaptive dictionaries, position neighborhoods, complete three-position enumeration, and annealed multistart descent. The canonical full point passes zero-tolerance rational validation and a separate native all-variable-fixed check. Search stopped early after reliable global optimality evidence; verified closure was reached about 23.37 minutes after the shared start. The primal archive and isolated replay completed after 30.81 minutes. See the primal summary (`reports/primal_summary.json`) and archive replay receipt (`reports/primal_replay_receipt.json`).

The original COPT 300-second baseline returned numerical lower bound **3216.3519470641572** with feasible objective 3382. It did not prove optimality. The exact 3382 lower bound comes from the independent combinatorial certificate. Result fields (`reports/result-20261005.json`) keep these claims separate.

Run `python verify.py --out /path/outside/package/receipt.json`, optionally with `--tmp-dir /path/to/scratch`. Verification needs only Python's standard library. It checks every published hash and both inner archive manifests, validates the complete original point, safely extracts the dual archive, and reruns the original-source audit and both integer proof engines. No solver, solver license, NumPy or network access is needed.

- Original model (`input/proteindesign121hz512p19.mps.gz`), provenance (`input/provenance.json`), and complete canonical solution (`solution/best.sol.gz`)
- Primal research archive (`artifacts/research_primal.zip`) and dual research archive (`artifacts/research_dual.zip`)
- Primal validation (`reports/primal_validation.json`), native fixed-point check (`reports/native_fixed_check.json`), and dual replay receipt (`reports/dual_replay_receipt.json`)
- Verifier (`verify.py`)

The primal public archive removes only two standalone numeric LicenseID console/parameter metadata lines. Its original/private and public member hashes are recorded in PUBLICATION_TRANSFORMS.json and archive_manifest.json; RESEARCH_MANIFEST.json preserves the private original manifest. All algorithm parameters and mathematical payload bytes are preserved. The dual archive is copied byte for byte from its frozen verified evidence package. Both private originals remain unchanged. Generic non-secret host/workspace paths remain as provenance; process CPU/RSS coverage is partial and is not presented as whole-task totals.

This adaptive research is excluded from frozen benchmark counts (`comparison_eligible=false`). It is an executable exact certificate, not a Lean formalization.
