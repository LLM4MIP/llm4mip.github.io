# `fhnw-schedule-pair`: results, logs and optimality lessons

Date: 2026-09-08

## 1. Final conclusions

MIPLIB has 5 instances whose names begin with `fhnw-schedule-pair`, but
`paira200/pairb200` and `paira400/pairb400` are respectively two formulations
of the same data, so they represent only 3 independent scheduling data sets.

| Instance | MIPLIB baseline | Proof-log closure value | Selected jobs | Improvement or qualification | Proof route |
|---|---:|---:|---:|---:|---|
| `fhnw-schedule-paira100` | -15.113122668236674 | -15.113116512593402 | 23 | The lower official value comes from a nonintegral tolerance-feasible point; no numerical primal improvement counted | Full Pair-A + conflict/energy cuts |
| `fhnw-schedule-paira200` | -19.2298568218154 | -19.369961204645204 | 30 | 0.140104382829804 | Full Pair-A + conflict/energy cuts |
| `fhnw-schedule-pairb200` | -19.240943842597080 | -19.369961204645204 | 30 | Approximately 0.129017362048126 | Strengthened Pair-B; separate independent suffix master |
| `fhnw-schedule-paira400` | -35.54680465280395 | -36.27696674236886 | 60 | 0.73016208956491 | Pair-A safe suffix master + original-MPS witness |
| `fhnw-schedule-pairb400` | -35.4584 | -36.27696674236886 | 60 | Gain of 0.81856068774059 over the value recomputed from public variables | Pair-B safe suffix master + original-MPS witness |

Recomputing the strict Pair-B200 witness with original-MPS objective coefficients using Decimal gives
`-19.3699612046452058100`; the common primal/dual closure displayed in the Gurobi proof log
is `-19.369961204645204`. The difference comes from the last displayed floating-point digits; all final Decimal
witness digits must not be interpreted as having an exact rational proof. The existing machine-readable summary uses the IEEE double
display value and reports improvement `0.129017362048127`; the difference is only approximately `1e-15` in the last digits.

Summary:

- By MIPLIB entry, 5/5 have a `solver-verified global optimum`, and 4/5 have
  primal values better than the official headline;
- By underlying data, the 100,200,400 sets all close, with primal improvements for 200 and 400;

- The repository currently studies 82 instances with 31 global conclusions (29 optimal + 2
  infeasible); this family contributes 5 of those optimal instances;
- `paira100` first repairs the official nonintegral tolerance point and then proves optimality; it is not a numerical
  primal improvement;
- At this audit, MIPLIB still marked these 5 entries as `open`; the project conclusions do not
  automatically change official status.

## 2. Why the original model is difficult

This is optional-job scheduling on a single non-overlapping resource with release times and deadlines.
The objective depends only on job selection, but the official formulation uses many binary variables to describe
pairwise job order:

| Instance | Original variables | Original constraints | eligible / forced-zero |
|---|---:|---:|---:|
| `paira100` | 5,150 | 10,000 | 73 / 27 |
| `paira200` | 20,300 | 40,000 | 146 / 54 |
| `pairb200` | 40,200 | 99,554 | 146 / 54 |
| `paira400` | 80,600 | 160,000 | 304 / 96 |
| `pairb400` | 160,400 | 399,096 | 304 / 96 |

These pairwise ordering constraints use big-M. In the linear relaxation, ordering variables may be fractional, making many jobs
appear able to overlap and weakening the dual bound severely. Two control logs show that the difficulty is
not finding a good feasible solution, but proving that no better one exists:

| Original-model control | Loaded primal | Dual after time limit | gap | Time / nodes |
|---|---:|---:|---:|---:|
| Original Pair-A200 | -19.369961204645204 | -53.63840367317024 | 176.9154% | 120 seconds / 1 node |
| Original Pair-B200 | -19.369961204645204 | -52.84948950967261 | 172.8425% | 600 seconds / 30 nodes |

Merely extending Gurobi runtime or searching for more incumbents therefore does not address the main bottleneck. Scheduling
structure must be reflected directly in the selection variables to strengthen the lower bound substantially.

## 3. Successful structural constraints

### 3.1 Recover the actual time windows

