# Current repository commands: neos-5266653-tugela

> These instructions refer to the original research archive. The [public evidence notes](EVIDENCE.md) list the available scripts. Reproduction may also require separate inputs, solver installations and historical artifacts.

Run these commands from the repository root. They use the current `MIPLIB2017/instances/` layout. The archive retains the original `README.md` and `SHA256SUMS`. The commands below update paths only and retain the original model, solution, parameters and verification scope.

```bash
python MIPLIB2017/instances/neos-5266653-tugela/experiments/copt_interleaved_block_lns.py \
  --model MIPLIB2017/instances/neos-5266653-tugela/input/neos-5266653-tugela.mps.gz \
  --solution MIPLIB2017/instances/neos-5266653-tugela/solutions/tugela-65505.241756227-strict.sol \
  --blocks 3,11,12 --output-dir ./tugela-triple-3-11-12 \
  --time-limit 600 --threads 8
```
