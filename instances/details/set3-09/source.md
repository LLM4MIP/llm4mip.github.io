# set3-09: multilevel lot sizing, strict reconstruction and neighborhood experiments

Research date: 2026-09-08.

Official MIPLIB page: <https://miplib.zib.de/instance_details_set3-09.html>

## Conclusion

This study neither improved MIPLIB's known tolerance-feasible objective nor proved optimality.

- MIPLIB ID3 has objective `176497.15242401615` and is feasible at normal MIP tolerances,
  but direct Decimal replay finds 163 nonzero residuals, up to `1.42985145e-11`.
- Fixing the official 1,424-bit setup pattern and exactly reconstructing the continuous variables yields
  Decimal-zero objective `176497.15242568319286826271237029052439100`.
- Item group `1--6` produced a degenerate setup pattern at Hamming distance 2.
  Its strictly reconstructed objective, `176497.15242568249996140149385244688396511988701605000`,
  is this study's best Decimal-zero candidate, but remains approximately `1.66635e-6` worse than MIPLIB ID3.
- Full-model runs, period windows, BOM groups, Hamming local branching and sibling-pattern transfer
  found no new solution improving MIPLIB.

Solver objective differences of approximately `1e-6` must be assessed using both the
1,424-bit integer signature and a Decimal audit of the original MPS.
Floating-point reoptimization is not treated as a strict improvement,
and neighborhood closure is not treated as a global optimality proof.

## Background and structure

This instance belongs to the Akartunali--Miller multilevel big-bucket lot-sizing family,
with backlogging, bill-of-materials dependencies and joint family setups.
Background sources are:

