# `rmine13`: strict repair, an exact closure bound and historical experiments

Research date: 2026-09-08.

Official MIPLIB page: <https://miplib.zib.de/instance_details_rmine13.html>

Official MPS: [Download `rmine13.mps.gz`](https://miplib.zib.de/WebData/instances/rmine13.mps.gz)

## Current conclusion

The global optimum of `rmine13` remains **open**. The primal searches, finite cut screens
and restricted-neighborhood certificates in this directory do not prove original-model
optimality. The evidence is separated by type:

| bound | value | evidence status |
|---|---:|---|
| strict feasible UB | `-3495.3706609999999806509` | Round each variable of the public tolerance-based solution and replay the original MPS exactly with finite decimals |
| strongest recorded numerical LB | `-3496.99083` | COPT 10-hour numerical dual bound; no portable proof trace |
| portable exact global LB | `-3504.689959073912780` | Rational Lagrangian maximum-closure certificate with a feasible integer max-flow and equal-capacity cut |

For this minimization problem, the independently checkable strict interval is therefore

```text
-3504.689959073912780 <= OPT <= -3495.3706609999999806509.
```

Its width is `9.3192980739127993491`, or `0.266618%` of the absolute strict UB.
The stronger COPT numerical bound gives a gap of
`1.6201690000000193491` (`0.046352%`) relative to the strict UB,
but does not replace the portable exact certificate.

The earlier exact LB
`-3508.946737452 = -877236684363 / 250000000` remains as a replayable historical result.
The current certificate's `-3504.689959073912780` is larger and hence stronger for
minimization, and supersedes it as the canonical portable exact LB.
Neither matches the strict UB; neither proves optimality.

## Background and model structure

`rmine13` is a MineLib open-pit production-scheduling instance; see the
[MineLib paper](https://doi.org/10.1007/s10479-012-1258-3).
The original model has 23,980 integer variables in `[0,1]`, 197,155 rows and
485,784 nonzeros, representing 2,197 (`13^3`) blocks over 13 periods.

| row family | count | meaning |
|---|---:|---|
| spatial precedence `gprec` | 175,346 | Three-dimensional slope/spatial precedence |
| temporal precedence `tprec` | 21,783 | Cumulative time chain for the same block |
| capacity `tcap` | 26 | Two resource-capacity constraints per period |

Removing the 26 capacity rows leaves 197,129 binary precedence rows with RHS 0
and coefficients `+1/-1`. Fixing capacity multipliers therefore yields a
maximum-closure/minimum-cut subproblem.

The original MPS SHA-256 is
`b99d1c9a31d724fade70872d02518e48b1ca60880b21206872303a0d147e4b95`.
The current structure inventory is `artifacts/structure.json`;
the earlier structure read is retained in
`analysis/gurobi-13.0.1-structure.json`.

## Strict primal evidence

MIPLIB solution ID 2 has objective `-3495.3706624382535` but is not exactly integral:
3 variables differ from integers by up to approximately `5.8576e-6`,
and two precedence rows each violate their constraint by `5e-9`.
The original public solution and literal audit are
`input/rmine13-public.sol.gz` and
`logs/public-solution-exact.log`.

Rounding each variable worsens the objective by only `0.0000014382534443491`
and yields strict UB `-3495.3706609999999806509`.
The canonical solution is `solutions/rmine13-strict-rounded.sol`;
the independent Decimal-60 audit is
`artifacts/strict-ub-exact-audit.json`:

```text
exact row violations             0 / 197155
exact bound violations           0
exact integrality violations     0
```

The earlier origin/main strict candidate,
`solutions/rmine13-public-rounded-strict.sol`,
and its audit,
`logs/public-rounded-strict-exact.log`,
are retained to preserve the original experiment entry points and hash provenance.

## Current portable exact lower bound

The 26 rationalized capacity multipliers are in
`artifacts/exact-lb-lambda.json`. The integer max-flow,
equal-capacity cut and complete rational witness are in
`artifacts/exact-lb-cert.json.gz`, with SHA-256
`cdcb5882d1ee03817746325465a7ca473576cff06f5b21aa7f84aef0ba33290b`.

Independent replay returns `verified=true`, with scaled flow and cut both equal to
`1231971994479658124406100329`, and gives

```text
-876172489768478194996176911 / 250000000000000000000000
  = -3504.689959073912780.
```

The saved output is `artifacts/exact-lb-verification.json`.
The verifier neither calls Gurobi/COPT nor recomputes max-flow.
It checks the model SHA, nonnegative multipliers, network capacities,
flow capacities and conservation, `flow=cut` and the final rational bound.

## Current structural negative results

These results exclude only their stated candidate sets or neighborhoods;
they do not imply global optimality:

- The finite `K=80` pair-conflict screen added no cut;
- a 600-second triple-cover screen over periods 0--8 checked 881,568 triples,
  of which 866,619 had root-LP sum greater than 2, without finding an exact minimal triple cover;
- nonlocal one-for-one exchange scanned 1,454,216 pairs and three-period cycles scanned 33,628 cases,
  without a strict improvement satisfying precedence and both resources;
- the 4,800-column, 18,434-row multi-cone restricted master explored 2,616,228 nodes
  in 480.108 seconds without an incumbent; this does not prove the complete master infeasible;
- 12 single-boundary subproblems each used all 193--277 generated columns for that boundary
  and excluded strict improvement at the root, but do not cover combinations across boundaries.

Details and machine-readable records are
`reports/structured-search.md`,
`artifacts/multi-cone/`,
`artifacts/triple-cover-screen-result.json` and
`artifacts/triple-cover-screen-validation.json`.

## Earlier origin/main experiments

All entry points below remain available for calibration and reproduction,
but their older lower bounds have been superseded by the 10-hour numerical bound
and the new exact certificate above.

### Short full-model runs

| Run | Time limit | Status | incumbent | numerical bound | nodes |
|---|---:|---|---:|---:|---:|
| Coordinated cold start without a start | 600 s | TIME_LIMIT | `-3475.085457` | `-3502.2642471768054` | 544 |
| Strict-candidate warm start | 600 s | TIME_LIMIT | `-3495.3706610000013` | `-3503.6206933022077` | 1 |

Warm-start results and logs are in `experiments/full-rounded-start/`.
The original cold-start directory is not included in this archive.
Both rows are numerical and weaker than the current COPT 10-hour bound.

### Consecutive three-period and five-period windows

Three-period windows fix extraction decisions outside the window.
COPT numerically closed 9 of 11 windows; `[1,3]` and `[2,4]` reached the
90-second limit. No strict incumbent improved.
The `result.json`, `solver.log` and output solutions are retained under
`experiments/` in directories named `extraction-window-*`.

Window `[10,12]` displayed `-3495.3706614869925`,
but its raw output had 23 nonintegral values and a tiny capacity residual.
Rounding returned the strict UB, so the apparent gain of approximately `4.87e-7`
was a tolerance effect:

- `solutions/rmine13-window10-12-raw-copt.sol`
- `logs/window10-12-raw-copt-exact.log`
- `solutions/rmine13-window10-12-rounded.sol`
- `logs/window10-12-rounded-exact.log`

The four five-period windows `[0,4]`, `[3,7]`, `[6,10]`, `[8,12]`
also timed out without changing the incumbent.
Complete records are in `experiments/extraction-window5-*`.

### Superseded early closure certificate

The best floating-point result of the earlier 300-call closure-oracle search was
`-3508.929020352369`, recorded in `analysis/lagrangian-search.json`.
The older large-integer replay certificate
`analysis/lagrangian-exact-replay.json`
gives:

```text
integer max-flow = recomputed cut    2302599098935
integer selected weight             -2016583787452
closure violations                  0
old exact lower bound               -877236684363 / 250000000
                                    = -3508.946737452
```

This remains a valid strict global bound, but is strictly weaker than
`-3504.689959073912780`.

### Solver environment and license correction

Earlier formal optimization mainly used COPT 8.0.4 on research host.
An older statement that research host had a size-limited Gurobi license was incorrect.
On 2026-09-08, research host was verified to have a **full Gurobi 13.0.1 license**
capable of reading and optimizing this model size.
The archive preserves the COPT runs that actually occurred;
solver selection cannot be attributed to a Gurobi license size limit.

## Reproduction

From `instances/rmine13/`, check hashes of the old archive and current key files:

```sh
sha256sum -c SHA256SUMS
sha256sum -c input/SHA256SUMS
```

Recheck the current strict UB:

```sh
python scripts/exact_decimal_audit.py \
  --mps input/rmine13.mps.gz \
  --solution solutions/rmine13-strict-rounded.sol \
  --out LOCAL_ARTIFACT/rmine13-strict-ub-audit.json
```

Replay the current portable exact LB:

```sh
python scripts/exact_lagrangian_certificate.py verify \
  input/rmine13.mps.gz \
  artifacts/exact-lb-cert.json.gz
```

Rebuild the new certificate from the retained multipliers:

```sh
python scripts/exact_lagrangian_certificate.py make \
  input/rmine13.mps.gz \
  artifacts/exact-lb-lambda.json \
  LOCAL_ARTIFACT/rmine13-exact-lb-cert.json.gz
```

Replay the older closure certificate:

```sh
python scripts/rmine_lagrangian_exact_replay.py \
  --mps input/rmine13.mps.gz \
  --search-result analysis/lagrangian-search.json \
  --out replay.json \
  --multiplier-places 6 \
  --weight-places 9
```

The older replay should return `exact_bound_decimal = -3508.946737452` and
`flow_cut_equality_verified = true`.
The earlier exact checker, COPT search and window-experiment entry points remain
under `scripts/` and `experiments/`; they do not change the conclusion
that optimality remains unproved.
