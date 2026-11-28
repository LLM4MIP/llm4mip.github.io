# neos-5151569-mologa

2026-09-26 primal/dual parallel study. **Open: no optimality proof.**

- Exact-feasible primal (rounded): **686,721,918.741877**.
- Improvement over the independently repaired latest public baseline: **13,315.977230**.
- Global numerical dual: **686,532,411.376810**; numerical gap **0.027596%**.
- Both baseline and final rational witnesses pass every original MPS row and domain. Numerical dual evidence is not an exact optimality certificate.

Full study (`../../studies/primal-dual-r29-r30-20260926/README.md`) · Machine-readable results (`../../studies/primal-dual-r29-r30-20260926/results.json`) · Primal evidence (`../../studies/primal-dual-r29-r30-20260926/instances/neos-5151569-mologa/primal`) · Dual evidence (`../../studies/primal-dual-r29-r30-20260926/instances/neos-5151569-mologa/dual`)

[Official MIPLIB page](https://miplib.zib.de/instance_details_neos-5151569-mologa.html)

Replay from repository root with standard Python: `python MIPLIB2017/studies/primal-dual-r29-r30-20260926/replay.py`. Add `--dual` to replay the compact mapping/certificate bundles.
