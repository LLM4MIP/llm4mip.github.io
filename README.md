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
- [Solution downloads](https://llm4mip.github.io/instances/#catalogue) for 64 instances, including all 59 primal improvements. Select **Solution available** in the catalogue, then **Download solution** on a row or its detail page.
- `data/campaign-catalogue.json`: 217 current results and comparison decisions.
- `data/campaign-metrics.json`: current headline totals.
- `data/result-provenance.json`: source hashes and baseline definitions.
- `downloads/results-217.json`, `.csv`, `.tar.gz`: complete downloadable results.
- `skill/`: the separately frozen 20-instance skill comparison.
- `solver-replacement/`: workflow discussion and comparison evidence.

The solution files are separate from the result bundles. After decompression,
63 instances use SOL format. The exact solution for `nb10tb` uses JSON, with
variable names mapped to integer or fraction strings. The detail pages for
`neos-5151569-mologa` and `snp-10-052-052` also offer exact rational JSON.
For the 200- and 400-job FHNW pair A and pair B instances, **Download exact solution**
provides a separate decimal reconstruction alongside the archived SOL file.
The two genus downloads are the archived MIPLIB solutions at −23.
Read omitted variables in `genus-sym-g31-8` as zero.
The `solutions` entries in `instances/instances.json` give paths relative to
`instances/`, compressed sizes in bytes and SHA-256 hashes of the decompressed
files. The status of each instance indicates whether the study reported
optimality. For open instances the file contains the reported incumbent.

Per-instance bundles contain the current summary, result JSON, source research
record and license. The website hosts the same source files for direct access.
Each instance has an `EVIDENCE.md` file linking to its public research record
and any cited verification scripts. The website hosts the scripts under
`instances/references/`. The individual and aggregate downloads include
the same materials with local links for offline reading.

The evidence notes use the source records on this site. The 20 skill
study instances have individual Markdown records alongside the comparison
CSV. Seven instances have separate certificate or reproduction notes.
These supplements and the scripts come from research archive revision
`57d4f53b00fce852b80e1361ec138854cf753336`. Public copies omit machine-specific
details. Replaying an experiment may require separate model inputs, historical
artifacts, solver licenses and the original directory structure.

## Rebuild and validate

The checked-in HTML pages work without a Markdown service. To regenerate them
locally, install `markdown-it-py==4.0.0` in your Python environment. The build
reads the checked-in inputs and requires no solver or network access.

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
