# Current repository commands: polygonpack5-15

> These instructions refer to the original research archive. The [public evidence notes](EVIDENCE.md) list the available scripts. Reproduction may also require separate inputs, solver installations and historical artifacts.

Run these commands from the repository root. They use the current `MIPLIB2017/instances/` layout. The archive retains the original `README.md` and `SHA256SUMS`. The commands below update paths only and retain the original model, solution, parameters and verification scope.

```bash
python common/exact_mps_solution_check.py \
  MIPLIB2017/instances/polygonpack5-15/input/polygonpack5-15.mps.gz \
  MIPLIB2017/instances/polygonpack5-15/solutions/polygonpack5-15-strict.sol \
  --tolerance 0

for revision in 1 2 3 4 5 6 7; do
  python common/exact_mps_solution_check.py \
    MIPLIB2017/instances/polygonpack5-15/input/polygonpack5-15.mps.gz \
    MIPLIB2017/instances/polygonpack5-15/input/polygonpack5-15-public-${revision}.sol.gz \
    --tolerance 0
done

python MIPLIB2017/instances/polygonpack5-15/experiments/recover_geometry_xml.py \
  MIPLIB2017/instances/polygonpack5-15/input/polygonpack5-15.mps.gz \
  MIPLIB2017/instances/polygonpack5-15/analysis/reproduced-geometry-and-solution-audit.json \
  --solution MIPLIB2017/instances/polygonpack5-15/solutions/polygonpack5-15-strict.sol \
  --active-limit 1e-8

python MIPLIB2017/instances/polygonpack5-15/experiments/screen_object_subsets15.py \
  MIPLIB2017/instances/polygonpack5-15/input/polygonpack5-15.mps.gz \
  -55494687.647606651289167114364937742743466392774487603790135450562431565816687970 \
  MIPLIB2017/instances/polygonpack5-15/analysis/reproduced-objective-layer-screen.json

(cd MIPLIB2017/instances/polygonpack5-15 && sha256sum -c SHA256SUMS)
```
