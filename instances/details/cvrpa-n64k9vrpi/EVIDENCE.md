# cvrpa-n64k9vrpi verification and evidence

## Verification scope

Fukasawa et al. reported the nine-route optimum of 1,401 for Augerat’s `A-n64-k9` in 2003. The project mapped the known CVRPLIB routes to the original indicator MPS and verified a feasible objective of 1,401, improving the v36 value of 1,617. Demand and capacity require at least nine routes. The larger-fleet argument uses solver-backed checks for 10–16 routes and an exact rational certificate for 17–63 routes to exclude solutions cheaper than 1,401.

[Fukasawa et al., Table 2](https://www.producao.uff.br/conteudo/rpep/volume32003/relpesq_303_08.pdf#page=13)

## Script references

The links below locate scripts mentioned by the source record. Historical commands may require their original working directory, inputs, and dependencies.

| Reference | Verified location |
| --- | --- |
| `audit_compiled_mps_projection.py` | [`MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/audit_compiled_mps_projection.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/audit_compiled_mps_projection.py) (access required) |
| `audit_nonmerge_assumptions.py` | [`MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/audit_nonmerge_assumptions.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/audit_nonmerge_assumptions.py) (access required) |
| `audit_source_equivalence.py` | [`MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/audit_source_equivalence.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/audit_source_equivalence.py) (access required) |
| `check_degree_relaxation_dual.py` | [`MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/check_degree_relaxation_dual.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/check_degree_relaxation_dual.py) (access required) |
| `check_indicator_mps_solution.py` | [`MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/check_indicator_mps_solution.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/check_indicator_mps_solution.py) (access required) |
| `copt_route_lift.py` | [`MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/copt_route_lift.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpa-n64k9vrpi/experiments/copt_route_lift.py) (access required) |
| `gurobi_customer_edge_nonmerge_k10.py` | [`MIPLIB2017/instances/cvrpa-n64k9vrpi/logs/executed-scripts/gurobi_customer_edge_nonmerge_k10.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpa-n64k9vrpi/logs/executed-scripts/gurobi_customer_edge_nonmerge_k10.py) (access required) |

## Research record

[Pinned instance record](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpa-n64k9vrpi/README.md) (access required).
