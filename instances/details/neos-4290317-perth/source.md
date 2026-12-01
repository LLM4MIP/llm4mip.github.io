# neos-4290317-perth

**Numerically globally optimal objective: 3,017,171.1907786024 (minimization).**

The latest freshly downloaded public solution, ID 6, evaluates to 3,017,180.6953300657 on the original MPS. This study improves it by about **9.5045514634**. All six downloaded public vectors were audited; ID 3 fails the strict 1e-9 check, while IDs 1, 2, 4, 5, and 6 pass.

The final complete vector passes original-MPS feasibility and integrality checks at 1e-9 using exact rational substitution of the original decimal literals. Its maximum row violation is 1.603e-11, bound violation 6.76437e-12, and integrality violation zero. Twenty independently optimized free-copy subproblems give the same objective to binary64 precision. The exact vector objective minus the rationalized reported binary64 bounds is about +8.20768e-12. This is **solver numerical global optimality, not an exact rational MIP certificate**. The evaluation fraction of a feasible vector alone does not upgrade the lower bound to an exact proof.

## Replay

From this directory, using Python 3.10 or newer (standard library only):

```sh
python scripts/replay.py --out replay_output
```

This verifies the manifest, the complete original vector, every source-to-copy-model coefficient/domain/row/objective mapping at binary64 precision, all recorded solver statuses, and the numerical primal/bound residual. It does **not** rerun branch-and-bound. The stored successful replay is under `reports/final_replay/`.

Optional numerical re-solve requires a working COPT or Gurobi Python installation and license:

```sh
python scripts/solve_blocks.py --solver copt --threads 1 --seconds-per-block 600
```

The models run sequentially. Every block must return its solver's optimal status; a timeout is reported as `INCOMPLETE`, not success. Re-solving times and final floating-point residuals can vary by solver version and hardware. The original witness can always be checked separately with the first command.

## Why the decomposition is valid

The original model has 54,708 variables, 65,580 rows, and 398,380 matrix nonzeros. Removing eight shared columns leaves 20 independent blocks, each with 2,729 private variables and 3,279 rows. Five continuous columns create the actual continuous coupling; a sixth continuous shared column is isolated, and two binary columns provide the remaining coupling.

Every original row occurs in exactly one block. Private costs occur once, shared costs are divided equally among the 20 blocks, and isolated variables have zero minimum cost. Giving each block a free copy of the shared variables relaxes the original model, so the sum of all block lower bounds is global. All block solutions choose the same shared values `[0,0,0,0,0,0,1,1]`, allowing them to be combined into the original feasible vector.

Eighteen blocks closed in the first COPT 8.0.4 pass, block 16 closed in a longer COPT pass, and block 8 closed with Gurobi 13.0.3. All used zero relative and absolute MIP gaps, explicit thread limits, and feasibility/integrality tolerances of 1e-9. The raw binary64 primal-minus-bound result and the residual after rationalizing the reported binary64 bounds are both retained by the replay.

## Evidence and provenance

- `input/`: untouched official MPS, downloaded page, all six public vectors, and source provenance.
- `solutions/best.sol`: the single canonical final serialized vector.
- `reports/`: strict final validation, public baseline audit, native model crosswalks, numerical summary, and mathematical review.
- `artifacts/blocks/`: the selected 20 solver results, parameters, witnesses, and models.
- `logs/`: publication copies with license metadata and machine-specific paths removed. Original logs remain unchanged in the private campaign archive.
- `artifacts/research_sources/`: original campaign implementation sources and their copy hashes. These retain their campaign-relative layout; use the portable commands above for package replay.

For COPT blocks, the generic `write(.mps.gz)` call did not create an export. Their models were therefore rebuilt **without solving**, exported with `writeMps`, and independently compared against all original coefficients, RHS values, domains, and objective terms through Gurobi 13. Block 8's Gurobi model was exported before its actual optimization. This distinction is recorded in the numerical summary.

Original decompressed MPS SHA-256: `8e2853609cdaaf9c53e7f9344245a6813192dbbcc52f23bf8fca13d35f73fe24`. Exact file hashes, including the canonical solution, are in `manifest.json` and `reports/primal_summary.json`.

Only newly downloaded official data and code developed in this campaign were used. Previous local instance research and skill casebook retrieval were excluded. The result and its research history are frozen for this campaign.

Official source: [MIPLIB instance page](https://miplib.zib.de/instance_details_neos-4290317-perth.html).


Historical primal/dual research logs and unsuccessful routes are available as sanitized research archives (`artifacts/RESEARCH_ARCHIVES.md`), with raw-source hashes and complete transformation/omission records. These historical copies are separate from the portable replay entry point.

Publication metadata cleanup is recorded in `reports/publication_metadata_update.json`. It supersedes preparation-time copy hashes for the listed files only; original model, solution, parameter and mathematical certificate values are unchanged. Historical research scripts retain reference status.
