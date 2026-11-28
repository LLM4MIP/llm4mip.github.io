# `fhnw-schedule-pair` 结果、日志与最优性经验总结

日期：2026-09-08

## 1. 最终结论

MIPLIB 中名称以 `fhnw-schedule-pair` 开头的实例共有 5 个，但
`paira200/pairb200` 与 `paira400/pairb400` 分别是同一数据的两种
formulation，因此只对应 3 组独立调度数据。

| 实例 | MIPLIB 基准 | 证明日志闭合值 | 选择作业数 | 改进或说明 | 证明路线 |
|---|---:|---:|---:|---:|---|
| `fhnw-schedule-paira100` | -15.113122668236674 | -15.113116512593402 | 23 | 官方更低数值来自非整数容差解；不计 primal 数值改进 | 完整 Pair-A + conflict/energy cuts |
| `fhnw-schedule-paira200` | -19.2298568218154 | -19.369961204645204 | 30 | 0.140104382829804 | 完整 Pair-A + conflict/energy cuts |
| `fhnw-schedule-pairb200` | -19.240943842597080 | -19.369961204645204 | 30 | 约 0.129017362048126 | 增强 Pair-B；另有独立 suffix master |
| `fhnw-schedule-paira400` | -35.54680465280395 | -36.27696674236886 | 60 | 0.73016208956491 | Pair-A safe suffix master + 原 MPS witness |
| `fhnw-schedule-pairb400` | -35.4584 | -36.27696674236886 | 60 | 相对 public 变量重算值改进 0.81856068774059 | Pair-B safe suffix master + 原 MPS witness |

Pair-B200 的严格 witness 用原 MPS 目标系数做 Decimal 重算为
`-19.3699612046452058100`；Gurobi proof log 中共同闭合的 primal/dual 显示值
为 `-19.369961204645204`。两者差异来自浮点显示的最后几位，不能把 Decimal
witness 的所有末位理解为已获得精确有理证明。已有机器摘要按 IEEE double
显示值给出的改进为 `0.129017362048127`；差异仅处于约 `1e-15` 的末位。

汇总：

- 按 MIPLIB 条目计，5/5 得到 `solver-verified global optimum`，4/5 的
  primal 数值优于官方 headline；
- 按底层数据计，100、200、400 三组均闭合，200 与 400 两组得到 primal
  改进；
- 当前仓库共研究 82 个实例并得到 31 个全局结论（29 optimal + 2
  infeasible）；本家族贡献其中 5 个 optimal；
- `paira100` 是把官方非整数容差点严格化后再证明最优，不能表述为数值
  primal 改进；
- 截至本次审计，MIPLIB 页面仍将这 5 个条目标为 `open`，本项目的结论不会
  自动改变官方状态。

## 2. 原模型为什么难

这是单资源、不可重叠、带 release time 和 deadline 的可选项目调度问题。
目标只取决于作业是否被选择，但官方 formulation 使用大量二元变量描述作业
两两之间的先后顺序：

| 实例 | 原模型变量 | 原模型约束 | eligible / forced-zero |
|---|---:|---:|---:|
| `paira100` | 5,150 | 10,000 | 73 / 27 |
| `paira200` | 20,300 | 40,000 | 146 / 54 |
| `pairb200` | 40,200 | 99,554 | 146 / 54 |
| `paira400` | 80,600 | 160,000 | 304 / 96 |
| `pairb400` | 160,400 | 399,096 | 304 / 96 |

这些两两顺序约束采用 big-M。在线性松弛中，顺序变量可以取分数，使许多作业
看起来能够同时重叠，因而 dual bound 极弱。两个对照日志说明，困难并不是
缺少好的可行解，而是无法证明没有更好的解：

| 原模型对照 | 已加载的 primal | 时限后 dual | gap | 时间 / 节点 |
|---|---:|---:|---:|---:|
| Pair-A200 原模型 | -19.369961204645204 | -53.63840367317024 | 176.9154% | 120 秒 / 1 node |
| Pair-B200 原模型 | -19.369961204645204 | -52.84948950967261 | 172.8425% | 600 秒 / 30 nodes |

因此，仅延长 Gurobi 时间或继续寻找 incumbent 不能解决主要矛盾；必须把调度
结构直接反映到选择变量上，显著加强 lower bound。

## 3. 成功使用的结构约束

