# neos-3695882-vesdre

The final strictly feasible primal objective is **518.5**, and the independently replayable exact global lower bound is **517.4**. The remaining relative gap is **0.212150433%**. Optimality is not established, and this campaign did not improve the strictly repaired public starting point.

The official best-reported value, approximately 518.0526087, comes from a vector that fails the requested 1e-9 integrality tolerance. Rounded route choices with continuous repair give 518.5. Our selected integer-tenths time reconstruction satisfies every original decimal coefficient and bound with **exactly zero** rational violations. This explains the difference from the public headline; the repaired value is not claimed as a new primal improvement. See primal evidence (`primal/README.md`).

The original model has 6,135 variables and 191,504 rows. A complete source audit identifies five depot-to-terminal routes, 34 customers, positive durations, time windows, and per-route capacity 25. The exact dual proof prices a relaxation containing every elementary feasible route, tracks seven distinguished customers and valid route partitions, and uses integer dynamic programming with time-span dominance. Complete pricing gives 517.3714284 before valid rounding to the 0.1 objective lattice. See the proof (`dual/proof.md`) and certificate manifest (`dual/certificate/pricing_manifest.json`).

Primal research included continuous repair, route exchanges, multi-route neighborhoods, exact subset routing, finite route-pool recombination, population search and complete-model optimization. None produced a better strictly validated point. Finite route-pool bounds and fixed-neighborhood optima are not reported as global bounds. Final COPT and Gurobi searches on the independently crosschecked complete strengthened model retained the 518.5 incumbent and inherited the exact 517.4 lower bound.

## Reproduce

Use Python 3 and a C++17 compiler on Linux. No commercial solver is required for saved feasibility and exact dual verification:

```sh
python verify.py --threads 7 --cpus 0,1,2,3,4,5,6
```

Choose CPU identifiers available to the process. The top-level command checks every published file hash, checks the original primal vector, reconstructs every original row and every strengthened-model row, and reruns complete travel pricing plus all 55 complete span-pricing cases. Ordinary Python execution is required; optimized `-O` mode is rejected. For primal checking alone, run `python primal/verify.py`. Generated output is written separately from frozen evidence.

Original decompressed MPS SHA256: `76edcc47cf037cdc0f2e9d4b255e91e334eb93b6ca5e7747ba2aa60d21fadc7d`.

Research archives retain actual solver parameters, logs, failed trials and intermediate evidence. Their internal transformation manifests disclose omitted binaries, vendor files and large generated artifacts. Original numerical tokens in retained model, parameter and solution files are unchanged; the standalone portable checker is the executable reproduction entry point. Private full archives remain separate from sanitized research archives.

Each stream had an eight-physical-core allocation including helpers. Sustained numerical workers were pinned. Short control/transfer helpers were not continuously audited, so uninterrupted historical compliance is not asserted. The campaign-level interruption and missed reporting intervals are disclosed in the campaign report (`../../studies/primal-dual10-fresh-next-20261004/README.md`).
