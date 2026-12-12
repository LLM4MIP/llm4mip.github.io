# shipsched

This instance belongs to the [20-instance skill study](https://llm4mip.github.io/skill/), separate from the original 112-instance set. We selected the best primal and dual bounds across runs after the experiments.

| Measure | Result |
| --- | --- |
| Primal bound | 111919.8337342348 |
| Dual bound | 85777.6824670317 |
| Status | Open |

The historical runs accepted a numerical witness. The study did not revalidate every witness under a common tolerance.

Methods included precedence-pattern recourse, paper-motivated scheduling neighborhoods, independently verified directed-cycle inequalities, and matched global branch-and-cut controls.

Formulation and neighborhood background: Lübbecke, Lübbecke and Möhring, [*Ship Traffic Optimization for the Kiel Canal*](https://doi.org/10.1287/opre.2018.1814). We used this paper for the scheduling interpretation. The bounds come from our runs.

[Per-instance comparison](https://llm4mip.github.io/data/research-evidence/per_instance_comparison.csv) · [Bound selection and exclusions](https://llm4mip.github.io/data/skill-study/source/skills-research/comparisons/skill_portfolio_gap_comparison.csv) · [Instance summary](summary.md)