### 3.1 恢复真实时间窗

从官方 MPS 恢复每个作业：

```text
r_i = start variable 的下界
p_i = pairwise non-overlap 行中的处理时间
u_i = 被选择时的最晚开始时间
d_i = u_i + p_i = 最晚完成时间
```

最后一式是证明有效性的关键。`u_i` 是 latest start，不是 completion
deadline。

### 3.2 确定性作业冲突

如果作业 `i,j` 无论按 `i -> j` 还是 `j -> i` 排列都不可能满足时间窗，则
任何原问题可行解都满足：

```text
z_i + z_j <= 1.
```

该约束直接作用于有目标系数的选择变量，绕过了松弛很弱的 pair-order
变量。

### 3.3 区间能量约束

作业 `i` 在区间 `[a,b]` 中无论如何都必须占用的最小处理量为：

```text
e_i(a,b) = max(0, p_i - max(0,a-r_i) - max(0,d_i-b)).
```

单机容量给出全局有效不等式：

```text
sum_i e_i(a,b) z_i <= b-a.
```

100/200 规模先枚举 release/deadline 端点产生的候选区间，再按 LP 违反程度
筛选最强的 cuts。实际 proof model 对 RHS 向外放宽 `1e-11`，避免浮点舍入
把有效约束意外变紧。

### 3.4 共同截止期 release-suffix master

200/400 数据中 eligible jobs 的完成截止期数值都集中在 1 附近，但受 MPS
十进制恢复误差影响并非严格相同。取不小于全部恢复截止期的统一上界
`D_safe`。对每个 release threshold `t`，满足 `r_i >= t` 的所有已选作业
只能在 `[t,D_safe]` 内处理，所以必有：

```text
sum_{i:r_i>=t} p_i z_i <= D_safe-t.
```

只保留原目标、forced-zero 行和这些必要容量条件，即得到仅含 200 或 400 个
选择变量的 master。它是原问题的松弛，因此在最小化负收益的模型中：

```text
master optimum <= original optimum <= 严格可行 witness objective.
```

当 master lower bound 与回代官方 MPS 后的 witness objective 相等时，上下界
相遇，原问题即全局最优。

在截止期严格相同的理想单机模型中，这些 suffix 行还有更强的解释：把选中
作业按 release time 非降序排列后，最终完成时间是若干个“release time + 后缀
处理量”的最大值。对本实例，统一向外放宽到 `D_safe` 后只把 suffix master
作为必要条件 relaxation，不声称它精确刻画原模型可行域；但该 relaxation 已
强到足以给出与原 MPS 严格可行 witness 相同的界。这正是 400-job 原模型能够
从十几万个变量压缩到 400 个变量后完成证明的根本原因。

## 4. 关键运行日志

下表中的每次运行都得到 `primal = dual`、`gap = 0`。独立重跑改变了 seed、
线程数或求解参数，并重新读取冻结的 proof model。

| 实例 / 路线 | Threads / Seed | 增强后规模 | Root LP | Nodes | Runtime |
|---|---|---:|---:|---:|---:|
| Pair-A100，conflict + energy 首跑 | 2 / default | 12,488 行、5,150 列 | -15.24312 | 1 | 0.835 s |
| Pair-A100，冻结模型重跑 | 1 / 73 | 同上 | -15.24312 | 8 | 3.141 s |
| Pair-A200，conflict + energy 首跑 | 2 / 23 | 42,208 行、20,300 列 | -19.43346 | 1 | 10.521 s |
| Pair-A200，冻结模型重跑 | 1 / 71 | 同上 | -19.43346 | 1,232 | 47.725 s |
| Pair-B200，conflict + energy 首跑 | 2 / default | 105,422 行、40,200 列 | -19.43346 | 1 | 5.23 s |
| Pair-B200，冻结模型重跑 | 1 / 17 | 同上 | -19.43346 | 1 | 2.81 s |
| Pair-B200，safe suffix master | 1 / 41 | 200 行、200 列 | -19.55912 | 9 | 0.018 s |
| Pair-A400，safe suffix master | 2 / 29 | 400 行、400 列 | -36.43210 | 61 | 0.130 s |
| Pair-A400，冻结 master 重跑 | 1 / 73 | 同上 | -36.43210 | 35 | 0.154 s |
| Pair-B400，safe suffix master | 1 / 101 | 400 行、400 列 | -36.43210 | 45 | 0.112 s |
| Pair-B400，冻结 master 重跑 | 2 / 149 | 同上 | -36.43210 | 36 | 0.112 s |

