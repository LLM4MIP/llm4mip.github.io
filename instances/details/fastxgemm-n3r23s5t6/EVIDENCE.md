# fastxgemm-n3r23s5t6 verification and evidence

## Verification scope

Ballard, Ikenmeyer, Landsberg, and Ryder published the rank-23 construction used here. The project adapted it to obtain and verify improved v36 incumbents for `fastxgemm-n3r21s3t6` and `fastxgemm-n3r22s4t6`. The feasible value of 153 for `fastxgemm-n3r23s5t6` comes from checking a transcription of the published construction. The project also verified global lower bounds of 93, 90, and 90, respectively. All three instances retain a primal–dual gap.

[Ballard et al., Appendix B](https://arxiv.org/abs/1801.00843v1)

## Script references

The links below locate scripts mentioned by the source record. Historical commands may require their original working directory, inputs, and dependencies.

| Reference | Verified location |
| --- | --- |
| `build_and_probe_lb90.py` | [`MIPLIB2017/instances/fastxgemm-n3r23s5t6/scripts/build_and_probe_lb90.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/fastxgemm-n3r23s5t6/scripts/build_and_probe_lb90.py) (access required) |
| `truncation_conjugation_orbit.py` | [`MIPLIB2017/instances/fastxgemm-n3r23s5t6/scripts/truncation_conjugation_orbit.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/fastxgemm-n3r23s5t6/scripts/truncation_conjugation_orbit.py) (access required) |
| `verify_lb90_combinatorics.py` | [`MIPLIB2017/instances/fastxgemm-n3r23s5t6/scripts/verify_lb90_combinatorics.py`](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/fastxgemm-n3r23s5t6/scripts/verify_lb90_combinatorics.py) (access required) |

The following line numbers refer to the original source revision. These mentions have filename matches awaiting confirmation:

- Line 86: `compare_cyclic_cores.py`

## Research record

[Pinned instance record](https://github.com/Huangyc98/MIPLIB_openproblem/blob/57d4f53b00fce852b80e1361ec138854cf753336/MIPLIB2017/instances/fastxgemm-n3r23s5t6/README.md) (access required).
