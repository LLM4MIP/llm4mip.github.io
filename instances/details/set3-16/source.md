# set3-16 — numerical bound improvement; unresolved

The fresh research budget is complete. The final primal point was rechecked on the original MPS; the primal objective did not improve. The global numerical lower bound improved by **24562.338213188**, from 77286.32183166768 to 101848.66004485569. Final relative gap: **24.01645128%**.

Final verified primal: **134040.40975228781**. Selected completed global numerical lower bound: **101848.66004485569**. This instance is **not solved to optimality**. The selected Gurobi run stopped at its time limit (status 9); its incumbent is not a proof of optimality, and its lower bound is a numerical solver bound. No restricted-neighborhood bound is reported as global.

## Original-problem replay

From this directory, with Python 3.10 or newer and no external packages:

```sh
python scripts/replay.py --out replay_output
```

The command verifies the file manifest, substitutes every serialized variable into the original MPS using Fraction arithmetic at tolerance 1e-9, reconstructs the 1,248-variable monotone `y` projection, rederives the selected MIR cuts from original balance/resource/gating rows, and compares the compact, slim, and actual static global master at binary64 precision. It checks the identity and scope of the saved bound record. It **does not rerun branch-and-bound or independently establish the reported numerical lower bound**. Stored solver logs, source packages, and independent audit reports supply that evidence layer.

## Bound scope and precision

The original objective is the sum of nonnegative holding and backlog costs. A verified incumbent below 134041 justifies the optimality-preserving domain `cost<=134041`. The strengthened global master retains this entire domain, without local incumbent fixings. Its original global lower bound is `min(134041, derived-domain bound)`.

The window inequalities use global lower bounds of priced subproblems. A timed-out oracle can still provide such a lower bound; a local or incumbent upper bound cannot. Cross-window row multipliers have the signs required for a minimization lower bound. The saved independent audit checks the original-model prerequisites and the fixed 4/8-window source matrices; later derived numerical packages remain separately identified.

The finite boxes have tiny, explicitly documented rounding differences. In the initial 4/8 packages, 144 production upper bounds are outward for native-binary64 capacity ratios but below the original decimal-literal ratios by at most 2.09184e-14. Conversely, 112 inventory bounds are outward for literal costs but below the corresponding native-binary64 cost ratio by at most 2.28353e-11. These are limitations of an exact outward-domain certificate, not presented as counterexamples removing a feasible point. Subsequent corrected boxes and the original versions must remain distinguishable. The six initial window cuts remove no positive tiny production coefficients, so the first discrepancy causes zero additional tiny-term compensation in those cuts.

All global bound statements are **numerical**, not exact rational certificates. An exact evaluation fraction for a vector does not turn a numerical lower bound into an exact optimality proof. Original feasibility is checked with tolerance 1e-9; nonzero residuals are retained.

## Contents

- `input/`: untouched fresh official MPS, public solutions, page and provenance.
- `solutions/best.sol`: the final verified vector; finalization evidence is in `reports/snapshot.json`.
- `artifacts/`: compact/slim models, selected original-source MIR recipes, and the actual completed global-master model with its domain and support package.
- `reports/`: native source audits, primal validation, selected global result, exact-vs-numerical limitations, and portable replay output.
- `logs/`: publication copies with license metadata and machine-specific paths removed; raw campaign logs remain unchanged.
- `artifacts/research_sources/`: original current-campaign implementation sources, preserved as reference code with copy hashes.

Original decompressed MPS SHA-256: `09a942aeb38a5f2eebe91e78fc878a3ac2d3351d327568f6e4382edad67ab869`. File identities are recorded in `manifest.json`.

Only this campaign's fresh official inputs and newly developed code were used. Earlier local instance research and skill casebook retrieval were excluded.

Official source: [MIPLIB set3-16 page](https://miplib.zib.de/instance_details_set3-16.html).


Full historical primal/dual search evidence, including unsuccessful approaches, is in research archives (`artifacts/RESEARCH_ARCHIVES.md`). The resource exception record (`reports/resource_exception_note.json`) discloses a brief local hash-check overlap with an eight-core remote stream; strict all-time compliance is not asserted. Subsequent batches reserve a local control core within each eight-core total.

Publication metadata cleanup is recorded in `reports/publication_metadata_update.json`. It supersedes preparation-time copy hashes for the listed files only; original model, solution, parameter and mathematical certificate values are unchanged. Historical research scripts retain reference status.