Recover the following for each job from the official MPS:

```text
r_i = lower bound of the start variable
p_i = processing time in the pairwise non-overlap rows
u_i = latest start time when selected
d_i = u_i + p_i = latest completion time
```

The final equality is essential to validity. `u_i` is a latest start, not a completion
deadline.

### 3.2 Deterministic job conflicts

If jobs `i,j` cannot satisfy their windows in either order `i -> j` or `j -> i`,
every original feasible solution satisfies:

```text
z_i + z_j <= 1.
```

This constraint acts directly on selection variables carrying objective coefficients, bypassing the weakly relaxed pair-order
variables.

### 3.3 Interval energy constraints

The minimum processing of job `i` that must occur in interval `[a,b]` is:

```text
e_i(a,b) = max(0, p_i - max(0,a-r_i) - max(0,d_i-b)).
```

Single-machine capacity gives the globally valid inequality:

```text
sum_i e_i(a,b) z_i <= b-a.
```

For size 100/200, first enumerate candidate intervals from release/deadline endpoints, then use LP violation
to select the strongest cuts. The actual proof model relaxes the RHS outward by `1e-11` to prevent floating-point rounding
from accidentally tightening a valid inequality.

### 3.4 Common-deadline release-suffix master

In the 200/400 data, eligible-job completion deadlines cluster near 1 but are not exactly equal because of MPS
decimal reconstruction differences. Choose a common upper bound no smaller than any reconstructed deadline,
`D_safe`. For every release threshold `t`, all selected jobs satisfying `r_i >= t`
can be processed only inside `[t,D_safe]`, so necessarily:

```text
sum_{i:r_i>=t} p_i z_i <= D_safe-t.
```

Retaining only the original objective, forced-zero rows and these necessary capacity conditions gives a master with only 200 or 400
selection variables. It relaxes the original problem, so for minimization of negative profit:

```text
master optimum <= original optimum <= strict feasible witness objective.
```

When the master lower bound equals the witness objective after substitution into the official MPS, the bounds
meet and establish global optimality of the original problem.

In an ideal single-machine model with exactly equal deadlines, suffix rows have a stronger interpretation: after sorting selected
jobs by nondecreasing release time, final completion is the maximum of several "release time + suffix
processing" quantities. For these instances, after relaxing the common bound outward to `D_safe`, the suffix master is used
only as a necessary-condition relaxation, not an exact description of original-model feasibility. Nevertheless, that relaxation is
strong enough to match the strictly feasible original-MPS witness. This explains why the 400-job original model
can be compressed from hundreds of thousands of variables to 400 variables and still complete the proof.

## 4. Key run logs

Every run below reached `primal = dual` and `gap = 0`. Independent reruns changed seeds,
threads or solver parameters and reread the frozen proof model.

| Instance / route | Threads / Seed | Strengthened size | Root LP | Nodes | Runtime |
|---|---|---:|---:|---:|---:|
| Pair-A100, conflict + energy initial run | 2 / default | 12,488 rows, 5,150 columns | -15.24312 | 1 | 0.835 s |
| Pair-A100, frozen-model rerun | 1 / 73 | Same as above | -15.24312 | 8 | 3.141 s |
| Pair-A200, conflict + energy initial run | 2 / 23 | 42,208 rows, 20,300 columns | -19.43346 | 1 | 10.521 s |
| Pair-A200, frozen-model rerun | 1 / 71 | Same as above | -19.43346 | 1,232 | 47.725 s |
| Pair-B200, conflict + energy initial run | 2 / default | 105,422 rows, 40,200 columns | -19.43346 | 1 | 5.23 s |
| Pair-B200, frozen-model rerun | 1 / 17 | Same as above | -19.43346 | 1 | 2.81 s |
| Pair-B200, safe suffix master | 1 / 41 | 200 rows, 200 columns | -19.55912 | 9 | 0.018 s |
| Pair-A400, safe suffix master | 2 / 29 | 400 rows, 400 columns | -36.43210 | 61 | 0.130 s |
| Pair-A400, frozen-master rerun | 1 / 73 | Same as above | -36.43210 | 35 | 0.154 s |
| Pair-B400, safe suffix master | 1 / 101 | 400 rows, 400 columns | -36.43210 | 45 | 0.112 s |
| Pair-B400, frozen-master rerun | 2 / 149 | Same as above | -36.43210 | 36 | 0.112 s |

