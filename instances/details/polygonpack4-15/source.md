# polygonpack4-15: zero-tolerance geometry audit and a strictly feasible repair

## Current conclusion

This directory claims neither global optimality nor a new strict global lower bound.
As of 2026-09-08, the [MIPLIB instance page](https://miplib.zib.de/instance_details_polygonpack4-15.html)
still marked the instance `open` and displayed the headline
`-63613643.56171419*`.

The study obtained a solution that is **Decimal-zero feasible on the original MPS**:

```text
-63613612.411253203798895776945039039679517786115253261679620248786239374280175909
```

An 80-digit `Decimal` replay of all 144,478 original constraints,
all variable bounds and all integer variables found zero violations.
The strict solution is `solutions/polygonpack4-15-strict.sol`;
the verification output is `solutions/strict-candidate.validation.log`.

This is a minimization model. The strict point is **worse** than the headline by
`31.150460986201104223054960960320482213884746738320379751213760625719824091`,
so it is not a MIPLIB incumbent improvement.
None of the five public solution revisions is Decimal-zero feasible.
“First strict point” can only mean among the official revisions audited here
and this archive, not the first such point historically or worldwide.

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
| Variables | 44,237 |
| Constraints | 144,478 |
| Nonzeros | 731,949 |
| Continuous variables | 30 |
| `0..1` Integer variables | 44,207 |
| Nonzero objective columns | 90: 60 negative coefficients, 30 positive coefficients |
| Absolute nonzero matrix-coefficient range | `1e-5` to `42327.79041` |

The compressed MPS SHA-256 is
`bb90234202f75e782b6813ff59583e638c5c29e01d8091f72fdeaa14ad57662b`.
The input file is `input/polygonpack4-15.mps.gz`.

## Exact block structure recovered from the MPS

`analysis/exact-geometry-structure.json`
is generated directly from the finite-decimal MPS literals.

| Role | Count |
|---|---:|
| Object-coordinate variables | 30, representing 15 pairs of `(x_i,y_i)` |
| presence/orientation variables | 60, representing `15 × 4` |
| no-fit slice binary variables | 44,147 |
| containment rows | 60 |
| orientation-cardinality rows | 30 |
| slice-choice rows | 1,680 |
| no-fit halfspace rows | 142,708 |

The 1,680 choice blocks are exactly
`C(15,2) × 4 × 4`: one per unordered object pair and rotation pair.
Containment right-hand sides recover a container of size `350 × 250`.
The objective's 60 orientation terms have negative coefficients,
the 30 nonnegative coordinate variables have positive costs,
and slice variables have zero cost.
These signs also support the presence-mask objective-layer screen below.

Objects `{0,1}`, `{2,3}`, `{4,5,6,7}`, `{9,10}` and `{11,12}`
have repeated bounding-box and objective-coefficient patterns.
However, the extended slice representation can use different pieces when object endpoints
are exchanged. This directory has not proved equality of the projected polyhedral unions,
so these numerical similarities are not treated as certified permutation symmetries
and do not justify extending search conclusions.

## Strict audit of every public revision

The audit reads decimal strings directly from the MPS and solution files;
omitted solution variables are zero.
“Integrality violations” below counts every nonzero distance to an integer,
including values smaller than normal solver tolerances.
All revisions have zero bound violations.

| revision | literal objective | Row violations | Maximum row violation | Integrality violations | Decimal-zero |
|---:|---:|---:|---:|---:|---|
| 1 | `-52235913.7991062816116702336` | 6 | `8.19057692e-10` | 0 | No |
| 2 | `-59349778.27123185047755816506` | 4 | `1.2573818e-13` | 0 | No |
| 3 | `-59923296.24180550884784450020372657999982707971742329115915688` | 10 | `4.69301581752e-8` | 8 | No |
| 4 | `-63613612.41121811594458122082130768361056` | 5 | `1.0967327635355990779863043e-7` | 0 | No |
| 5 | `-63613643.561714190309889893158544297551680282860` | 49 | `7.68619070502895043e-6` | 20 | No |

Complete per-revision evidence runs from
`analysis/polygonpack4-15-public-1-exact-audit.json`
through
`analysis/polygonpack4-15-public-5-exact-audit.json`.
The original public solutions are retained in `input/`.

The two main additional orientation values in revision 5 are approximately
`4.2984391e-6` and `3.3877516e-6`.
Their large negative objective coefficients create the nominal headline improvement
while violating integrality and the corresponding cardinality/slice-choice rows.
The headline is therefore a tolerance-based numerical point, not directly a
zero-tolerance feasible point.

## Strictly repaired point

The repair first rounds and fixes every discrete variable, finding an interior feasible
point only for the 30 coordinates.
It then retains a safety margin of at most `1e-8` on inequalities involving coordinates,
optimizes the coordinate objective and rationalizes coordinates to denominators
no larger than `10^9`.
Finally, it rereads the original MPS and checks the entire model.

The strict point selects the following objects and rotations:

```text
{0:r3, 1:r3, 2:r1, 3:r2, 11:r0, 12:r3, 13:r0}
```

The machine-readable audit is
`analysis/strict-candidate-literal-audit.json`.
SHA-256 hashes for the solution, audit and second checker log are:

```text
b4a065d5a2c66c02b74e6e732ad442f6bea37b3eda8d17d248069255c5bda288  solutions/polygonpack4-15-strict.sol
45271a34f8d345320b765d93a6144de0f34c37dc5b92c47f8b715f46ee260ad1  analysis/strict-candidate-literal-audit.json
02995154bc657c8948e5b5a802955bbe42bbf091965efcada385f3b35c71834c  solutions/strict-candidate.validation.log
```

## Solver experiments

### Fixed discrete layout

COPT 8.0.4 fixed all 44,207 discrete variables and reoptimized only the
30 coordinates, returning status 1 in 0.217 seconds with numerical objective
`-63613612.4112569`.
See `experiments/fixed-pattern-summary.json`.
This establishes only numerical coordinate optimization for a fixed discrete layout;
the strict reference remains the rational safe point above.

### Orientation/presence local branching

Coordinates and all slice variables remain free.
Only the Hamming distance of the 60 orientation/presence bits from the strict point is restricted.

| Radius | Time limit / threads | Nodes | Numerical incumbent | Numerical bound | Result |
|---:|---:|---:|---:|---:|---|
| 2 | 600 s / 12 | 3,093 | `-63613612.4112569` | `-79272045.73355968` | Time limit; discrete layout unchanged |
| 3 | 420 s / 10 | 803 | `-63613612.4112569` | `-87100554.49559385` | Time limit; discrete layout unchanged |

Summaries are `experiments/radius2-summary.json`
and `experiments/radius3-summary.json`.
The script's `interpretation` text was hard-coded to radius 2;
`radius_on_60_presence_orientation_bits=3` is the correct parameter in the radius 3 file.
This textual defect does not change the numerical fields.

### Single-object and two-object neighborhoods

`experiments/object-neighborhoods/` contains 39 summaries using 30-second
limits and 4 threads: 15 single-object neighborhoods and 24 directed two-object exchanges.
Every run ended at status 8, collectively exploring 112,111 nodes in approximately
1,171.48 solver-seconds.
All 39 incumbent signatures match the strict start;
no new discrete layout required further strict validation.

### Exact objective-layer screening

`analysis/objective-layer-screen.json`
enumerates all `2^15=32,768` presence masks.
Because coordinate objective terms are nonnegative and slice costs are zero,
summing each selected object's minimum coefficient across its four orientations gives
a strict objective lower bound for that mask.
The screen proves that 21,258 masks cannot strictly improve the current strict point;
11,510 masks remain unexcluded.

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
  instances/polygonpack4-15/input/polygonpack4-15.mps.gz \
  instances/polygonpack4-15/solutions/polygonpack4-15-strict.sol \
  --tolerance 0

for revision in 1 2 3 4 5; do
  python common/exact_mps_solution_check.py \
    instances/polygonpack4-15/input/polygonpack4-15.mps.gz \
    instances/polygonpack4-15/input/polygonpack4-15-public-${revision}.sol.gz \
    --tolerance 0
done

python instances/polygonpack4-15/experiments/recover_geometry_xml.py \
  instances/polygonpack4-15/input/polygonpack4-15.mps.gz \
  instances/polygonpack4-15/analysis/reproduced-geometry-and-solution-audit.json \
  --solution instances/polygonpack4-15/solutions/polygonpack4-15-strict.sol \
  --active-limit 1e-8

python instances/polygonpack4-15/experiments/screen_object_subsets15.py \
  instances/polygonpack4-15/input/polygonpack4-15.mps.gz \
  -63613612.411253203798895776945039039679517786115253261679620248786239374280175909 \
  instances/polygonpack4-15/analysis/reproduced-objective-layer-screen.json

(cd instances/polygonpack4-15 && sha256sum -c SHA256SUMS)
```

The first command should report zero row, bound and integrality violations;
the revision loop reproduces the official-solution audit table.
Geometry-recovery and objective-screening commands create new replay outputs.
Do not overwrite archived files; compare the generated conclusion fields with the archived JSON.
When Windows PowerShell lacks `sha256sum`, use `Get-FileHash -Algorithm SHA256`
to check entries in `SHA256SUMS` individually.

## File inventory and exclusions

- `input/`: original MPS and five official solution revisions;
- `analysis/`: read-only Gurobi structure, exact geometry structure, five official audits, strict-point audit and mask screen;
- `solutions/`: final strict solution and second-checker log;
- `experiments/`: structure recovery, objective screening, COPT scripts and local-experiment summaries;
- `logs/`: Gurobi read log;
- `SHA256SUMS`: SHA-256 of every archived file except the checksum list itself.

The following older file was not archived:

```text
polygonpack4-15-rev5-polished-literal-audit.json
```

It came from an older parser without XML-solution support, which incorrectly treated a
nonempty XML solution as all zeros.
The earlier `*-polished-literal-audit-v2.json` used a `1e-5` safety margin and is also omitted.
The final evidence is the `margin1e8` strict solution and two zero-tolerance checks in this directory.
