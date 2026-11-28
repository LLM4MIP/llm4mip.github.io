# 1. circ10-3

**采用下界：242；旧COPT PDF下界：141；数值差：101。**

**判定：通过。证据类型：文献计算结果迁移。**

原MPS对应标准CIRC10，再引用已发表最优值242。

**证明怎样成立：**

1. 将原MPS整数可行解解释为10队、18轮的双循环赛程，核对每轮比赛、主客场、禁止连续重赛、连续主/客场至多3场及圆环距离。旅行变量必须恰好记录实际行程，目标逐解等于标准CIRC10的总路程。

2. 原作者Uthus、Riddle、Guesgen的已发表TIDA*结果说明CIRC10已被最优求解；作者最优结果文件明确列CIRC10=242。由原模型对应关系，把该标准问题的下界242迁回原MPS。

3. 因此任意原可行解成本≥242。归档242赛程提供匹配上界，但下界依据是外部最优计算结果，不能只由该赛程推出。

**我实际核查了什么：** 此前全量重建42620行、307320个矩阵系数、2700个二元域和900个目标系数；审查对应检查器与执行记录。已取得原作者ICAPS发表说明、结果文件和242赛程，并核对其问题定义。

**范围与保留事项：** 通过文献迁移审核。未独立重放外部完整搜索，也未取得期刊14页完整正文；本地242可行性日志、较弱220界均不充当外部最优性证明。

**关键出处：**

- 原MPS逐行对应说明 (source path: `instances/circ10-3/reports/exact-formulation-audit.md`)
- 实际模型核验日志 (source path: `docs/dual-bound-audit-2026-09-14/evidence/prior-review/circ-formulation-current.log`)
- 文献与242数值的来源链 (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/circ_sources/CIRC10_242_SOURCE_CHAIN.zh.md`)
- [原作者发表PDF](https://cdn.aaai.org/ojs/13576/13576-40-17094-1-2-20201228.pdf)
- 作者CIRC10结果 (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/circ_sources/TTPOptimalSolutions_http.txt`)
