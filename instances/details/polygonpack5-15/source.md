# polygonpack5-15: zero-tolerance geometry audit and a strictly feasible solution

## Current conclusion

This directory claims neither global optimality nor a new strict global lower bound.
As of 2026-09-08, the [MIPLIB instance page](https://miplib.zib.de/instance_details_polygonpack5-15.html)
still marked the instance `open` and displayed the headline
`-55494687.6476085*`.

The study obtained a solution that is **Decimal-zero feasible on the original MPS**:

```text
-55494687.647606651289167114364937742743466392774487603790135450562431565816687970
```

An 80-digit `Decimal` replay of all 163,429 original constraints,
all variable bounds and all integer variables found zero violations.
The strict solution is `solutions/polygonpack5-15-strict.sol`;
the verification output is `solutions/strict-candidate.validation.log`.

This is a minimization model. The strict point is **worse** than the tolerance headline by
`0.000001848710832885635062257256533607225512396209864549437568434183312030`,
so it is not a headline incumbent improvement.
Among seven public revisions, only revision 3 is Decimal-zero feasible,
with objective `-54836088.62253`.
The new strict point improves that sole official strict baseline by
`658599.025076651289167114364937742743466392774487603790135450562431565816687970`.
It can therefore be described as a new strict incumbent relative to the audited
official strict point, but not as a MIPLIB headline improvement or an optimum.

## Background

MIPLIB describes the problem as selecting a maximum-area subset of 15 possibly
nonconvex polygons and packing them without overlap inside a given rectangle.
Each polygon can be rotated by 0, 90, 180 or 270 degrees.
The polygons have no fully enclosed holes, but can have concave “bays”.
The official page gives no bibliography.

Italian row names in the original MPS reveal the submitted formulation:

- `contenimento`: containment within the container;
- `vincoli_di_scelta_della_slice`: selecting a no-fit slice for an object pair and rotation pair;
- `vincoli_di_non_sovrapposizione`: linear nonoverlap halfspaces activated by the selected slice.

This matches piecewise no-fit-polygon MIP modeling.
[Lastra-Díaz and Ortuño's vertical-slice NFP paper](https://arxiv.org/abs/2206.00032)
provides methodological context; it is not asserted to be this instance's source.
The original polygon vertices were unavailable.
“Geometry recovery” here therefore means exactly recovering the submitted decimal MPS,
not independently checking collisions in unknown geometric data predating the MPS.

## Required read-only Gurobi structure check

Gurobi 13.0.1 first read the original compressed MPS on `research host`
without invoking `presolve()` or `optimize()`. The complete records are
`analysis/gurobi-13.0.1-structure.json`
and `logs/gurobi-13.0.1-structure.log`.

| Property | Value |
|---|---:|
| Variables | 48,163 |
| Constraints | 163,429 |
| Nonzeros | 804,740 |
| Continuous variables | 30 |
| `0..1` Integer variables | 48,133 |
| Nonzero objective columns | 90: 60 negative coefficients, 30 positive coefficients |
| Absolute nonzero matrix-coefficient range | `1e-5` to `44681.07324` |

The original model also has two empty, trivially satisfied rows with `-Infinity` RHS.
The strict check retains the total of 163,429 rows without counting those trivial rows as violations.
The compressed MPS SHA-256 is
`b17ab6bd54ec97a9f6d8ae89b22d6890a5a9ae4a6260ad5a8974974796156f12`.
The input file is `input/polygonpack5-15.mps.gz`.

## Exact block structure recovered from the MPS

`analysis/exact-geometry-structure.json`
is generated directly from the finite-decimal MPS literals.

| Role | Count |
|---|---:|
| Object-coordinate variables | 30, representing 15 pairs of `(x_i,y_i)` |
| presence/orientation variables | 60, representing `15 × 4` |
| no-fit slice binary variables | 48,073 |
| containment rows | 60 |
| orientation-cardinality rows | 30 |
| slice-choice rows | 1,680 |
| no-fit halfspace rows | 161,659 |

The 1,680 choice blocks are exactly
`C(15,2) × 4 × 4`: one per unordered object pair and rotation pair.
Containment right-hand sides recover a container of size `400 × 200`.
The objective's 60 orientation terms have negative coefficients,
the 30 nonnegative coordinate variables have positive costs,
and slice variables have zero cost.
These signs also support the presence-mask objective-layer screen below.

Most objects differ in bounding boxes or orientation objectives.
Objects 9 and 10 share bounding boxes and coordinate costs, but some rotation
objectives differ. This directory has not proved exact equivalence of the projected
no-fit unions, so object permutations were not used as certified symmetries.

## Strict audit of every public revision

The audit reads decimal strings directly from the MPS and solution files;
omitted solution variables are zero.
“Integrality violations” below counts every nonzero distance to an integer,
including values smaller than normal solver tolerances.
All revisions have zero bound violations.

| revision | literal objective | Row violations | Maximum row violation | Integrality violations | Decimal-zero |
|---:|---:|---:|---:|---:|---|
| 1 | `-46870192.423645968399858367376` | 5 | `2.68e-14` | 0 | No |
| 2 | `-50940915.37687850269135430680` | 10 | `3.539350e-14` | 0 | No |
| 3 | `-54836088.62253` | 0 | `0` | 0 | **Yes** |
| 4 | `-54950356.265622078516613284742` | 11 | `1.96504234e-12` | 0 | No |
| 5 | `-55494653.8357854045779237770972024416` | 17 | `6.6597077934301472e-7` | 9 | No |
| 6 | `-55494686.5559903636301614737736` | 17 | `8.2603912e-13` | 0 | No |
| 7 | `-55494687.64760849726010661386` | 9 | `5.1602e-13` | 0 | No |

Complete per-revision evidence runs from
`analysis/polygonpack5-15-public-1-exact-audit.json`
through
`analysis/polygonpack5-15-public-7-exact-audit.json`.
The original public solutions are retained in `input/`.

The MIPLIB page displays some tiny violations as `0e+00`.
That does not mean literal-decimal replay of the serialized solution is exactly zero.
The Decimal-zero criterion here is deliberately stricter than the page's solver tolerance.

## Strictly repaired point

The repair first rounds and fixes every discrete variable, finding an interior feasible
point only for the 30 coordinates.
It then retains a safety margin of at most `1e-8` on inequalities involving coordinates,
optimizes the coordinate objective and rationalizes coordinates to denominators
no larger than `10^9`.
Finally, it rereads the original MPS and checks the entire model.

The strict point selects the following objects and rotations:

```text
{0:r2, 1:r3, 2:r3, 3:r3, 4:r2, 5:r2,
 10:r3, 11:r2, 12:r0, 13:r3, 14:r1}
```

The machine-readable audit is
`analysis/strict-candidate-literal-audit.json`.
SHA-256 hashes for the solution, audit and second checker log are:

```text
25cd76ec9819d44f798f8395109196f03eacd9a26ad59964ea84872f0d9cacb4  solutions/polygonpack5-15-strict.sol
ba48396dccadc9b47c8c0c847659cf8ad9c7b66ee5118f5feb7401a1507e886d  analysis/strict-candidate-literal-audit.json
3772739510d39fa790dc24554407e3c0ae7980f404da9fc1fd61798d00893935  solutions/strict-candidate.validation.log
```

## Solver experiments

### Fixed discrete layout

COPT 8.0.4 fixed all 48,133 discrete variables and reoptimized only the
30 coordinates, returning status 1 in 0.262 seconds with numerical objective
`-55494687.647608496`.
See `experiments/fixed-pattern-summary.json`.
This establishes only numerical coordinate optimization for a fixed discrete layout;
the strict reference remains the rational safe point above.

### Orientation/presence local branching

Coordinates and all slice variables remain free.
Only the Hamming distance of the 60 orientation/presence bits from the strict point is restricted.

| Radius | Time limit / threads | Nodes | Numerical incumbent | Numerical bound | Result |
|---:|---:|---:|---:|---:|---|
| 2 | 600 s / 12 | 1,715 | `-55494687.647608496` | `-61595755.95874563` | Time limit; discrete layout unchanged |
| 3 | 420 s / 10 | 516 | `-55494687.647608496` | `-64580442.63032283` | Time limit; discrete layout unchanged |

Summaries are `experiments/radius2-summary.json`
and `experiments/radius3-summary.json`.
The script's `interpretation` text was hard-coded to radius 2;
`radius_on_60_presence_orientation_bits=3` is the correct parameter in the radius 3 file.
This textual defect does not change the numerical fields.

### Single-object and two-object neighborhoods

`experiments/object-neighborhoods/` contains 38 summaries using 30-second
limits and 4 threads: 15 single-object neighborhoods and 23 directed two-object exchanges.
Every run ended at status 8, collectively exploring 26,219 nodes in approximately
1,141.62 solver-seconds.
All 38 incumbent signatures match the strict start;
no new discrete layout required further strict validation.

### Exact objective-layer screening

`analysis/objective-layer-screen.json`
enumerates all `2^15=32,768` presence masks.
Because coordinate objective terms are nonnegative and slice costs are zero,
summing each selected object's minimum coefficient across its four orientations gives
a strict objective lower bound for that mask.
The screen proves that 31,627 masks cannot strictly improve the current strict point;
1,141 masks remain unexcluded.

This is only objective-layer exclusion: it supplies no new global lower bound for
the original MIP and does not close the remaining masks.

## Evidence scope

- The strict solution gives a feasible upper bound for minimization, not a lower bound.
- COPT `best_bound` is numerical; local-branching bounds additionally apply only to restricted neighborhoods.
- Status 8 means a time limit, not neighborhood optimality or infeasibility.
- Fixed-pattern status 1 applies only to the fixed discrete layout.
- No portable global optimality proof is available; the instance must not be labeled `optimal`.

## Reproduce the zero-tolerance checks

Run from the repository root:

```bash
python common/exact_mps_solution_check.py \
  instances/polygonpack5-15/input/polygonpack5-15.mps.gz \
  instances/polygonpack5-15/solutions/polygonpack5-15-strict.sol \
  --tolerance 0

for revision in 1 2 3 4 5 6 7; do
  python common/exact_mps_solution_check.py \
    instances/polygonpack5-15/input/polygonpack5-15.mps.gz \
    instances/polygonpack5-15/input/polygonpack5-15-public-${revision}.sol.gz \
    --tolerance 0
done

python instances/polygonpack5-15/experiments/recover_geometry_xml.py \
  instances/polygonpack5-15/input/polygonpack5-15.mps.gz \
  instances/polygonpack5-15/analysis/reproduced-geometry-and-solution-audit.json \
  --solution instances/polygonpack5-15/solutions/polygonpack5-15-strict.sol \
  --active-limit 1e-8

python instances/polygonpack5-15/experiments/screen_object_subsets15.py \
  instances/polygonpack5-15/input/polygonpack5-15.mps.gz \
  -55494687.647606651289167114364937742743466392774487603790135450562431565816687970 \
  instances/polygonpack5-15/analysis/reproduced-objective-layer-screen.json

(cd instances/polygonpack5-15 && sha256sum -c SHA256SUMS)
```

The first command should report zero row, bound and integrality violations;
the revision loop reproduces the official-solution audit table.
Geometry-recovery and objective-screening commands create new replay outputs.
Do not overwrite archived files; compare the generated conclusion fields with the archived JSON.
When Windows PowerShell lacks `sha256sum`, use `Get-FileHash -Algorithm SHA256`
to check entries in `SHA256SUMS` individually.

## File inventory and exclusions

- `input/`: original MPS and seven official solution revisions;
- `analysis/`: read-only Gurobi structure, exact geometry structure, seven official audits, strict-point audit and mask screen;
- `solutions/`: final strict solution and second-checker log;
- `experiments/`: structure recovery, objective screening, COPT scripts and local-experiment summaries;
- `logs/`: Gurobi read log;
- `SHA256SUMS`: SHA-256 of every archived file except the checksum list itself.

The following older file was not archived:

```text
polygonpack5-15-rev7-polished-literal-audit.json
```

It came from an older parser without XML-solution support, which incorrectly treated a
nonempty XML solution as all zeros.
The earlier `*-polished-literal-audit-v2.json` used a `1e-5` safety margin and is also omitted.
The final evidence is the `margin1e8` strict solution and two zero-tolerance checks in this directory.