- [MIPLIB set3-09 page](https://miplib.zib.de/instance_details_set3-09.html)
- [Akartunali--Miller lower-bound paper](https://optimization-online.org/2007/05/1668/)
- [Paper PDF](https://optimization-online.org/wp-content/uploads/2007/05/1668.pdf)
- [Earlier heuristic paper PDF](https://optimization-online.org/wp-content/uploads/2006/10/1482.pdf)

Gurobi 13.0.1 performed a read-only audit of the original MPS on research host,
without invoking optimization. See `analysis/gurobi-13.0.1-structure.json`.

| Item | Value |
| --- | ---: |
| Total variables | 4,019 |
| binary setup | 1,424 |
| continuous | 2,595 |
| Linear constraints | 3,747 |
| Nonzeros | 13,747 |
| items | 78 |
| periods | 16 |

The variable names give the complete partition:

- production `x`: 1,248 = 78 × 16;
- inventory `s`: 1,248;
- item setup `y`: 1,248;
- joint-family setup `w`: 176 = 11 × 16;
- finished-product backlog `b`: 96 = 6 × 16;
- `cost`, `costinv`, `costb`: 3.

Constraints comprise 1,248 BOM/inventory balances, 1,248 production--setup links,
576 rows `y <= w`, 96 capacity rows (6 resource groups × 16 periods)
and 3 cost identities. The natural BOM/item groups are
`1--6`, `7--12`, `13--18`, `19--30`, `31--54`, `55--78`.

## Official solution and strict reconstruction

The official ID3 solution is `input/set3-09-public.sol.gz`.
`logs/public-solution-exact.log` reports:

```text
objective                         176497.15242401615
exact nonzero row residuals       163 / 3747
maximum residual                  1.42985145e-11
bound violations                  0
integrality violations            0
```

The original MPS has the valid RHS-vector name `*RHS*`.
An MPS comment requires `*` in the first column.
Skipping every line whose first token starts with `*` would incorrectly replace the RHS by 0.
The reproduction commands use `scripts/fixed_rhs_exact_wrapper.py` to correct this parser detail.

Strict reconstruction proceeds as follows:

1. Fix and round the official 1,424 setup binaries;
2. contract upstream production by finite-decimal gradients along the triangular BOM order;
3. propagate inventory/backlog exactly through the 16 period balances;
4. recompute the three cost auxiliaries exactly;
5. audit the original MPS at tolerance 0.

The strict solution for the official pattern is
`solutions/set3-09-strict-official-pattern.sol`:

```text
objective                         176497.15242568319286826271237029052439100
exact row violations             0 / 3747
exact bound violations           0
exact integrality violations     0
SHA256                            df1a05b7b14f297c8346aa92df23f3fdc9d2639f3761a975160867d96824ac27
```

The reconstruction report and independent audit are
`analysis/strict-reconstruction.json` and
`logs/strict-official-pattern-exact.log`.

## Solver experiments

Formal solves used COPT 8.0.4 on research host.
The Gurobi 13.0.1 license on research host was described as size-limited at this stage:
it could read and analyze the model but could not optimize this instance size.

### Full model

| Run | Time limit | Status | incumbent | numerical bound | nodes |
| --- | ---: | --- | ---: | ---: | ---: |
| Coordinated cold start without a start | 600 s | TIME_LIMIT | `415953.5421` | `100003.1907` | 23,453 |
| Official ID3 start | 600 s | TIME_LIMIT | `176497.15242401595` | `96465.19511549911` | 3,262 |
| Decimal-zero start | 600 s | TIME_LIMIT | `176497.15242401432` | `95928.04286978129` | 3,582 |

The latter two runs are archived in `experiments/full-official-start` and
`experiments/full-strict-start`.
The first row summarizes a coordinated run from the same study;
its original run directory is absent from this instance archive.
These floating-point incumbents preserve the setup signature,
so last-digit differences do not establish a new solution.

### Consecutive four-period windows

COPT numerically closed all windows `[1,4]`, `[3,6]`, `[5,8]`, `[7,10]`,
`[9,12]`, `[11,14]`, `[13,16]` in approximately 6.2--29.9 seconds.
All seven outputs retain the official setup signature, with no strict objective improvement.
Complete results are in `experiments/period-window-*`.

### BOM/item groups

| Free items | Status | Solver objective | Hamming distance from official signature |
| --- | --- | ---: | ---: |
| `1--6` | Numerically locally optimal | `176497.15242401572` | 2 |
| `7--12` | Numerically locally optimal | `176497.15242401612` | 0 |
| `13--18` | Numerically locally optimal | `176497.15242401604` | 4 |
| `19--30` | Numerically locally optimal | `176497.15242401604` | 8 |
| `31--54` | 120 s TIME_LIMIT | `176497.1524240095` | 0 |
| `55--78` | Numerically locally optimal | `176497.15242401604` | 0 |

The apparently best floating-point objective for `31--54` still comes from
continuous-variable reoptimization of the same integer pattern within tolerance.
All original results are in `experiments/item-group-*`.

### Hamming local branching

| Radius | Status | Time | Setup pattern | Conclusion |
| ---: | --- | ---: | --- | --- |
| 5 | COPT Numerically locally optimal | 130.7 s | Official signature | No improvement |
| 15 | TIME_LIMIT | 240 s | Official signature | No improvement |
| 40 | TIME_LIMIT | 240 s | Official signature | No improvement |
| 100 | TIME_LIMIT | 240 s | Official signature | No improvement |

The radius 5 result closes only a neighborhood in the current numerical model.
It is neither a portable proof nor a global proof for the original MIP.
See `experiments/lb-r*`.

### Sibling-pattern transfer

Fixing or warm-starting with setup patterns from `set3-10`, `set3-16` and
`set3-20` on `set3-09` gave substantially worse objectives:

| Pattern source | Fixed-pattern objective | Best objective from a 180 s warm-start search |
| --- | ---: | ---: |
| set3-10 | `178276.65493374655` | `178276.65493374612` |
| set3-16 | `196095.5079224431` | `196095.50792244283` |
| set3-20 | `194987.9730363245` | `189649.07909143745` |

Sibling input solutions are in `input`; run evidence is in `experiments/sibling*`.

## Integer signatures and exactifying distinct patterns

The official pattern's 1,424-bit signature has SHA256:

```text
3f836016368c554d0af1d0cc988756ab91c72fa9058c6e39e397ea0812445216
```

It covers the official/strict full starts, seven period windows, four local-branching
outputs and item groups `7--12`, `31--54`, `55--78`.
Objective differences near `1e-6` among these outputs therefore do not improve
the integer assignment. See `analysis/pattern-comparison.json`.

Every genuinely distinct pattern was exactified separately and passed the original MPS
check at tolerance 0:

| Source pattern | Hamming distance | Decimal-zero objective | solution SHA256 |
| --- | ---: | ---: | --- |
| item `1--6` | 2 | `176497.15242568249996140149385244688396511988701605000` | `f2b6dc7b8ae238d7bdf29bc9f856fc935ec7e277bb892f0e813d43006caea0c9` |
| item `13--18` | 4 | `176497.15242568344943845549562497735873075` | `9eb1110be9d6a487556d5e806b8aa3ff3c0eb633641ab1f1e7ec63e98c57fa5d` |
| item `19--30` | 8 | `176497.15242568344943845549562497735873075` | `4844655316ac23105aa88bf1bc674a5bf1ba4b60f8646f006520da6ae79fe74a` |
| sibling10 fixed | 44 | `178276.6549354508895314841973938144357950` | `f3a955711cc628678642f61020bcec94151436040022b52cbe01fdd612f01a89` |
| sibling16 fixed | 127 | `196095.50792401337005126464600578471897125` | `2e573533bad261f8167d4ef4add3b1fc4de8b35fd59452548d875badc113c0f3` |
| sibling20 fixed | 283 | `194987.9730379513897137943030283800542600` | `76d7408e7e360b72d44ae0059401f4d292c51dc54047b2139716da513aee47b9` |
| sibling20 start | 333 | `189649.0790931343978391824269366201746865846409577400` | `1bbccc92ca6441af4627629e070abe41161e62055eb84bb46287ebf3f3af45b4` |

Solutions are in `solutions`, reconstruction reports in `analysis/exactified-patterns`,
and row-by-row audits in `logs/exactified-patterns`.
The raw `sibling20 start` output retained approximately `2.2e-12` production when `y=0`;
strict reconstruction first sets that production to 0 and then propagates all balances.

## Reproduction

Check input and key-evidence hashes:

```sh
sha256sum -c SHA256SUMS
```

Recheck the strict official-pattern solution:

```sh
python scripts/fixed_rhs_exact_wrapper.py \
  scripts/exact_mps_solution_check.py \
  input/set3-09.mps.gz \
  solutions/set3-09-strict-official-pattern.sol \
  --tolerance 0
```

Reconstruct this study's best Decimal-zero candidate from the solver point for item group `1--6`:

```sh
python scripts/set3_exactify.py \
  --mps input/set3-09.mps.gz \
  --source experiments/item-group-1_6/incumbent.sol \
  --out reproduced-item-group-1_6.sol \
  --report reproduced-item-group-1_6.json \
  --alphas 0.99999999999999

python scripts/fixed_rhs_exact_wrapper.py \
  scripts/exact_mps_solution_check.py \
  input/set3-09.mps.gz \
  reproduced-item-group-1_6.sol \
  --tolerance 0
```

The expected objective is `176497.15242568249996140149385244688396511988701605000`,
with 0 violations of rows, bounds and integrality.
