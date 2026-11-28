# n3705: fresh primal and dual research

Rank 13; completed 2026-10-04. All objectives are minimized. **Open: global optimality not proved.**

| Strict verified baseline | Final primal | Global dual | Relative gap |
|---:|---:|---:|---:|
| 1212657 | 1208356 | 1129725 | 6.507271036% |

Joint fixed-charge transportation neighborhoods improve the primal by 4301. Complete integer star pricing gives an exact Lagrangian bound 1129724.250837; the proved integer-optimum property strengthens it to 1129725.

## Evidence and scope

Final original-model solution (`solutions/best.sol.gz`) · Original validation (`solutions/validation.json`) · Result and qualifications (`reports/result-20261004.json`) · Full dual summary (`reports/dual-summary.json`).

The publication manifest (`artifacts/publication-manifest.json`) identifies every retained byte stream, original campaign-relative path, duplicate alias and omitted regenerable model/cache. The evidence archive contains complete retained solver logs and actual parameters, primal searches, dual certificates, source audits and independent checks, including failed or interrupted trials. Source archives fill gaps in local handoffs; current campaign-local summaries take precedence. Shared frozen source code is in the study package (`../../studies/primal-dual10-r11-r20-20261004/shared`). No prior local research was used for this campaign; older repository examples were read afterward only to match this publication format.

Each primal/dual role had a 150-minute all-inclusive cap and at most 8 physical cores including helpers; each pair of instances used at most 32. COPT 8.0.4 ran on research host, with local Gurobi 13.0.3 comparisons. Formal COPT MIPs used RelGap=AbsGap=0 and FeasTol=IntTol=1e-9. Actual per-run parameters and CPU allocations remain in the logs/manifests. Exact closure permits early termination. No compiled Lean proof is claimed.

## Reproduce

```bash
python3 MIPLIB2017/studies/primal-dual10-r11-r20-20261004/replay.py verify --instance n3705
python3 MIPLIB2017/studies/primal-dual10-r11-r20-20261004/replay.py materialize --instance n3705 --root /large-disk/replay-n3705 --download-source
```

The first command verifies stored archive hashes, every decompressed retained member, aliases and the selected original solution hash without a solver. The second reconstructs original campaign-relative paths and downloads the hash-matched source. Read the reproduction guide (`../../studies/primal-dual10-r11-r20-20261004/REPRODUCE.md`) before running frozen checkers: historical host paths, CPU IDs and deadlines are not live execution settings. Large derived models and omitted caches must be regenerated from retained source builders when a particular export audit needs them.

Mathematical proof and review entry points:

- `reports/proofs/independent_proof_review.txt`
- `reports/proofs/README_dual.txt`
- `reports/proofs/n37_threshold_proof.txt`

