# 20. sing11

**采用下界：≈18853382.0323116；旧COPT PDF下界：18776564.1；数值差：76817.9323116。**

**判定：通过。证据类型：原MPS＋历史根节点全局solver数值支持。**

原问题根节点加内置cuts得到全局ObjBound；不用74块LNS的界。

**证明怎样成立：**

1. gurobi_probe.py直接读原MPS，apply_sparse_start仅设置Start；缺省零和整数起点取整都不改变变量域。核对105858行、175352列、479075非零系数、原目标方向和零常数，原起点重建指纹匹配。

2. 历史环境为Gurobi13.0.2 Windows；TimeLimit=1200、Threads=4、Seed=512、Presolve=2、Cuts=3、MIPFocus=3、Symmetry=2、Heuristics=0、NodeLimit=1。这些是求解策略，NodeLimit不会把可行域限制成局部邻域。

3. 根节点仍松弛整个原问题。审查终端确为全局best bound和API ObjBound=18853382.0323116，实际TIME_LIMIT、1节点、355822单纯形迭代、gap1.3358%。故可保留原问题全局数值界。

**我实际核查了什么：** 重读根运行源码、稀疏起点、参数与终端；此前完成原MPS+Start指纹核对。明确将74块邻域搜索及其条件bound排除出这条证明。

**范围与保留事项：** 按solver数值标准通过，不宣称最优。没有重放13.0.2的根LP求解，也没有用根cut数量或旧乘子文件冒充完整精确对偶证书。

**关键出处：**

- 原根运行及Start代码 (source path: `instances/sing11/scripts/gurobi_probe.py`)
- 历史参数与API (source path: `instances/sing11/artifacts/sing11-gurobi-rootcuts-1200s.json`)
- 根全局终端 (source path: `instances/sing11/logs/sing11-gurobi-rootcuts-1200s.log`)
- 原起点 (source path: `instances/sing11/input/sing11-public-2019-odh-cplex.sol.gz`)
- 模型身份重建记录 (source path: `docs/dual-bound-audit-2026-09-14/checks/strict_round2_model_identity.json`)