Key observations by size:

- Pair-A100: 73 eligible jobs; after adding 196 conflict and 2,292 energy
  cuts, the root gap is approximately 0.86%, requiring only 1--8 nodes;
- Pair-A200: 146 eligible jobs; after adding 708 nonredundant conflicts and
  1,500 energy cuts, the root gap is approximately 0.33%, and the initial run closes at the root;
- Pair-B200: the strengthened original model uses 4,368 conflicts and 1,500 energy cuts,
  with a completely independent 200-binary suffix-master route;
- Pair-A/B400: rather than closing the original big-M models with 80,600/160,400 variables,
  use 96 fixed-zero and 304 suffix rows to form a 400-binary master.

## 5. Why these instances reached optimality

### 5.1 The difficulty is the formulation, not the selection-level combinatorial size

Most original variables express pairwise ordering, with count `O(n^2)`; the objective actually depends
only on `n` job-selection variables. Recovering the application semantics lets the proof model constrain `z` directly, greatly reducing
the spurious freedom in the big-M relaxation.

### 5.2 Cuts remove many fractional overlaps at once

A pair row describes only two jobs, whereas an energy or suffix inequality
constrains an entire job set. Many partially selected, overlapping LP solutions are cut off together,
bringing the Pair-A/B200 root bound close to optimality from its very weak original level.

### 5.3 Clustered deadlines make a low-dimensional projection strong

For size 400, eligible-job deadlines cluster near 1 and are relaxed outward to
`D_safe`. Sorting by release time constructs an original-model feasible schedule from this round's master selection,
while release-suffix capacity gives a sufficiently strong lower bound. The proof model therefore does not need
hundreds of thousands of ordering variables.

### 5.4 Primal and lower-bound roles are kept separate

Finding a better schedule gives only an upper bound; proving the master optimum gives only a lower
bound. The final conclusion follows from their equality:

```text
LB = -36.27696674236886
UB = -36.27696674236886
```

This also explains why original Pair-B200, even with the true optimum loaded, cannot declare optimality after 600 seconds:
it has the correct UB but an insufficiently strong LB.

### 5.5 A/B formulations provide a natural independent cross-check

Pair A and Pair B have substantially different variable and constraint layouts but share the underlying 200/400 data.
The same selected set can reconstruct a complete schedule in the other formulation and satisfy every original
row, reducing the risk of a systematic mapping error or a single faulty script.

## 6. Original-MPS validation results

| Instance | Official rows checked | Maximum row violation | Bound violation | Integrality violation |
|---|---:|---:|---:|---:|
| Pair-A100 | 10,000 | 6.66e-15 | 0 | 0 |
| Pair-A200 | 40,000 | 2.842e-14 | 0 | 0 |
| Pair-B200 | 99,554 | 4.22e-15 | 0 | 0 |
| Pair-A400 | 160,000 | 3.406e-14 | 0 | 0 |
| Pair-B400 | 399,096 | 3.0e-16 | 0 | 0 |

All instances have no original-row violation at `1e-9`. The 400-job selection of 60 jobs, sorted by release
time, finishes at approximately `0.9993391698567`, strictly before the common deadline.

## 7. Correcting the old 400-job proof

The early 750 energetic cuts used an incorrect definition:

```text
Incorrect: d_i = UB(start_i)
Correct: d_i = UB(start_i) + p_i
```

The error artificially shortens time windows and can exclude genuinely feasible original solutions. Job set `{108,335}`
is an explicit counterexample: strictly feasible in the official Pair-A/Pair-B MPS, yet violating the old constraint
`energy_lp_44` by `1.720700413117e-4`. All dual bounds, gap=0 results
and `OPTIMAL` labels from the old proof model are therefore retracted.

The old value `-36.276622209826776` independently passes the original-MPS audit, so it remains only a historical
primal and cannot support a lower bound. The final proof of `-36.27696674236886` is completely independent
of those 750 cuts.

