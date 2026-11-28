# neos-4358725-tagus: fresh primal and dual research

Rank 12; completed 2026-10-04. All objectives are minimized. **Exact optimum of the hashed source model.**

| Strict verified baseline | Final primal | Global dual | Relative gap |
|---:|---:|---:|---:|
| Unavailable | 32225.700099 | 32225.700099 | 0.000000000% |

An exact rational source audit and service/procurement/inventory dynamic program give the matching lower bound 32225.700099. The official headline conflicts with this hashed model; its explanation remains unresolved.

**Unresolved public-record discrepancy:** the official headline 4206.140099965 has no downloaded witness and conflicts with the optimum proved for the above source hash. No improvement over that headline is claimed and no cause is established.

## Evidence and scope

Final original-model solution (`solutions/best.sol.gz`) · Original validation (`solutions/validation.json`) · Result and qualifications (`reports/result-20261004.json`) · Full dual summary (`reports/dual-summary.json`).

The publication manifest (`artifacts/publication-manifest.json`) identifies every retained byte stream, original campaign-relative path, duplicate alias and omitted regenerable model/cache. The evidence archive contains complete retained solver logs and actual parameters, primal searches, dual certificates, source audits and independent checks, including failed or interrupted trials. Source archives fill gaps in local handoffs; current campaign-local summaries take precedence. Shared frozen source code is in the study package (`../../studies/primal-dual10-r11-r20-20261004/shared`). No prior local research was used for this campaign; older repository examples were read afterward only to match this publication format.

Each primal/dual role had a 150-minute all-inclusive cap and at most 8 physical cores including helpers; each pair of instances used at most 32. COPT 8.0.4 ran on research host, with local Gurobi 13.0.3 comparisons. Formal COPT MIPs used RelGap=AbsGap=0 and FeasTol=IntTol=1e-9. Actual per-run parameters and CPU allocations remain in the logs/manifests. Exact closure permits early termination. No compiled Lean proof is claimed.

## Reproduce

```bash
python3 MIPLIB2017/studies/primal-dual10-r11-r20-20261004/replay.py verify --instance neos-4358725-tagus
python3 MIPLIB2017/studies/primal-dual10-r11-r20-20261004/replay.py materialize --instance neos-4358725-tagus --root /large-disk/replay-neos-4358725-tagus --download-source
```

The first command verifies stored archive hashes, every decompressed retained member, aliases and the selected original solution hash without a solver. The second reconstructs original campaign-relative paths and downloads the hash-matched source. Read the reproduction guide (`../../studies/primal-dual10-r11-r20-20261004/REPRODUCE.md`) before running frozen checkers: historical host paths, CPU IDs and deadlines are not live execution settings. Large derived models and omitted caches must be regenerated from retained source builders when a particular export audit needs them.

Mathematical proof and review entry points:

- `reports/proofs/proof.txt`
- `reports/proofs/review.txt`

