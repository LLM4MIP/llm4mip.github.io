> 后续执行更新（2026-09-14）：CVRPB投影与751原解检查再次通过；新增60秒本地Gurobi复跑为TIME_LIMIT，未重现历史INFEASIBLE。此前“未复跑”描述的是整理报告时的执行范围。见最新复现记录 (source path: `docs/dual-bound-audit-2026-09-14/evidence/cvrpb-reproduction/REPRODUCTION.zh.md`)。

# 5. cvrpb-n45k5vrpi

**采用下界：751；旧COPT PDF下界：0；数值差：751。**

**判定：通过。证据类型：原MPS精确投影＋外部固定车数结果＋历史数值排除。**

覆盖全部车数：K=5用外部751结果，K≥6用成功Gurobi排除。

**证明怎样成立：**

1. 原MPS整数解的后继变量构成排列；删去固定仓库连接弧后得到客户路径。正需求/时间传播排除客户独立环，载荷约束保证每条路径容量≤100；原到达时间目标≥投影路线整数成本。

2. 44个客户总需求486，故非空路线数5≤K≤44。完整坐标、需求、容量和距离矩阵与B-n45-k5对应，CVRPLIB固定5车最优751只用于K=5这一类。

3. K≥6时，审查990个边变量的全局CVRP模型：客户度2、仓库度≥12、成本≤750；仓库边允许0…2以覆盖单客户路线。容量cut x(δ(S))≥2ceil(demand(S)/100)有效，整数callback能排除客户环和超载路径，未限制为某个邻域。

4. 成功Gurobi运行最终INFEASIBLE，排除所有K≥6且成本≤750的路线。任意原目标<751会投影到整数成本≤750，与K=5或K≥6的排除矛盾。因此原目标≥751。

**我实际核查了什么：** 便携重放的cvrpb_projection与cvrpb_primal均退出0；核对编译MPS的别名等式和176个选择器结构。审查实际证明脚本与cut有效性，读取Gurobi成功终端：12347节点、约25.58秒。751完整原MPS解另经精确检查。

**范围与保留事项：** 按允许外部结果和合理solver日志的标准通过。固定5车外部计算及K≥6商业搜索未由本次重新求解；altman的原MPS COPT超时日志不是成功排除，cutoff可行性模型的目标0也不是路线下界。

**关键出处：**

- 完整分层证明 (source path: `instances/cvrpb-n45k5vrpi/analysis/optimality-proof.md`)
- 全局CVRP模型与callback (source path: `instances/cvrpb-n45k5vrpi/experiments/prove_standard_cvrp.py`)
- 成功Gurobi终端 (source path: `instances/cvrpb-n45k5vrpi/logs/gurobi-free-fleet-kge6-proof.log`)
- 编译MPS投影检查器 (source path: `instances/cvrpb-n45k5vrpi/experiments/audit_compiled_mps_projection.py`)
