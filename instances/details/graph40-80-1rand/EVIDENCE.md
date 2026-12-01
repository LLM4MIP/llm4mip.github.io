# graph40-80-1rand verification and evidence

## Verification scope

Bergner, Lübbecke, and Witt reported solving their `40-40` and `40-80` random-graph cut-packing instances to optimality in 2016. The original edge lists used in their experiments were unavailable to us, so we could not verify an edge-by-edge match with the graphs encoded in the MIPLIB MPS files.

MIPLIB v36 listed feasible objectives of −9 and −7. The project reconstructed the graphs directly from the original MPS files and checked the known packings of 9 and 7 edge-disjoint cuts. It independently established optimality for those MPS inputs by replaying SAT/LRAT certificates that rule out packings of 10 and 8 cuts, respectively.

[Bergner et al. (2016), Section 4.1](https://www.or.rwth-aachen.de/files/research/publications/jea2016-cutpacking.pdf#page=11)

## Script references

The links below locate scripts mentioned by the source record. Historical commands may require their original working directory, inputs, and dependencies.

| Reference | Verified location |
| --- | --- |
| `verify_graph_certificate.py` | [`MIPLIB2017/studies/ten-instance-2026-09-06/hour-pass/verify_graph_certificate.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/studies/ten-instance-2026-09-06/hour-pass/verify_graph_certificate.py) (access required) |

## Research record

[Pinned instance record](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/graph40-80-1rand/README.md) (access required).
