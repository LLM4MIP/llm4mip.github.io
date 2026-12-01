# LLM4MIP — How Much Can LLMs Help Solve MIPs?

[Open the research website](https://llm4mip.github.io/).

The complete study covers 217 open MIPLIB instances and reports 52 resolved
instances: 49 optimal, 2 infeasible and 1 unbounded. It records 59 primal-bound
improvements against MIPLIB v36 and 136 dual-bound improvements against the
historical COPT 10-hour baseline. Result snapshot: 6 October 2026.

These categories overlap. Per-instance summaries retain the numerical,
tolerance and source-model qualifications associated with each conclusion.
The results are descriptive comparisons against fixed baselines; they are not
an equal-budget causal comparison or a live MIPLIB leaderboard.

## Website and data

- `index.html`: overview and interactive result charts.
- `instances/`: searchable complete catalogue and current per-instance result bundles.
- `data/campaign-catalogue.json`: 217 current results and comparison decisions.
- `data/campaign-metrics.json`: current headline totals.
- `data/result-provenance.json`: source hashes and baseline definitions.
- `downloads/results-217.json`, `.csv`, `.tar.gz`: complete downloadable results.
- `skill/`: the separately frozen 20-instance skill comparison.
- `solver-replacement/`: workflow discussion and comparison evidence.

Per-instance bundles contain the current summary, result JSON, source research
record and license. The website hosts the same source files for direct access.
Where available, `EVIDENCE.md` in the same instance folder gives prior-work
attribution, verification scope, or links to the referenced research scripts.
The per-instance bundle and the aggregate download include these notes. Links
to the research archive require permission to access that repository.
Published source records may differ from the original experiment files.
Snapshot manifests identify the source revision and published checksums.

## Rebuild and validate

No solver or network access is required to rebuild from the checked-in inputs:

```sh
python scripts/build_site_data.py
python scripts/validate_results.py
python scripts/check_public_content.py
```

The 20-instance experiment has its own source manifest and acceptance criteria.
Updating the full-study catalogue does not change that experiment's results.

Public reports and download bundles omit identifying model configurations and
compute-environment details. Current source manifests describe the sanitized
public copies; original experiment hashes remain historical references.

GitHub Pages publishes the `main` branch root at https://llm4mip.github.io/.
