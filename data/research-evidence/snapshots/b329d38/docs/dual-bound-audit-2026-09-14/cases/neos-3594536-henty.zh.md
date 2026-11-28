# 12. neos-3594536-henty

**采用下界：≈401092；旧COPT PDF下界：397821.689；数值差：3270.311。**

**判定：通过。证据类型：严格结构归约＋历史两种solver数值闭合。**

自由整数对规范化，消去自由流，归约为分量平衡＋奇偶模型。

**证明怎样成立：**

1. 全量核对原22924个变量的整数域、11348条零RHS节点平衡，以及4966对互不重叠的覆盖约束x_e+y_e≥1。每对变量自由无界、反向关联、同正成本w_e，其他有向流有整数下界l。

2. 任取原解，对每对同时减去floor((x+y−1)/2)，保持x−y及平衡不变，使x+y归一为1或2，成本不增加。自由整数域保证此操作合法，覆盖的是任意原解。

3. 令q=z−l≥0、r=x+y−1∈{0,1}、k=x−1∈Z，则Aq+B(1−r)+2Bk=b，目标恰为347717+cᵀq+wᵀr。按required-edge分量求和得到分量平衡，逐节点模2得到奇偶条件。

4. 反向证明：分量平衡与奇偶条件使a=(b−Aq−B(1−r))/2成为每个分量总和为0的整数向量。沿生成树逐叶分配整数k即可解Bk=a，再等成本重建原变量。归约与原问题最优值相等。

5. 已审查的全局归约模型包含347717常数；Gurobi及COPT历史日志均数值闭合于401092。因此按接受solver数值结论的标准，401092直接迁回原MPS，不再重复加常数。

**我实际核查了什么：** 新增标准库检查器从原MPS独立重建全部29306个归约变量、18024条等式、72294个非零系数及目标，并与原全局代码构造逐项比较，实际退出0。还检查原401092解反向重建及非规范化样例的成本不增；普遍性来自上述任意解证明，而不是样例。

**范围与保留事项：** 归约部分严格成立，401092这一数值由历史全局solver支持。两种solver一致和401092可行解不等于独立精确下界证书；本次没有重跑它们。没有采用improve-only cutoff分支或较弱400947替代原声明。

**关键出处：**

- 归约完整证明与执行范围 (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/HENTY_REDUCTION_FINAL.zh.md`)
- 独立归约检查器 (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/henty_reduction_audit.py`)
- 实际检查结果 (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/henty_reduction_audit.json`)
- Gurobi全局终端 (source path: `instances/neos-3594536-henty/experiments/component-parity-optimal-20260907/solver.log`)
- COPT全局终端 (source path: `instances/neos-3594536-henty/experiments/component-parity-optimal-20260907/copt-solver.log`)
