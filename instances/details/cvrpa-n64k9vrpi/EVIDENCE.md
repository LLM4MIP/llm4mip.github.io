# cvrpa-n64k9vrpi verification and evidence

## Verification scope

Fukasawa et al. reported the nine-route optimum of 1,401 for Augerat’s `A-n64-k9` in 2003. The project mapped the known CVRPLIB routes to the original indicator MPS and verified a feasible objective of 1,401, improving the v36 value of 1,617. Demand and capacity require at least nine routes. The larger-fleet argument uses solver-backed checks for 10–16 routes and an exact rational certificate for 17–63 routes to exclude solutions cheaper than 1,401.

[Fukasawa et al., Table 2](https://www.producao.uff.br/conteudo/rpep/volume32003/relpesq_303_08.pdf#page=13)

## Script references

These scripts accompany the research record. Running them may require the original directory structure, model inputs and dependencies.

| Script | Public copy |
| --- | --- |
| `audit_compiled_mps_projection.py` | [View code](https://llm4mip.github.io/instances/references/cvrpa-n64k9vrpi/audit_compiled_mps_projection.py) |
| `audit_nonmerge_assumptions.py` | [View code](https://llm4mip.github.io/instances/references/cvrpa-n64k9vrpi/audit_nonmerge_assumptions.py) |
| `audit_source_equivalence.py` | [View code](https://llm4mip.github.io/instances/references/cvrpa-n64k9vrpi/audit_source_equivalence.py) |
| `check_degree_relaxation_dual.py` | [View code](https://llm4mip.github.io/instances/references/cvrpa-n64k9vrpi/check_degree_relaxation_dual.py) |
| `check_indicator_mps_solution.py` | [View code](https://llm4mip.github.io/instances/references/cvrpa-n64k9vrpi/check_indicator_mps_solution.py) |
| `copt_route_lift.py` | [View code](https://llm4mip.github.io/instances/references/cvrpa-n64k9vrpi/copt_route_lift.py) |
| `gurobi_customer_edge_nonmerge_k10.py` | [View code](https://llm4mip.github.io/instances/references/cvrpa-n64k9vrpi/gurobi_customer_edge_nonmerge_k10.py) |

## Research record

[Instance research record](source.md)
