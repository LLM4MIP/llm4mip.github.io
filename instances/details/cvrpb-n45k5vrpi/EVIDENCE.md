# cvrpb-n45k5vrpi verification and evidence

## Verification scope

Uchoa et al. list the fixed-five-route optimum of 751 for Augerat’s `B-n45-k5`. The project mapped the published CVRPLIB routes to the original MPS and verified a feasible objective of 751, improving the v36 value of 775. Demand and capacity require at least five routes. An archived solver run excluded solutions costing 750 or less with 6–44 routes. A later check reached its time limit on that cutoff.

[Uchoa et al. (2017), Table 5](https://optimization-online.org/wp-content/uploads/2014/10/4597.pdf#page=9)

## Script references

These scripts accompany the research record. Running them may require the original directory structure, model inputs and dependencies.

| Script | Public copy |
| --- | --- |
| `audit_compiled_mps_projection.py` | [View code](https://llm4mip.github.io/instances/references/cvrpb-n45k5vrpi/audit_compiled_mps_projection.py) |
| `audit_source_equivalence.py` | [View code](https://llm4mip.github.io/instances/references/cvrpb-n45k5vrpi/audit_source_equivalence.py) |
| `check_indicator_mps_solution.py` | [View code](https://llm4mip.github.io/instances/references/cvrpb-n45k5vrpi/check_indicator_mps_solution.py) |
| `copt_route_lift.py` | [View code](https://llm4mip.github.io/instances/references/cvrpb-n45k5vrpi/copt_route_lift.py) |
| `prove_standard_cvrp.py` | [View code](https://llm4mip.github.io/instances/references/cvrpb-n45k5vrpi/prove_standard_cvrp.py) |
| `prove_standard_cvrp_route_interval.py` | [View code](https://llm4mip.github.io/instances/references/cvrpb-n45k5vrpi/prove_standard_cvrp_route_interval.py) |

The following line numbers refer to the original source revision. These mentions have filename matches awaiting confirmation:

- Line 189: `prove_standard_cvrp.py`

## Research record

[Instance research record](source.md)
