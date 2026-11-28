# `neos-4531126-vouga`

## Result

This is a minimization instance. Status: **open**. Validated upper bound P = **525030.8846193**; adopted original-global lower bound D = **524657.381878**. Reported relative gap: **0.0711391943%**.

The validated experiment baseline is 525030.8846193; the recorded primal change is 0.0. These comparisons are against this experiment baseline, not a claim about today's MIPLIB leaderboard.

## Structure and methods

**Primal.** Keep the validated original incumbent 525030.8846193; reject the much smaller big-M tolerance point as an integer-feasible improvement.

**Dual.** Use perspective constraints, complete dynamic-programming pricing, fleet/symmetry reductions and a frozen 2001-node branch tree; independently replay 852 pricing calls. The complete frozen archive, including all node records, is included here. The best accepted global numerical bound is 524657.381878; the lower-looking big-M tolerance point is not a valid primal improvement.

The published role record has no directly comparable initial global bound; no numerical improvement amount is invented.

## Reproduction

1. Use the included neos-4531126-vouga.mps.gz (compressed SHA-256 `a0b70d02448f678bad74bcf843582dea251773fa07e1ed9ddac95cd577712e0d`). Source and hash metadata: input_provenance.json.
2. Check the original solution and validation record, then run `python ../../verify_publication.py` from this instance directory. This command checks published files and does not rerun the full optimization.
3. Follow the detailed reproduction record for the accepted model, solver/checker, run fields, log and limitations.

## Evidence

- Original solution: best.sol (SHA-256 `26ee7aeff1953c237b6f9abafb26ce771b06415da03ab599d416f4904facfeb0`).
- Original-model validation: validation.json (SHA-256 `9decc501438396dc964f446a99d567b530a0abff6a846bb1f0f8def0c847b195`).
- Accepted dual result: branch_price-e1103253147af3ef031e46df5e99944af9001a5ce9189271fd4080fdf3ccf6b3.json (SHA-256 `e1103253147af3ef031e46df5e99944af9001a5ce9189271fd4080fdf3ccf6b3`).
- Accepted bound record: best_global_bound.json (SHA-256 `54342e6d42d4dc6594058c73eb65b1bf37b43cedf91d086a4b91b8491239cade`).
- Dual role summary: final_summary.json (SHA-256 `18d5438a411e23acbcbf16447fc75ff41eb7c712d06d7777ac2ea032577db4ad`).
- Accepted-route log: solve.log (SHA-256 `9bfd3e2caaf4d453fbb2ae42897cf5492f8138a394665cdb2ee94a080a4e07f3`).
- Primal experiment ledger: experiments.jsonl (SHA-256 `34422d230d450aac24c4ac60cff7dcbe8a86c4a33a42024661d6373be00fbacb`).
- Research script: replay_vouga_dual.py (SHA-256 `af29c7587a10b66b941165e6d2c67907572031e092f1f1d9f862bae8304f1384`).
- Additional proof/replay material: vouga-dual-1790545650.zip (SHA-256 `9c8a3434e2a2072bf6d947d6d01da5552475dc7b98137f56bcd47bc65b69f609`).

## Formalization status

This case remains open. A self-derived bound would need its source map and lower-bound certificate translated to Lean before claiming a Lean proof.
