# supportcase22

This instance belongs to the [20-instance skill study](https://llm4mip.github.io/skill/), separate from the original 112-instance set. We selected the best primal and dual bounds across runs after the experiments.

| Measure | Result |
| --- | --- |
| Primal bound | 110.0 |
| Dual bound | 6.4 |
| Status | Open |

The historical runs accepted a numerical witness. The study did not revalidate every witness under a common tolerance.

The DEC master generated violated rows from the original model. We independently audited a subset of the rows, used the exact 1/5 objective lattice and the exact alias/support quotient, and searched restricted neighborhoods.

[Per-instance comparison](https://llm4mip.github.io/data/research-evidence/per_instance_comparison.csv) · [Bound selection and exclusions](https://llm4mip.github.io/data/skill-study/source/skills-research/comparisons/skill_portfolio_gap_comparison.csv) · [Instance summary](summary.md)
