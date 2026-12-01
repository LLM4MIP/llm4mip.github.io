# cvrpb-n45k5vrpi verification and evidence

## Verification scope

Uchoa et al. list the fixed-five-route optimum of 751 for Augerat’s `B-n45-k5`. The project translated the known CVRPLIB routes to the original MPS and verified a feasible objective of 751, improving the v36 value of 775. Demand and capacity require at least five routes. An archived solver run excluded solutions costing 750 or less with 6–44 routes. A later check reached its time limit on that cutoff.

[Uchoa et al. (2017), Table 5](https://optimization-online.org/wp-content/uploads/2014/10/4597.pdf#page=9)

## Script references

The links below locate scripts mentioned by the source record. Historical commands may require their original working directory, inputs, and dependencies.

| Reference | Verified location |
| --- | --- |
| `audit_compiled_mps_projection.py` | [`MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/audit_compiled_mps_projection.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/audit_compiled_mps_projection.py) (access required) |
| `audit_source_equivalence.py` | [`MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/audit_source_equivalence.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/audit_source_equivalence.py) (access required) |
| `check_indicator_mps_solution.py` | [`MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/check_indicator_mps_solution.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/check_indicator_mps_solution.py) (access required) |
| `copt_route_lift.py` | [`MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/copt_route_lift.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/copt_route_lift.py) (access required) |
| `prove_standard_cvrp.py` | [`MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/prove_standard_cvrp.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/prove_standard_cvrp.py) (access required) |
| `prove_standard_cvrp_route_interval.py` | [`MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/prove_standard_cvrp_route_interval.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpb-n45k5vrpi/experiments/prove_standard_cvrp_route_interval.py) (access required) |

The following line numbers refer to the original source revision. These mentions have filename matches awaiting confirmation:

- Line 189: `prove_standard_cvrp.py`

## Research record

[Pinned instance record](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpb-n45k5vrpi/README.md) (access required).
