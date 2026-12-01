# neos-3691541-lonja: exact subset structure and a strictly feasible solution

## Current conclusion

As of 2026-09-08, the [MIPLIB instance page](https://miplib.zib.de/instance_details_neos-3691541-lonja.html)
still marked this instance `open` and displayed the starred tolerance-based objective
`-0.00744145058*`.

The best zero-tolerance feasible solution obtained in this directory is:

```text
0.0918239856 = 57389991 / 625000000
```

The solution is `solutions/lonja-0.0918239856-strict.sol`.
The exact projection solver's internal Fraction replay, a second independent parser,
and the repository's common checker all confirm zero violations of the bounds of
10,300 variables, the integrality of 10,200 variables, and all 10,320 original MPS constraints.
The maximum exact row violation is zero. See
`analysis/cpsat-seed79-independent-validation.json`
and
`solutions/lonja-0.0918239856-strict.validation.log`.

This is a strictly feasible upper bound, but it is worse than the MIPLIB headline by
`0.09926543618`, so it **does not improve MIPLIB's numerical upper bound**.
This directory also provides no global optimality proof or strict global lower bound.

## Background and Gurobi structure inspection

MIPLIB classifies the instance as `neos-pseudoapplication-13` without a bibliography.
The study reconstructs the model directly from the original coefficients rather than
guessing its unknown application.

Gurobi 13.0.1 first loaded the original MPS read-only on `research host`, without calling
`presolve()` or `optimize()`. The records are
`analysis/gurobi-13.0.1-structure.json`
and `logs/gurobi-13.0.1-structure.log`.

| Property | Value |
|---|---:|
| Variables | 10,300 |
| Constraints | 10,320 |
| Nonzeros | 40,568 |
| Binary variables | 10,200 |
| Free continuous variables | 100 |
| Nonzero objective columns | 10,000 |
| Objective sense | Minimize |

The original MPS SHA-256 is
`25a0730056fd49caac2d95064aeebb7627e889ec9c1e25165eac94e59d6f5f5c`.
The MPS, DEC and official revision 2 are retained in `input/`.

## Exact model recovered from the coefficients

`analysis/exact-master-structure.json` records the complete block structure.
The model has 100 items and 100 groups:

- `10,000 = 100 × 100` binary assignment variables `x[i,j]`;
- each item is assigned to exactly one group, with `x[i,j] <= y[j]`;
- 100 group-activation variables `y[j]` satisfy `sum(y) <= 15` and 3 additional constraints on `y`;
- 100 free continuous variables `c[j]` are uniquely defined as weighted assignment sums and can therefore be eliminated exactly;
- 100 relaxation variables `z[j]` control upper and lower deviations of `c[j]` from the target, with `sum(z) <= 6`;
- only 15 groups have positive targets; the remaining 85 have zero targets.

At least 9 positive-target groups must therefore satisfy exact subset-sum equations.
This is not a 100×100 permutation model: a group can receive several items.
The exact subset audit in `analysis/exact-subset-audit.json` finds that
14 of the 15 positive targets are individually attainable; group 75 is not.

## Strict audit of the official solution

Official revision 2 has literal objective `-0.00744145058` and satisfies integrality
and variable bounds, but violates 73 original MPS rows exactly, with maximum violation
`9.3153731313792e-6`. The full records are
`analysis/official-2-strict-validation.json`
and `logs/official-2-common-checker.log`.

Exactly reconstructing only the 100 continuous variables still leaves 9 row violations,
with maximum `1747/125000000 = 0.000013976`; see
`analysis/official-2-singleton-exactify.json`.
The headline point therefore cannot be treated as a zero-tolerance feasible solution.

## Main experiments

### Bitset witnesses and catalogue master

Python integer bitsets solve exact subset-sum problems for the 100 item weights.
Several randomized item orders generated 1,288 witnesses covering the 14 attainable
positive-target groups. Set packing over these candidates found 10 pairwise disjoint witnesses.
The summary is `analysis/bitset-witness-catalogue-merged.json`;
individual shards are in `experiments/bitset-witnesses/`.

Selecting 9 exact groups and assigning the remaining items to 6 relaxed groups produced
the strict point `0.10642427138`. An objective master over 1,288 witnesses and
1,500 relaxed-assignment variables then reached CP-SAT `OPTIMAL` in 74.12 seconds,
yielding the strict point `0.1046509635`.
Here `OPTIMAL` applies **only to the finite witness catalogue master**, not globally to
the original MPS. See `experiments/catalogue-objective/result.json`.

### Full projected CP-SAT model

The defining equalities eliminate all 100 continuous variables exactly, and all decimal
coefficients are scaled to integers. The strict catalogue point supplies an explicit hint
for all 10,200 binary variables, including variables omitted as zero.
Each run used 600 seconds and 12 threads:

| seed | Status | Strict incumbent | Numerical projected bound | Conclusion |
|---:|---|---:|---:|---|
| 73 | `FEASIBLE` | `0.1036652288` | `-0.0179290875427` | Time limit; strictly verified |
| 79 | `FEASIBLE` | `0.0918239856` | `-0.0158844787159` | Time limit; strictly verified; current best |

Results and logs are in `experiments/cpsat-completehint-seed*/` and
`logs/cpsat-completehint-seed*/`; both intermediate solutions are also in `solutions/`.
These bounds are numerical solver outputs for the integer-scaled projection;
they were not converted to portable proof files.

### Unsuccessful experiments

- Full projected CP-SAT with a sparse official hint: 1,200 seconds, `UNKNOWN`, no incumbent;
- symmetry-reduced CP-SAT retaining only the 15 positive-target groups: 600 seconds, `UNKNOWN`, no incumbent;
- full-model COPT warm start from `0.1046509635`: 600 seconds, 5,366 nodes, no improvement,
  floating-point bound `-0.029989431010705035`;
- Hamming radius 40 over the 10,200 original binary variables: 600 seconds, 16,569 nodes,
  no improvement, restricted-neighborhood floating-point bound `0.044313566906055`.

The corresponding results are in
`experiments/cpsat-seed17-no-incumbent/`,
`experiments/positive15-no-incumbent/`,
`experiments/full-warm-copt8/` and
`experiments/hamming40-copt8/`.

## Evidence scope

- `0.0918239856` is a strictly feasible upper bound for the original MPS, not an improvement over the MIPLIB headline.
- CP-SAT `FEASIBLE` and COPT status 8 indicate time-limit termination, not optimality.
- Catalogue `OPTIMAL` closes only the generated finite 1,288-witness master.
- The Hamming bound applies only to its restricted neighborhood; the other solver bounds are also numerical.
- This directory contains no DRAT, VIPR or other portable global lower-bound/optimality certificate.
- The instance therefore remains `open` and must not be described as `optimal`.

## Reproduction

From the repository root, verify the final and official solutions:

```bash
python common/exact_mps_solution_check.py \
  instances/neos-3691541-lonja/input/neos-3691541-lonja.mps.gz \
  instances/neos-3691541-lonja/solutions/lonja-0.0918239856-strict.sol \
  --tolerance 0

python common/exact_mps_solution_check.py \
  instances/neos-3691541-lonja/input/neos-3691541-lonja.mps.gz \
  instances/neos-3691541-lonja/input/neos-3691541-lonja-official-2.sol.gz \
  --tolerance 0
```

With OR-Tools available, replay witness merging and the complete-hint search:

```bash
python instances/neos-3691541-lonja/experiments/merge_witness_catalogue.py \
  --glob 'instances/neos-3691541-lonja/experiments/bitset-witnesses/seed-*.json' \
  --audit instances/neos-3691541-lonja/analysis/exact-subset-audit.json \
  --output LOCAL_ARTIFACT/lonja-witness-merged.json --seconds 120 --workers 8

python instances/neos-3691541-lonja/experiments/solve_lonja_exact_cpsat_completehint.py \
  --model instances/neos-3691541-lonja/input/neos-3691541-lonja.mps.gz \
  --hint instances/neos-3691541-lonja/solutions/lonja-0.1046509635-catalogue-strict.sol \
  --complete-hint --output-dir LOCAL_ARTIFACT/lonja-seed79 \
  --time-limit 600 --threads 12 --seed 79
```

Check the hashes:

```bash
(cd instances/neos-3691541-lonja && sha256sum -c SHA256SUMS)
```

`SHA256SUMS` covers every archived file in this directory except the checksum list itself.
