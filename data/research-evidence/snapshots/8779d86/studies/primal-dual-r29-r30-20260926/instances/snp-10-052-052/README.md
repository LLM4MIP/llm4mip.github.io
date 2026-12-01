# `snp-10-052-052`

## Result

This is a minimization instance. Status: **open**. Validated upper bound P = **6059234264.498661**; adopted original-global lower bound D = **6055563163.869654**. Reported relative gap: **0.060586874%**.

The validated experiment baseline is 6059329714.620661; the recorded primal change is 95450.1219997406. These comparisons are against this experiment baseline, not a claim about today's MIPLIB leaderboard.

## Structure and methods

**Primal.** Transfer the public seed, perform count/inventory graph neighborhoods and original integer-recourse repair; verify the final rational witness exactly.

**Dual.** Encode counts as x = 2u + 3v with u nonnegative integer and v binary, add independently checked cumulative inventory inequalities, and solve the complete transformed model globally. The parity encoding and inventory cuts are checked against the original source; the final branch-and-bound bound is numerical.

The role record compares against `baseline_numerical_bound` = 6029068305.455084; the accepted lower bound improves by 26494858.4146 in original objective units. This reference is an experiment run, not a current MIPLIB website bound.

## Reproduction

1. Use the included snp-10-052-052.mps.gz (compressed SHA-256 `56350ec2e835ec51ad134bbb452697e0cfeb823e4f01f3ff3b65af377ca54df6`). Use the source hash recorded in the role result before accepting a downloaded model.
2. Check the original solution and validation record, then run `python ../../replay.py --dual` from this instance directory. This command checks published files and does not rerun the full optimization.
3. Follow the detailed reproduction record for the accepted model, solver/checker, run fields, log and limitations.

## Evidence

- Original solution: best.sol.gz (SHA-256 `674a0c2ee43c12d8d28a6183577ae3e0d7b07f771ed45b62251487097813243d`).
- Original-model validation: validation.json (SHA-256 `b3eeee407846b6f324187247ebcfdaa530325412cdda9eb7aa4d3624dda05cce`).
- Accepted dual result: result.json (SHA-256 `9f6377669b1a5e4518d93bff623f578f70beaab17610a9669102e3333dab768f`).
- Accepted bound record: best_global_bound.json (SHA-256 `f714838099aa39b2400b40f8766461eee8501a914a08664525274ccc7e4c41c7`).
- Dual role summary: final_summary.json (SHA-256 `71e79b37bc443de10488da80c577a207b47fcc5bdb3d6347c7ce8eb388d5ddcf`).
- Accepted-route log: solver.log (SHA-256 `3a41744d35ed9b24be23f3402a89f6513386574472a6cef739e0b88ef5eb7869`).
- Primal experiment ledger: experiments.jsonl (SHA-256 `da1a260b37ac3dc77a0858a13b58897350b9aaed08ac5b72bb2c9324b45fa1e4`).
- Research script: replay.py (SHA-256 `0d8f634194f6ff9ae5e9c97356209c7bf3bbbc884910bc38cb8e3a249d57718b`).

## Formalization status

This case remains open. A self-derived bound would need its source map and lower-bound certificate translated to Lean before claiming a Lean proof.
