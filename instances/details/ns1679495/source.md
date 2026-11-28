# ns1679495: fresh primal and dual research

Rank 18; completed 2026-10-04. All objectives are minimized. **Open: global optimality not proved.**

| Strict verified baseline | Final primal | Global dual | Relative gap |
|---:|---:|---:|---:|
| 2642035.19871373 | 2642035.19871373 | 2626815.66620823 | 0.576053359% |

The original uncapacitated commodity-flow structure permits a 487-arc shortest-path reduction. Exact station pricing and 4163 independently checked conditional exclusions preserve an optimum. The strongest numerical dual is 2626815.66620823; a separate exact certificate gives 2612880.60890689.

The numerical bound 2626815.66620823 and independently exact bound 2612880.60890689 are distinct evidence grades. Domain fixings preserve an optimum, not all worse original feasible points. The invalid unary_projection_v2 export is explicitly excluded.

## Evidence and scope

Final original-model solution (`solutions/best.sol.gz`) · Original validation (`solutions/validation.json`) · Result and qualifications (`reports/result-20261004.json`) · Full dual summary (`reports/dual-summary.json`).

The publication manifest (`artifacts/publication-manifest.json`) identifies every retained byte stream, original campaign-relative path, duplicate alias and omitted regenerable model/cache. The evidence archive contains complete retained solver logs and actual parameters, primal searches, dual certificates, source audits and independent checks, including failed or interrupted trials. Source archives fill gaps in local handoffs; current campaign-local summaries take precedence. Shared frozen source code is in the study package (`../../studies/primal-dual10-r11-r20-20261004/shared`). No prior local research was used for this campaign; older repository examples were read afterward only to match this publication format.

Each primal/dual role had a 150-minute all-inclusive cap and at most 8 physical cores including helpers; each pair of instances used at most 32. COPT 8.0.4 ran on research host, with local Gurobi 13.0.3 comparisons. Formal COPT MIPs used RelGap=AbsGap=0 and FeasTol=IntTol=1e-9. Actual per-run parameters and CPU allocations remain in the logs/manifests. Exact closure permits early termination. No compiled Lean proof is claimed.

## Reproduce

```bash
python3 MIPLIB2017/studies/primal-dual10-r11-r20-20261004/replay.py verify --instance ns1679495
python3 MIPLIB2017/studies/primal-dual10-r11-r20-20261004/replay.py materialize --instance ns1679495 --root /large-disk/replay-ns1679495 --download-source
```

The first command verifies stored archive hashes, every decompressed retained member, aliases and the selected original solution hash without a solver. The second reconstructs original campaign-relative paths and downloads the hash-matched source. Read the reproduction guide (`../../studies/primal-dual10-r11-r20-20261004/REPRODUCE.md`) before running frozen checkers: historical host paths, CPU IDs and deadlines are not live execution settings. Large derived models and omitted caches must be regenerated from retained source builders when a particular export audit needs them.

Mathematical proof and review entry points:

- `reports/proofs/PROOF_AND_REPLAY.txt`

