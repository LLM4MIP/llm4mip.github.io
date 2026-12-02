# neos-5266653-tugela: vehicle-block reoptimization and a new strict upper bound

## Current conclusion

As of 2026-09-08, the [MIPLIB instance page](https://miplib.zib.de/instance_details_neos-5266653-tugela.html)
still marked this instance `open` and displayed the starred tolerance-based objective
`65505.2005752763*`.

This directory obtained a new solution that is **feasible at zero tolerance on the original MPS**:

```text
65257.573990387 = 65257573990387 / 1000000000
```

It improves the page headline by `247.6265848893`. The final solution is
`solutions/tugela-65257.573990387-strict.sol`.
The exact difference-constraint repair report and the second Fraction-based parse are
`analysis/triple-3-11-12-exact-repair.json`
and
`analysis/triple-3-11-12-independent-validation.json`:
all bounds on 23,310 variables, all 22,662 integer domains and all 23,458 constraints
have zero violations; the maximum exact row violation is zero.
The common repository checker's additional replay is in
`solutions/tugela-65257.573990387-strict.validation.log`.

This establishes a strictly feasible upper bound, not optimality. The final full-model
COPT run found no further improvement within 600 seconds and reported floating-point
`best_bound=33589.17979976425`. That numerical bound has no portable exact proof replay
here and cannot justify calling the instance `optimal`.

## Background and structure

MIPLIB describes the instance only as “seem to be VRP” and credits Gurobi 9.0 for the
page's solution; it gives no bibliography. The study therefore uses the original
coefficient-level model structure without guessing an unknown application.

Gurobi 13.0.1 first read the original model **read-only** on `research host`,
without calling `presolve()` or `optimize()`. See
`analysis/gurobi-13.0.1-structure.json`
and `logs/gurobi-13.0.1-structure.log`.

| Property | Value |
|---|---:|
| Variables | 23,310 |
| Constraints | 23,458 |
| Nonzeros | 171,534 |
| Binary/integer variables | 22,662 |
| Continuous variables | 648 |
| Nonzero objective columns | 22,644 |
| Objective sense | Minimize |

The DEC file and column-by-column coefficient analysis recover 18 identical vehicle blocks.
Each contains exactly 1,295 variables: 1,259 binaries and 36 continuous potential variables.
Row templates encode path flow, unique customer assignment, capacity and precedence,
consistent with the VRP interpretation. Only blocks 3, 10, 11, 12 are nonempty in the
strict seed; their costs and active columns are in
`analysis/vehicle-block-profile.json`.

The original input is `input/neos-5266653-tugela.mps.gz`,
with SHA-256
`f363a7804415c5bc60952b4a2c8ee73e47d41d21ab9122e6e4595cb521ef9ec7`.
The DEC file and MIPLIB official revision 3 are also in `input/`.

## Zero-tolerance audit of the official solution

Official revision 3 has literal objective
`65505.200575276310617654960302300` but is not feasible at zero tolerance:

| Item | Result |
|---|---:|
| Exact row violations | 227 |
| Integrality violations | 23 |
| Bound violations | 1 |
| Maximum violation | `8.5960924212e-7` |

The complete audit is in
`analysis/official-3-strict-validation.json`
and `logs/official-3-common-checker.log`.
This explains the headline's asterisk. The new solution is compared numerically with
that headline, while the new vector itself has passed strict validation.

## Search process

### 1. Rounding the official pattern and exactly repairing the potentials

First round and fix all binaries in the official point, then let COPT recompute the
continuous part. Express the 648 continuous potential variables as a difference-logic
system and construct feasible rational potentials with Bellman–Ford. This gives the
first strict seed,
`solutions/tugela-65505.241756227-strict.sol`,
with objective `65505.241756227`. Repair and independent replay records are
`analysis/rounded-official-strict-repair.json`
and
`analysis/rounded-official-independent-validation.json`.

A full-model COPT warm start from that seed used 1,200 seconds and 12 threads
without improvement, reporting floating-point bound
`33980.59039023698`; see
`experiments/warm-from-65505/result.json`.

### 2. Two-vehicle and three-vehicle block LNS

For each of the six pairs among the four nonempty blocks, release the corresponding
binaries while leaving every continuous potential variable free; fix the other binaries.
Status 1 indicates numerical closure only of the corresponding **restricted COPT subproblem**.

| Released blocks | Final time limit | COPT Status | incumbent | bound | Conclusion |
|---|---:|---:|---:|---:|---|
| 3,10 | 120s | 1 | `65505.241756227` | Same as incumbent | No improvement; restricted subproblem closed |
| 3,11 | 120s | 1 | `65505.241756227` | Same as incumbent | No improvement; restricted subproblem closed |
| 3,12 | 300s retry | 1 | `65505.241756227` | Same as incumbent | No improvement; restricted subproblem closed |
| 10,12 | 120s | 1 | `65505.241756227` | Same as incumbent | No improvement; restricted subproblem closed |
| 10,11 | 300s retry | 8 | `65505.241756227` | `63986.42577094592` | Time limit; no improvement |
| 11,12 | 300s retry | 8 | `65505.241756227` | `54811.28698719349` | Time limit; no improvement |

All results and logs are in `experiments/block-lns/`
and `logs/block-lns/`.

Next release blocks 3, 11, 12 together. A 600-second, 8-thread run found the numerical
candidate `65257.573990387` but ended at status 8, with local floating-point bound
`59149.21891422553`. Exactly rebuilding difference potentials for its binary pattern
and independently replaying every row with Fraction arithmetic produced the current
strict solution. The three-block run did not close, so neighborhood optimality is not claimed.

### 3. Full-model check from the new strict point

A further full-model COPT run from `65257.573990387` used 600 seconds and 8 threads,
explored 2,189 nodes, found no new incumbent and ended at status 8 with floating-point
bound `33589.17979976425`. See
`experiments/warm-from-65257/result.json`
and `logs/warm-from-65257/`.

## Evidence scope

- `65257.573990387` is a strictly feasible upper bound on the original decimal MPS.
- The full-model COPT `best_bound` is numerical, not a strict lower-bound certificate supplied here.
- Pair/triple bounds apply only to neighborhoods with the other vehicle blocks fixed, not globally.
- Status 8 indicates a time limit, not optimality, infeasibility or neighborhood closure.
- The four status 1 pairs are also solver-backed restricted closures, without portable proof files.
- There is no global optimality proof; the instance remains `open`.

## Reproduction

Run zero-tolerance checks from the repository root:

```bash
python common/exact_mps_solution_check.py \
  instances/neos-5266653-tugela/input/neos-5266653-tugela.mps.gz \
  instances/neos-5266653-tugela/solutions/tugela-65257.573990387-strict.sol \
  --tolerance 0

python common/exact_mps_solution_check.py \
  instances/neos-5266653-tugela/input/neos-5266653-tugela.mps.gz \
  instances/neos-5266653-tugela/input/neos-5266653-tugela-official-3.sol.gz \
  --tolerance 0
```

Replaying the restricted three-vehicle search requires COPT 8:

```bash
python instances/neos-5266653-tugela/experiments/copt_interleaved_block_lns.py \
  --model instances/neos-5266653-tugela/input/neos-5266653-tugela.mps.gz \
  --solution instances/neos-5266653-tugela/solutions/tugela-65505.241756227-strict.sol \
  --blocks 3,11,12 --output-dir LOCAL_ARTIFACT/tugela-triple-3-11-12 \
  --time-limit 600 --threads 8
```

Check the archive hashes:

```bash
(cd instances/neos-5266653-tugela && sha256sum -c SHA256SUMS)
```

`SHA256SUMS` covers every archived file in this directory except the checksum list itself.
