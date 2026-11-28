# 22 个 primal 候选的可行性验证

验证日期：2026-09-08

## 结论

本目录验证仓库 primal 表所引用的 22 个候选向量是否对各自配对的原始 MPS 真正可行。结论为：

- **通过：22/22**
- **拒绝：0/22**
- **无法判定：0/22**
- COPT 8.0.4 在 `FeasTol=1e-9`、`IntTol=1e-9` 下固定完整候选向量重求解：22/22 通过。
- 22 个固定向量日志中的最大绝对行违约为 `4.54747e-13`；最大变量界违约和最大整数性违约均为 0。
- 候选文件目标值由原 MPS 重新计算：22/22 与声明值一致。
- 官方 MIPLIB GMP checker 支持的普通 MPS：20/20 通过。
- 两个带 `INDICATORS` 的扩展 MPS：COPT 通过，且独立 Python `Decimal` 回代的普通行、indicator 行、变量界和整数性违约数全部为 0。

这里的“通过”只表示给定候选向量在记录的模型和容差下可行，且重算目标与记录值一致。本次验证**不判断**它是否改善数据库 incumbent、是否首次发现、是否具有新颖性，也**不证明**原始 MIP 的全局最优性。部分源文件名含 `optimal`、`global-optimal` 或 `improved`，这些只是既有文件名，不是本次验证结论。

## 验证方法

每个候选都经过以下检查：

1. 用 SHA-256 固定模型文件和解文件；拒绝非有限值、格式错误、重复变量或任何未知变量。
2. 将稀疏 `.sol` 中未出现的模型变量补为 0，得到完整向量。
3. 在 COPT 中原生读取原始 MPS，并包含 objective constant 重新计算目标值。
4. 以完整向量建立 MIP start，显式设置 `MipStartMode=1`，禁止通过 sub-MIP 修补候选。
5. 重新读取模型，把**所有变量的上下界都固定为候选值**，再求一次可行性。这一步是主要判据；COPT 不能用其他向量替换候选。
6. 对普通 MPS 使用官方 GMP solchecker，以线性/目标容差 `1e-5`、整数容差 `1e-4` 独立交叉验证。
7. 官方 checker 不支持的两个 indicator MPS 改用仓库中的独立 `Decimal` checker 精确回代全部普通行、激活的 indicator 行、变量界和整数性。

COPT 固定向量日志中的 `Solution status: integer optimal` 只表示“只剩这个固定点的模型”被求解完成，不能解释为原始未固定 MIP 已被证明全局最优。

## 逐实例结果

| 实例 | 文件声明目标 | COPT 重算目标 | COPT `1e-9` | 独立检查 |
|---|---:|---:|:---:|---|
| allcolor58 | 42 | 42 | 通过 | MIPLIB GMP 通过 |
| circ10-3 | 242 | 242 | 通过 | MIPLIB GMP 通过 |
| liu | 1082 | 1082 | 通过 | MIPLIB GMP 通过 |
| fhnw-binschedule0 | 15958 | 15958 | 通过 | MIPLIB GMP 通过 |
| fhnw-binschedule1 | 55158 | 55158 | 通过 | MIPLIB GMP 通过 |
| fhnw-schedule-paira200 | -19.369961204645204 | -19.369961204645207 | 通过 | MIPLIB GMP 通过 |
| fhnw-schedule-pairb200 | -19.3699612046452058100 | -19.369961204645207 | 通过 | MIPLIB GMP 通过 |
| fhnw-schedule-paira400 | -36.27696674236886 | -36.27696674236886 | 通过 | MIPLIB GMP 通过 |
| fhnw-schedule-pairb400 | -36.27696674236886 | -36.27696674236886 | 通过 | MIPLIB GMP 通过 |
| rmine15 | -5018.823005000000004879 | -5018.823005 | 通过 | MIPLIB GMP 通过 |
| neos-5266653-tugela | 65257.573990387 | 65257.573990387 | 通过 | MIPLIB GMP 通过 |
| supportcase39 | -1085083.856820570460 | -1085083.8568205705 | 通过 | MIPLIB GMP 通过 |
| bley_xs1noM | 3855895.86 | 3855895.860000001 | 通过 | MIPLIB GMP 通过 |
| cvrpb-n45k5vrpi | 751 | 751 | 通过 | Decimal indicator checker：全零违约 |
| cvrpa-n64k9vrpi | 1401 | 1401 | 通过 | Decimal indicator checker：全零违约 |
| neos-3594536-henty | 401092 | 401092 | 通过 | MIPLIB GMP 通过 |
| nag | 930 | 930 | 通过 | MIPLIB GMP 通过 |
| sing17 | 36161699.3779386893546367410 | 36161699.37793869 | 通过 | MIPLIB GMP 通过 |
| nj1 | 382.0606208032 | 382.0606208032 | 通过 | MIPLIB GMP 通过 |
| nj2 | 382.0606208032 | 382.0606208032 | 通过 | MIPLIB GMP 通过 |
| nj3 | 382.0606208032 | 382.0606208032 | 通过 | MIPLIB GMP 通过 |
| ns1905797 | 13.98258 | 13.98258 | 通过 | MIPLIB GMP 通过 |

表中末位差异来自 COPT 双精度显示；均落在 manifest 规定的目标一致性容差 `1e-5` 内，官方 GMP checker 的目标复算也全部通过。

## 证据入口

- 机器可读总表 (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/summary-20260908.json`)
- 模型、解路径及 SHA-256 manifest (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/manifest.json`)
- COPT 严格运行汇总和逐实例日志 (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/evidence/copt-1e-9`)
- 官方 MIPLIB GMP checker 汇总和逐实例日志 (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/evidence/miplib-gmp`)
- 两个 indicator 模型的独立精确回代结果 (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/evidence/indicator-exact`)
- 来源、版本、下载哈希和环境记录 (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/SOURCE.md`)
- 可复现脚本 (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/scripts`)

从本目录重新运行 COPT 检查时，先按 SOURCE.md 下载缺失的官方 `sing17.mps.gz`，然后执行：

```bash
python scripts/copt_validate_primal.py \
  --manifest manifest.json \
  --root ../../.. \
  --output-dir reproduced-copt-1e-9 \
  --tolerance 1e-9 \
  --time-limit 300
```