各规模的关键信息如下：

- Pair-A100：73 个 eligible jobs；加入 196 条 conflict 和 2,292 条 energy
  cuts 后，root gap 约 0.86%，只需 1--8 个节点；
- Pair-A200：146 个 eligible jobs；加入 708 条 nonredundant conflicts 和
  1,500 条 energy cuts 后，root gap 约 0.33%，首跑在根节点闭合；
- Pair-B200：增强原模型使用 4,368 条 conflicts 和 1,500 条 energy cuts，
  另有完全独立的 200-binary suffix-master 路线；
- Pair-A/B400：不再尝试闭合原始 80,600/160,400 变量的 big-M 模型，而是
  使用 96 条 fixed-zero 与 304 条 suffix rows 构成 400-binary master。

## 5. 为什么这几个实例最终可以到 optimal

### 5.1 真正困难的是 formulation，不是选择层面的组合规模

原模型中绝大多数变量只负责表达两两顺序，数量为 `O(n^2)`；真正影响目标的
只有 `n` 个作业选择变量。恢复业务语义后，证明模型直接约束 `z`，大幅减少
big-M 松弛造成的虚假自由度。

### 5.2 cuts 同时修复了大量分数重叠

一条 pair row 只描述两个作业的关系，而一条 energy 或 suffix inequality 会
同时限制一整个作业集合。原本 LP 中可以“部分选择并重叠”的方案被成批切除，
使 Pair-A/B200 的 root bound 从原模型的极弱水平直接靠近最优值。

### 5.3 截止期集中使低维投影非常强

400 规模 eligible jobs 的截止期集中在 1 附近，并被统一向外放宽到
`D_safe`。按 release time 排序可以从本轮 master selection 构造出原模型可行
排程，而 release-suffix 容量又给出足够强的 lower bound，因而无需在证明模型
中保留数以十万计的排序变量。

### 5.4 primal 与 lower bound 被明确分工

找到一个更好的排程只给出 upper bound；证明 master 的最优值只给出 lower
bound。最终结论来自二者相等：

```text
LB = -36.27696674236886
UB = -36.27696674236886
```

这也解释了为何原 Pair-B200 即使已经加载真正最优解，600 秒后仍无法宣布
optimal：它有正确的 UB，却没有足够强的 LB。

### 5.5 A/B formulation 提供天然的独立交叉检查

Pair A 与 Pair B 的变量和约束布局显著不同，但 200/400 的底层数据一致。
同一 selected set 能在另一 formulation 中重新构造完整排程并通过所有原始
行，降低了变量映射或单一脚本系统性出错的风险。

## 6. 原 MPS 验证结果

| 实例 | 检查的官方行数 | 最大行违反 | 界违反 | 整数性违反 |
|---|---:|---:|---:|---:|
| Pair-A100 | 10,000 | 6.66e-15 | 0 | 0 |
| Pair-A200 | 40,000 | 2.842e-14 | 0 | 0 |
| Pair-B200 | 99,554 | 4.22e-15 | 0 | 0 |
| Pair-A400 | 160,000 | 3.406e-14 | 0 | 0 |
| Pair-B400 | 399,096 | 3.0e-16 | 0 | 0 |

全部实例在 `1e-9` 下没有原始行违反。400-job 的 60 个选中作业按 release
time 排序后，最后完成时间约为 `0.9993391698567`，严格早于共同截止期。

## 7. 旧 400-job 证明的纠错

早期 750 条 energetic cuts 使用了错误定义：

```text
错误：d_i = UB(start_i)
正确：d_i = UB(start_i) + p_i
```

该错误人为缩短时间窗，能够排除原问题真实可行解。作业集合 `{108,335}` 已
构成明确反例：它在官方 Pair-A/Pair-B MPS 中严格可行，却违反旧约束
`energy_lp_44` 达 `1.720700413117e-4`。因此旧 proof model 的 dual、gap=0
和 `OPTIMAL` 标签全部撤销。

旧模型产生的 `-36.276622209826776` 因单独通过原 MPS 审计，只能作为历史
primal 保留，不能支持 lower bound。最终 `-36.27696674236886` 的证明完全不
依赖这 750 条 cuts。

