# 6. cvrpa-n64k9vrpi

**采用下界：1401；旧COPT PDF下界：0；数值差：1401。**

**判定：通过。证据类型：原MPS精确投影＋外部结果＋数值排除＋精确大车数证书。**

完整覆盖K=9…63，按先9、再10、再11的顺序激活非合并排除。

**证明怎样成立：**

1. 逐系数证明每个原MPS整数解投影为容量100的路线，路线整数成本不超过原目标。63个正需求客户总需求848，因此非空路线数恰在9…63内。全部4096个距离等数据与A-n64-k9对应。

2. K=9：采用CVRPLIB固定9车最优1401。逐对验证c(i,j)≤c(i,0)+c(0,j)，最小余量3；任意载荷和≤100的两路线可以合并且成本不增。因此任何成本≤1400的10路线候选必须两两不可合并，否则得到被K=9结果排除的路线。

3. K=10：审查成功Gurobi nonmerge模型。由总需求推得每条载荷≥8、单客户路线至多1；小需求集合cut和nonmerge cut对所有相关候选有效。整数callback完整识别超载、环和可合并路线。终端INFEASIBLE后，才可断定不存在任何改善的10路线解。

4. K=11：以前一步为前提，任何改善解同样必须不可合并，再由成功COPT nonmerge运行排除。K=12…16分别由相应全局cutoff≤1400的成功终端不可行运行排除。

5. K≥17：客户边数≤46。使用度≤2、边数≤46、0≤x≤1的松弛，精确有理对偶给路线成本≥2943/2=1471.5>1400。至此所有K穷尽；原目标<1401必投影到整数路线成本≤1400，产生矛盾。

**我实际核查了什么：** 便携cvrpa_projection、cvrpa_primal、cvrpa_Kge17均退出0；另重算路线合并前提。检查归档executed-scripts中的模型、目标消元、singleton链接和cut推导；读取K10成功Gurobi终端（333634节点、约380.254秒）、K11成功COPT终端及K12…16终端。

**范围与保留事项：** 混合证据支持1401。外部固定9车和商业排除未在本次完整重跑；plain K10/K11的超时既不能证明不可行，也不否定另一次成功nonmerge运行。固定路线回填子问题的bound不用于全局证明。

**关键出处：**

- 全部车数与nonmerge前提链 (source path: `instances/cvrpa-n64k9vrpi/analysis/route-count-proof.md`)
- K10成功日志 (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/gurobi-k10-nonmerge/gurobi-customer-edge-cutoff.log`)
- K11成功日志 (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/copt-k11-nonmerge/copt-standard-cvrp.log`)
- K12成功日志 (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/copt-k12/copt-standard-cvrp.log`)
- K13成功日志 (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/copt-k13/copt-standard-cvrp.log`)
- K14成功日志 (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/copt-k14/copt-standard-cvrp.log`)
- K15成功日志 (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/gurobi-k15/gurobi-customer-edge-cutoff.log`)
- K16成功日志 (source path: `instances/cvrpa-n64k9vrpi/logs/route-count/gurobi-k16/gurobi-customer-edge-cutoff.log`)
- 大车数精确对偶检查器 (source path: `instances/cvrpa-n64k9vrpi/experiments/check_degree_relaxation_dual.py`)
