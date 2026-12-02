# cvrpp-n16k8vrpi verification and evidence

## Verification scope

Uchoa et al. list the fixed-eight-route optimum of 450 for Augerat’s `P-n16-k8`. MIPLIB v36 already listed a feasible value of 450. The project mapped the original MPS to the routing model and verified the bound with exact dynamic programming over all 15 candidate counts of nonempty routes. Counts 1–7 are infeasible, eight routes attain 450, and the minimum cost for each count from 9 to 15 exceeds 450.

[Uchoa et al. (2017), Table 6](https://optimization-online.org/wp-content/uploads/2014/10/4597.pdf#page=10)

## Script references

The links below locate scripts mentioned by the source record. Historical commands may require their original working directory, inputs, and dependencies.

| Reference | Verified location |
| --- | --- |
| `cvrpp_n16k8_exact_dp.py` | [`MIPLIB2017/instances/cvrpp-n16k8vrpi/scripts/cvrpp_n16k8_exact_dp.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpp-n16k8vrpi/scripts/cvrpp_n16k8_exact_dp.py) (access required) |

## Research record

[Pinned instance record](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/cvrpp-n16k8vrpi/README.md) (access required).
