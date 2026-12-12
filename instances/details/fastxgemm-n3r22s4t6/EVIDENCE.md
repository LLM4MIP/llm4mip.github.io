# fastxgemm-n3r22s4t6 verification and evidence

## Verification scope

Ballard, Ikenmeyer, Landsberg, and Ryder published the rank-23 construction used here. The project adapted it to obtain and verify improved v36 incumbents for `fastxgemm-n3r21s3t6` and `fastxgemm-n3r22s4t6`. The feasible value of 153 for `fastxgemm-n3r23s5t6` comes from checking a transcription of the published construction. The project also verified global lower bounds of 93, 90, and 90, respectively. All three instances retain a primal–dual gap.

[Ballard et al., Appendix B](https://arxiv.org/abs/1801.00843v1)

## Script references

These scripts accompany the research record. Running them may require the original directory structure, model inputs and dependencies.

| Script | Public copy |
| --- | --- |
| `build_and_probe_lb90.py` | [View code](https://llm4mip.github.io/instances/references/fastxgemm-n3r22s4t6/build_and_probe_lb90.py) |
| `probe_exact_k30.py` | [View code](https://llm4mip.github.io/instances/references/fastxgemm-n3r22s4t6/probe_exact_k30.py) |
| `verify_lb90_combinatorics.py` | [View code](https://llm4mip.github.io/instances/references/fastxgemm-n3r22s4t6/verify_lb90_combinatorics.py) |

## Research record

[Instance research record](source.md)
