# cvrpp-n16k8vrpi verification and evidence

## Verification scope

Uchoa et al. list the fixed-eight-route optimum of 450 for Augerat’s `P-n16-k8`. MIPLIB v36 already listed a feasible value of 450. The project mapped the original MPS to the routing model and verified the bound with exact dynamic programming over all 15 candidate counts of nonempty routes. Counts 1–7 are infeasible, eight routes attain 450, and the minimum cost for each count from 9 to 15 exceeds 450.

[Uchoa et al. (2017), Table 6](https://optimization-online.org/wp-content/uploads/2014/10/4597.pdf#page=10)

## Script references

These scripts accompany the research record. Running them may require the original directory structure, model inputs and dependencies.

| Script | Public copy |
| --- | --- |
| `cvrpp_n16k8_exact_dp.py` | [View code](https://llm4mip.github.io/instances/references/cvrpp-n16k8vrpi/cvrpp_n16k8_exact_dp.py) |

## Research record

[Instance research record](source.md)
