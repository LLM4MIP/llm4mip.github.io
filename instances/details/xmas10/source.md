# xmas10 — reproducible research snapshot

**Research and archive integration are complete.** This fixed snapshot
contains an original-model feasible solution of **−497** and an independently
replayed exact global lower bound of **−507**. Thus the certified interval is
`−507 <= optimum <= −497`; optimality has **not** been proved. The independently replayed bounds are the final results of this batch.

The problem minimizes `z=-L`, where L is the odd number of vertices of the
original induced grid path. More-negative objectives are better primal values;
less-negative valid lower bounds are stronger dual results.

## Evidence in this package

| Value | Role | Evidence |
|---|---|---|
| −497 | Original feasible objective | Complete official-ID-2 vector; every original row/domain checked with exactly zero violations |
| −507 | Global original-model lower bound | Exact forest-strip pricing certificate and residual compensation, rounded on the odd objective lattice |
| −515 | Inherited globally valid bound | Independently complete 4×4 pattern enumeration and exact repricing; replayed first |

The unrounded forest lower bound is
`−508126058199 / 1000000000 = −508.126058199`. The smallest odd integer at least
this value is −507. No numerical solver termination, timeout, restricted-master
objective or public family claim replaces this exact proof. A COPT timeout is
**not** a successful reproduction of optimality or infeasibility.

The numerical −513 checkpoint, later numerical −511 cutoff exclusion and
publicly reported xmas10-2 lower bound −511 are separate historical evidence.
They are not prerequisites of this package's exact replay. The public family
−511 number is a lower bound, not a feasible solution.

## Frozen sources and hashes

Original files were downloaded afresh from the
[MIPLIB xmas10 record](https://miplib.zib.de/instance_details_xmas10.html).
`input/provenance.json` records source URLs, time and hashes; its solution
filenames retain original download-relative naming. Both numbered public
solutions and the frozen official HTML are included. Only this campaign's
research was used.

| Artifact | SHA-256 |
|---|---|
| Original decompressed MPS | `84d3f349b4da1bce21265ebc5cc702d9d8f9e0fceae5ae6343ba3823ab171f00` |
| `input/xmas10.mps.gz` | `145390d17984c22c426e82b45f63ede4e311f5f064a1e99c3222b9fee87ef414` |
| `solutions/verified_primal_497.sol` | `d41f912e57bc05564990e37402133a958552f58bdfc868d02c7f0e9d345738c4` |
| `artifacts/exact507_certificate.npz` | `b00413fe439dc36a0064cd7d51567b474651e45162149e94a68f7562f58f1510` |
| `artifacts/inherited515_certificate.npz` | `e75c1f0d000d22a097817775920d34c015fca6eb6d360b1094b37b205a9d815e` |

`artifacts/manifest.json` lists frozen package files except itself.
`artifacts/source_provenance.json` records source and published hashes. Research
originals were not modified. Published copies of the two certificate checkers
differ only by removal of their hard-coded Windows CPU6 affinity statement;
exact diffs and unchanged originals are retained. The launcher can optionally
pin a CPU chosen by its caller.

## One-command replay

Requirements: Python 3.10 or later and NumPy (`requirements.txt`). No Gurobi,
COPT, OR-Tools, solver license or optimization run is needed. Install NumPy in
your chosen environment if absent. From this package directory:

```sh
python scripts/replay.py
```

Use ordinary Python, **not `python -O`**, because proof obligations use
assertions. Output goes to a fresh `replay_output/` directory. For another run
use a new path, for example `python scripts/replay.py --out replay_again`.
Optional `--cpu N` pins the launcher and child checks to one available CPU;
otherwise the caller's affinity is inherited.

The command verifies the manifest, stages a disposable campaign-shaped
workspace beneath the output directory, and performs these checks in order:

1. Parse original decimals exactly; audit every row family, directed grid-edge
   copy, domain, objective and path/parity implication, including active-flow
   domains needed by the balanced reverse construction.
2. Validate the complete −497 vector against every original row, bound and
   integer requirement, with exactly zero violations.
3. Reconstruct the node projection, independently enumerate all 4×4 masks with
   a different cycle test, and reprice the inherited −515 certificate using
   unbounded Python integers.
4. Recheck inherited support inequalities and every initial/next-mask transition
   of all 12 width-five forest strips. Independent BFS checks 148496 transitions,
   followed by exact integer DAG pricing and residual compensation for −507.

Successful output reports `passed: true`, `verified_primal: -497`,
`exact_global_lower_bound: -507` and `optimizer_used: false`. Detailed reports,
checker console logs and staged files remain in the output directory. The
replay leaves frozen package files unchanged.

The preparation run actually passed under Python 3.12 and NumPy 2.2.1 on one
allocated CPU, without a solver. Its reports are frozen under
`reports/final_replay/`, with checker logs under `logs/portable_*`.
That run's summary identifies the preparation manifest; the final package
manifest additionally covers the resulting reports and logs. Mathematical
inputs and executable checking code were unchanged by this archival step.

## Mathematical dependencies and scope

Original degree and flow-consumption constraints force one induced endpoint
path. A strip restriction is a forest, possibly disconnected. Frontier labels
reject every internal cycle; a component leaving the frontier may be forgotten
because strip connectivity is not required. Boundary degrees permit independent
original-allowed exterior completions. All initial masks and transitions are
covered, including the empty terminal row.

For valid base-row multipliers and arbitrary strip prices, each strip is priced
over its complete forest relaxation. Adding its minimum and minimizing the
remaining node residual over original bounds gives a global lower bound.
Overlap between horizontal and vertical strips cancels through the residual.
`reports/mathematics.md` gives the exact formula and dependency chain.

The export adapter handles only the native-confirmed `FX 0/1` followed by `BV`
cards emitted for fixed binaries; it is not a general ambiguous-MPS parser.
Gurobi 13.0.3 and COPT 8.0.4 native domain crosswalk records are preserved under
`reports/native`. No rounded or replacement model is used for the exact bound
or primal validation.

`artifacts/source_code/xmas_dual_equivalence_audit.py` preserves original research
source with campaign-relative paths. The portable command instead uses the new
`xmas_publication_path_replay.py` to check these source families directly.
Metadata labelled `rmp_objective_not_global` remains diagnostic only.

The sanitized research archives contain the frozen solver logs, timeouts and failed trials, with source hashes and evidence labels.

## Final frozen comparison

The verified primal remains **−497**, with no primal improvement in this batch.
The final exact dual is **−507**, giving absolute gap **10** and relative gap
`10/497 = 2.0120724346%` (approximately **2.01207%**). Optimality remains open.
The related public family record reported lower bound **−511**; this campaign
independently proves **−507** for the original model. The recorded fresh-source
family projection audit is in `reports/family_projection_relation.json`; the
public number itself is not treated as a replayed certificate or a feasible point.

Historical `exact509_*` artifacts and `reports/replayed_snapshot/` preserve the
earlier successfully replayed snapshot. The current command uses only
`exact507_*` plus the inherited515 dependencies and writes the current final
report. Frozen solver logs and method summaries are included in the sanitized research archives linked below.


Historical primal/dual research logs and unsuccessful routes are available as sanitized research archives (`artifacts/RESEARCH_ARCHIVES.md`), with raw-source hashes and complete transformation/omission records. These historical copies are separate from the portable replay entry point.
