# graph40-40-1rand verification and evidence

## Verification scope

Bergner, Lübbecke, and Witt reported solving their `40-40` and `40-80` random-graph cut-packing instances to optimality in 2016. The original edge lists used in their experiments were unavailable to us, so we could not verify an edge-by-edge match with the graphs encoded in the MIPLIB MPS files.

MIPLIB v36 listed feasible objectives of −9 and −7. The project reconstructed the graphs directly from the original MPS files and checked the known packings of 9 and 7 edge-disjoint cuts. It independently established optimality for those MPS inputs by replaying SAT/LRAT certificates that rule out packings of 10 and 8 cuts, respectively.

[Bergner et al. (2016), Section 4.1](https://www.or.rwth-aachen.de/files/research/publications/jea2016-cutpacking.pdf#page=11)

## Script references

These scripts accompany the research record. Running them may require the original directory structure, model inputs and dependencies.

| Script | Public copy |
| --- | --- |
| `verify_graph40_40_optimality.py` | [View code](https://llm4mip.github.io/instances/references/graph40-40-1rand/verify_graph40_40_optimality.py) |

## Research record

[Instance research record](source.md)