Further, final-digit deadline differences in the MPS prevent treating the common deadline as exactly 1:

- Pair-A400 uses `D_safe = 1.000000000001057`;
- Pair-B400 uses `D_safe = 1.000000000001`.

Safety margins must relax the relaxation. Historical `D=1` tests remain only as invalidated
numerical records and are not premises of the final proof.

## 8. Reusable research workflow

1. Read the MPS with Gurobi, but analyze variable groups, constraint templates and objective support before starting a long
   optimization run.
2. Recover application parameters such as release, processing time, latest start and forced-zero
   from constraint coefficients and cross-check sibling formulations.
3. Separate primal and dual work: heuristics or sibling models generate candidates; structural cuts/masters
   provide the lower bound.
4. Prioritize projection constraints acting directly on objective variables, such as conflicts, interval capacity, prefix/
   suffix capacity and total-resource inequalities.
5. If common deadlines, shared capacity or network structure exist, try a compact relaxation rather than
   forcing closure of the large original model itself.
6. Independently recompute support, coefficients, sense and RHS for every new inequality; use outward safety margins for critical floating-point
   constants.
7. Freeze the proof model and rerun independently with changed seed, threads and parameters; the final witness must be substituted into
   the unmodified official MPS.
8. Actively seek counterexamples to cuts. If a cut is invalid, treat the primal it finds separately from the
   bound it produces; a log displaying gap 0 does not justify retaining an optimal conclusion.

## 9. Proof grade

The precise statement is:

> Structural recovery, globally valid capacity inequalities, Gurobi zero-gap optimization, independent parameter reruns and
> full-row substitution into the official original MPS give all 5 formulations a reproducible
> solver-verified global optimum.

These are not DRAT/LRAT or fully rational formal certificates. The strict primal is independently checked in the original
MPS, but the lower bound still relies on Gurobi floating-point branch-and-cut for the frozen strengthened model or 0-1 master.


## 10. Original logs and evidence entry points

- Pair-A100: `Initial-run log` (source path: `instances/fhnw-schedule-paira100/experiments/energy-proof.log`),
  `Independent-rerun log` (source path: `instances/fhnw-schedule-paira100/experiments/proof-independent.log`),
  `Semantic audit` (source path: `instances/fhnw-schedule-paira100/artifacts/proof-semantic-audit.json`)
- Pair-A200: `Initial-run log` (source path: `instances/fhnw-schedule-paira200/experiments/paira-energy-proof.log`),
  `Independent-rerun log` (source path: `instances/fhnw-schedule-paira200/experiments/independent-proof-rerun.log`),
  `Original-model control` (source path: `instances/fhnw-schedule-paira200/experiments/original-baseline.log`)
- Pair-B200: `Strengthened-model initial run` (source path: `instances/fhnw-schedule-pairb200/experiments/energy-cuts-proof.log`),
  `Strengthened-model independent rerun` (source path: `instances/fhnw-schedule-pairb200/experiments/proof-model-independent-run.log`),
  `Original-model 600-second control` (source path: `instances/fhnw-schedule-pairb200/experiments/baseline-with-new-incumbent-600s.log`),
  `suffix master log` (source path: `instances/fhnw-schedule-pairb200/artifacts/common-deadline-master/common-deadline-master.log`)
- Pair-A400: `Master initial run` (source path: `instances/fhnw-schedule-paira400/experiments/paira400-safe-suffix-master-first.log`),
  `Independent rerun` (source path: `instances/fhnw-schedule-paira400/experiments/paira400-safe-suffix-master-rerun.log`),
  `Old-cut counterexample` (source path: `instances/fhnw-schedule-paira400/artifacts/invalid-old-cut-counterexample.json`)
- Pair-B400: `Master initial run` (source path: `instances/fhnw-schedule-pairb400/experiments/common-deadline-master-safe.log`),
  `Independent rerun` (source path: `instances/fhnw-schedule-pairb400/experiments/common-deadline-master-safe-rerun.log`),
  `Old-proof rejection notice` (source path: `instances/fhnw-schedule-pairb400/reports/REJECTED-PROOF-NOTICE.md`)
- Complete family research report: `fhnw-schedule-pair-family-2026-09-08.zh.md`
