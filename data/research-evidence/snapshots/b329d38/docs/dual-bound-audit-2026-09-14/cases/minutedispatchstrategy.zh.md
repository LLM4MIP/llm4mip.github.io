# 13. minutedispatchstrategy

**采用下界：≈3109.9034777596576；旧COPT PDF下界：3109.78686；数值差：0.1166177596576。**

**判定：采用新数值界；旧PDF差异待核。证据类型：原模型＋历史全局solver数值闭合；历史差异保留备注。**

直接求解原MPS，采用全局ObjBound；精确复算现有解以审查容差。

**证明怎样成立：**

1. run_gurobi.py的solve分支直接读取原MPS；只设置起点Start，不执行fixed分支的整数变量LB/UB固定。因此此次global baseline覆盖原可行域，无人工归约或局部限制。

2. 终端日志为全局OPTIMAL；API记录ObjBound=3109.9034777596576、同值incumbent和gap=0。原模型为80194行、41761列，最小化且目标常数0。

3. 由原模型一致和已审查的全局solver结果，保留约3109.90347776的数值下界。对原可行解的残差核算是数值质量交叉检查，不以primal代替dual证明。

**我实际核查了什么：** 独立全量复算6份现有解。严格全局解最大行残差约1.109×10⁻¹¹；另一COPT窗口解目标3109.903146813258但最大行违反约7.576×10⁻⁷，确实不精确可行。核对原全局runner、容差1e-9与历史终端，未重新启动优化。

**范围与保留事项：** 按用户决定采用新下界，但冻结旧PDF primal=3109.90308低于新界约0.00039776，对应原解仍缺。另一份COPT残差不能解释该特定旧记录；历史差异尚未解决，未发现经验证反例。采用新值是使用决定，不把未决事项改写成证明已闭合。

**关键出处：**

- 全局与fixed分支代码 (source path: `instances/minutedispatchstrategy/scripts/run_gurobi.py`)
- 全局终端 (source path: `instances/minutedispatchstrategy/experiments/baseline-gurobi/gurobi.log`)
- API数值 (source path: `instances/minutedispatchstrategy/experiments/baseline-gurobi/summary.json`)
- 六份原解独立全量核算 (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/two_case_recheck/solution_audit.json`)
- 最近完整复查 (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/two_case_recheck/RECHECK.zh.md`)
