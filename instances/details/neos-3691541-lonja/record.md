# Current repository commands: neos-3691541-lonja

> These instructions refer to the original research archive. The [public evidence notes](EVIDENCE.md) list the available scripts. Reproduction may also require separate inputs, solver installations and historical artifacts.

Run these commands from the repository root. They use the current `MIPLIB2017/instances/` layout. The archive retains the original `README.md` and `SHA256SUMS`. The commands below update paths only and retain the original model, solution, parameters and verification scope.

```bash
python MIPLIB2017/instances/neos-3691541-lonja/experiments/merge_witness_catalogue.py \
  --glob 'MIPLIB2017/instances/neos-3691541-lonja/experiments/bitset-witnesses/seed-*.json' \
  --audit MIPLIB2017/instances/neos-3691541-lonja/analysis/exact-subset-audit.json \
  --output ./lonja-witness-merged.json --seconds 120 --workers 8

python MIPLIB2017/instances/neos-3691541-lonja/experiments/solve_lonja_exact_cpsat_completehint.py \
  --model MIPLIB2017/instances/neos-3691541-lonja/input/neos-3691541-lonja.mps.gz \
  --hint MIPLIB2017/instances/neos-3691541-lonja/solutions/lonja-0.1046509635-catalogue-strict.sol \
  --complete-hint --output-dir ./lonja-seed79 \
  --time-limit 600 --threads 12 --seed 79
```