此外，截止期在 MPS 中存在最后若干位误差，不能直接假定为精确的 1：

- Pair-A400 使用 `D_safe = 1.000000000001057`；
- Pair-B400 使用 `D_safe = 1.000000000001`。

安全余量必须朝放松 relaxation 的方向加入。历史 `D=1` 测试只保留为已作废
的数值记录，不能进入最终证明链。

## 8. 可复用的研究流程

1. 用 Gurobi 读取 MPS，但先分析变量分组、约束模板和目标支持，而不是立即长
   时间求解。
2. 从约束系数恢复 release、processing time、latest start、forced-zero 等
   业务参数，并在兄弟 formulation 中交叉核对。
3. 分开处理 primal 与 dual：启发式或兄弟模型负责候选解，结构 cut/master
   负责 lower bound。
4. 优先寻找直接作用于目标变量的投影约束，例如 conflicts、区间容量、前缀/
   后缀容量和资源总量约束。
5. 若存在共同 deadline、共同容量或网络结构，尝试构造小型 relaxation；不必
   强迫原始大模型本身闭合。
6. 每条新增不等式都要独立重算 support、coefficient、sense 和 RHS；临界浮点
   常数使用向外安全余量。
7. 冻结 proof model，改变 seed、线程与参数独立重跑；最终 witness 必须回代
   未修改的官方 MPS。
8. 主动寻找反例检查 cuts。若 cut 无效，应把“它找到的 primal”和“它产生的
   bound”分开处置，不能因为日志显示 gap 0 就保留 optimal 结论。

## 9. 证明等级

准确表述应为：

> 通过结构恢复、全局有效容量不等式、Gurobi 零 gap 求解、独立参数重跑及
> 官方原 MPS 全行回代，5 个 formulation 均得到可复现的
> solver-verified global optimum。

这些不是 DRAT/LRAT 或完全有理数的形式化证书。严格 primal 已独立回代原
MPS，但 lower bound 仍依赖 Gurobi 对冻结增强模型或 0-1 master 的浮点分支
切割求解。

## 10. 原始日志与证据入口

- Pair-A100：`首跑 log` (source path: `instances/fhnw-schedule-paira100/experiments/energy-proof.log`)、
  `独立重跑 log` (source path: `instances/fhnw-schedule-paira100/experiments/proof-independent.log`)、
  `语义审计` (source path: `instances/fhnw-schedule-paira100/artifacts/proof-semantic-audit.json`)
- Pair-A200：`首跑 log` (source path: `instances/fhnw-schedule-paira200/experiments/paira-energy-proof.log`)、
  `独立重跑 log` (source path: `instances/fhnw-schedule-paira200/experiments/independent-proof-rerun.log`)、
  `原模型对照` (source path: `instances/fhnw-schedule-paira200/experiments/original-baseline.log`)
- Pair-B200：`增强模型首跑` (source path: `instances/fhnw-schedule-pairb200/experiments/energy-cuts-proof.log`)、
  `增强模型独立重跑` (source path: `instances/fhnw-schedule-pairb200/experiments/proof-model-independent-run.log`)、
  `原模型 600 秒对照` (source path: `instances/fhnw-schedule-pairb200/experiments/baseline-with-new-incumbent-600s.log`)、
  `suffix master log` (source path: `instances/fhnw-schedule-pairb200/artifacts/common-deadline-master/common-deadline-master.log`)
- Pair-A400：`master 首跑` (source path: `instances/fhnw-schedule-paira400/experiments/paira400-safe-suffix-master-first.log`)、
  `独立重跑` (source path: `instances/fhnw-schedule-paira400/experiments/paira400-safe-suffix-master-rerun.log`)、
  `旧 cut 反例` (source path: `instances/fhnw-schedule-paira400/artifacts/invalid-old-cut-counterexample.json`)
- Pair-B400：`master 首跑` (source path: `instances/fhnw-schedule-pairb400/experiments/common-deadline-master-safe.log`)、
  `独立重跑` (source path: `instances/fhnw-schedule-pairb400/experiments/common-deadline-master-safe-rerun.log`)、
  `旧证明拒绝说明` (source path: `instances/fhnw-schedule-pairb400/reports/REJECTED-PROOF-NOTICE.md`)
- 家族完整研究报告：`fhnw-schedule-pair-family-2026-09-08.zh.md`
