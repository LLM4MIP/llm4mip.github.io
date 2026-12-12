# `neos-3615091-sutlej`

## Result

This is a minimization instance. Status: **optimal (exact strict track)**. Validated upper bound P = **-1048730.9379120774**; adopted original-global lower bound D = **-1048730.9379120774**. Reported relative gap: **0%**.

The validated experiment baseline is -1048730.9379120774; the recorded primal change is 0.0. These comparisons are against this experiment baseline, not a claim about today's MIPLIB leaderboard.

## Structure and methods

**Primal.** Keep the distinct strict rational witness -5243654/5 and standard-tolerance witness -1048730.9379120774; count neither tolerance difference as an improvement.

**Dual.** Project every original integer solution to ten acyclic resource-constrained paths, price every path by an exhaustive integer-resource DP, and independently replay every required branch node. Exact objective lattice 1/5 permits outward rounding of node bounds. The strict original feasible objective and checked strict lower bound are both -5243654/5; the distinct standard-tolerance witness is reported separately.

The role record compares against `baseline_automatic_mip_bound` = -1397506.2960139818; the accepted lower bound improves by 348775.358102 in original objective units. This reference is an experiment run, not a current MIPLIB website bound.

## Reproduction

1. Use the included neos-3615091-sutlej.mps.gz (compressed SHA-256 `6f020f657538e05bfd0b1b3d6957d8bec1223f429725f06cd1c1eb55cd1b5a67`). Source and hash metadata: input_provenance.json.
2. Check the original solution and validation record, then run `python ../../verify_publication.py` from this instance directory. This command checks published files and does not rerun the full optimization.
3. Follow the detailed reproduction record for the accepted model, solver/checker, run fields, log and limitations.

## Evidence

- Original solution: best.sol (SHA-256 `ee7216871df8cea4be8d9fb2bc40ee3ac2e00a5c3d2ff428fe26357e8994e698`).
- Original-model validation: validation.json (SHA-256 `76fea2e33c566d4294c1beb779839c0e4235fb2dec883e58c30eef5ecada26ee`).
- Accepted dual result: sutlej-dual-proof-v1.zip (SHA-256 `2f4127ae269da542b78ecda60d0d3bcf5d9e718d274cb445d7572eff253925c5`).
- Accepted bound record: best_global_bound.json (SHA-256 `aadeeb619c53b87e5c05a1d6d5ba09922ba4e92e95f75dd2271bfb358829209a`).
- Dual role summary: final_summary.json (SHA-256 `b8b7988afa3d9f61115bd741318cce9e5d652f1588e800cffaca10ea12d21ff8`).
- Accepted-route log: branch-price.log (SHA-256 `111bb66d39b0ed43706695193e00bcb5ae4573479b49ecd52b15f518f6035332`).
- Primal experiment ledger: experiments.jsonl (SHA-256 `c7360053ddb5eb2ce087c112d3a4e20465e78c2d21468d6f1eb826ce33728d16`).
- Research script: replay_sutlej.py (SHA-256 `8fef292027a8db97dc68925c47b6d225fde66c842a11575d3274f2e61d3a6b20`).
- Additional proof/replay material: seed-integer-recourse.sol (SHA-256 `a378760a0b980cb29b672cdfe3247d03e77347c61a7fef7b12bf2ec7ee8e94c9`).
- Additional proof/replay material: independent-strict.validation.json (SHA-256 `62e22010e09185e21c42a6ee86820f0b900167405a44698a9f50b3d6e48ebe58`).
- Additional proof/replay material: [SUTLEJ_PROOF.md](https://llm4mip.github.io/data/research-evidence/snapshots/8779d86/studies/primal-dual10-r41-50-20260927/SUTLEJ_PROOF.md) (SHA-256 `e49926699ebc06596f04059f33da7b91b1faf6a66546fd804712acea5d932155`).
- Lean formalization plan: LEAN_TRANSLATION.md.

## Formalization status

Exact self-derived strict-track proof. Translate raw-MPS Fraction parsing, path projection, exhaustive integer-resource DP pricing, complete binary branch partition, outward rounding to the 1/5 objective lattice and strict witness -5243654/5. Keep the distinct tolerance witness out of the exact theorem.
