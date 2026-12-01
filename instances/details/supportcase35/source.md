# supportcase35 — exact unboundedness certificate

**The frozen original MPS is unbounded below.** Its extended-real infimum is
**−∞**; no finite optimum or finite global lower bound exists. The ordinary
primal–dual gap is **N/A**. This package contains the frozen result and its replay evidence.

The supplied finite feasible example has objective **−715255740**. It is **not
optimal**: it is one member of an arbitrarily improving feasible family.

## Source and scope

The model and all seven public solutions were downloaded afresh from
[MIPLIB](https://miplib.zib.de/instance_details_supportcase35.html) for this
campaign. URLs, download time and source hashes are in `input/provenance.json`;
numbered public files are in `input/public_solutions`. That provenance file
retains the original download-relative filenames. The frozen HTML includes
solution ID 7. No previous local instance research was reused.

This conclusion uses the **literal decimal coefficients of the original MPS**,
without rounding coefficients or substituting a nearby model. The model has
12941 variables, 6334 rows and 576 integer variables. The fresh Gurobi 13 native
crosswalk agrees with the independently parsed matrix, objective and domains.

| Artifact | SHA-256 |
|---|---|
| Decompressed original MPS | `da6e61781865b84b8c605e6d23f49f440a06f22aca5e38a78bf6cb9166cf5fc2` |
| `input/supportcase35.mps.gz` | `caa88d02c7d522fc91c508242259637901d7fa404ca67e262b54563f7f8ef43d` |
| `solutions/finite_example.sol` (canonical ASCII/LF) | `57b9cb720459a8daacb16ceb191a420ef1434e58a8104aed277118d75171b1b0` |

The prior CRLF serialization had a different hash; the correction is documented
in `reports/primal_serialization_correction.json`. The mathematical vector is
unchanged. All final references use the LF hash above.

## Exact proof

The all-zero vector is feasible. Let direction `d` equal 1 on
`x1459, x7818, x7838, x7858, x12199` and 0 elsewhere. These five variables are
continuous, nonnegative and have no upper bound. All integer directions are 0.
Their original constraint columns cancel, so **Ad = 0 in every original row**.
Thus `x(λ) = λd` is feasible for every real `λ ≥ 0`.

The exact objective slope is

```text
−19.5 + 3 × 6.49999976158142
= −0.00000071525574
= −35762787 / 50000000000000 < 0.
```

The supplied example uses `λ = 10^15`, giving objective `−715255740`. Its full
serialized vector has exactly zero row, bound and integrality violation.
Three independently implemented original-source checks were recorded; the
portable replay includes an independent rational ray checker and the exact
streaming feasibility checker.

## Reproduce without a solver

Requirements: Python 3 standard library only. From this package directory:

```sh
python scripts/replay_unbounded.py
```

This verifies all three frozen input hashes, checks the finite example and zero
base against the original model, proves the ray conditions from original MPS
literals, and re-audits all seven public vectors. Results go to `replay_output/`,
leaving the frozen package reports intact. A successful run prints `passed: true`
and `conclusion: unbounded_below`. Do not run Python with `-O`: the independent
ray checker uses assertions for proof obligations.

The actual successful preparation run is preserved in
`reports/frozen_replay/summary.json`, with detailed per-row ray checks and exact
feasibility reports. It was run on one allocated remote core, without a solver.

Individual commands, after creating an output directory, are:

```sh
python scripts/supportcase35_dual_check_ray.py input/supportcase35.mps.gz replay_output/ray
python scripts/fresh_streaming_check.py input/supportcase35.mps.gz solutions/finite_example.sol --out replay_output/finite.json --expected-model-sha256 da6e61781865b84b8c605e6d23f49f440a06f22aca5e38a78bf6cb9166cf5fc2 --expected-compressed-sha256 caa88d02c7d522fc91c508242259637901d7fa404ca67e262b54563f7f8ef43d --expected-solution-sha256 57b9cb720459a8daacb16ceb191a420ef1434e58a8104aed277118d75171b1b0
```

## Public solutions and numerical solver evidence

At absolute row/bound/integrality tolerance `1e−9`, public IDs **1, 3, 4, 5, 7**
pass; IDs **2 and 6 fail**. IDs **1, 4, 5** have exactly zero violations.
Latest ID 7 passes tolerance but is not exact-zero. Its objective recomputed
from literal source decimals is approximately **−448327.525610868**, differing
from its reported headline **−448327.524278849**. The exact fractions and all
violations are preserved in the replay and baseline reports.

COPT 8.0.4 independently terminated with **numerical status 3**, reported as
unbounded in its log. Its `−1e30` objective/bound fields are solver infinity
sentinels, **not finite optima or accepted finite global bounds**. This numerical
status is supporting evidence; the rational recession certificate establishes
the exact conclusion. Actual solver parameters and a redacted log are in `logs/`.

## Package evidence and limitations

- `reports/native/`: original-model Gurobi crosswalk and the streaming checker's
  native synthetic crosswalk and scope. Synthetic probes cover ranges, objective
  constants, negative bounds and integer-marker defaults. Ambiguous or unsupported
  MPS constructs are rejected rather than guessed.
- `reports/`: original independent certificates, public baseline audits, solver
  interpretation, and the new complete replay. Historical report hashes refer to
  their original source artifacts; `artifacts/source_provenance.json` explicitly
  maps original to published bytes when redaction or formatting changed them.
- `scripts/`: checking implementations copied byte-for-byte, plus the new portable
  orchestration wrapper. No solver installation or license is needed for replay.
- `artifacts/root_independent_original_checker.py`: preserved third checker source
  with its original campaign-relative paths, for provenance rather than the portable
  command. `artifacts/manifest.json` covers every frozen package file except itself.

Public log copies omit license/machine metadata and private runtime paths.
Original research files and the unsanitized archive remain unchanged outside
this package. The streaming checker uses exact rational arithmetic and retains
O(rows + variables + serialized solution) state; this package makes no
large-instance runtime or memory benchmark claim. Its documented parser scope
is narrower than arbitrary MPS dialects, and it has been actually replayed on
this frozen instance.


Historical primal/dual research logs and unsuccessful routes are available as sanitized research archives (`artifacts/RESEARCH_ARCHIVES.md`), with raw-source hashes and complete transformation/omission records. These historical copies are separate from the portable replay entry point.
