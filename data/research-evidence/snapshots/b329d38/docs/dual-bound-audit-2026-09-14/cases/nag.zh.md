# 19. nag

**采用下界：≈550.5405405405405；旧COPT PDF下界：465；数值差：85.5405405405405。**

**判定：通过。证据类型：原MPS与runner可追溯＋历史全局solver数值支持。**

直接求原MPS，审查全局ObjBound与终端日志，没有新人工数学归约。

**证明怎样成立：**

1. 保存的运行快照model.mps.gz与指定原MPS压缩及解压字节一致。三题runner代码AST相同，直接读模型、设置参数、读取.sol/.mst起点，然后调用optimize；无变量LB/UB修改、目标替换、附加约束或自定义callback。

2. 本题模型5840行、2884列，最小化、零目标常数，变量域与原模型一致。原模型加归档起点后的指纹与日志匹配，辅助确认Start没有被误判为fixing。配置为MIPFocus=2、Cuts=2、Presolve=2、Symmetry=2、DualReductions=0、Heuristics=0.05；32线程；有起点。

3. 代码读取ObjBound并写入result.json；与日志末尾best bound按打印精度一致。运行约3600秒后TIME_LIMIT，gap=42.6520%。这记录的是原问题全局数值下界，超时不证明最优，但可保留下界。约960是此次incumbent，550.54054才是全局下界；与旧PDF primal=930比较也不构成上下界矛盾。

**我实际核查了什么：** 已执行原输入/快照/JSON/日志逐字节对照并审查runner；此前模型读取与Start身份核对有执行记录。本次整理重读上述代码、参数和终端，不新求解。新增快照日志与本地历史相同，未当成第二次独立计算。

**范围与保留事项：** 按接受合理solver全局数值结果的标准通过。未独立核算全部内部cuts或分支树，也未进行商业数值复跑；API小数是数值记录，不是逐位精确认证。相对旧COPT PDF的提高不能归因为某个参数，也不是同预算性能优势的证明。

**关键出处：**

- 原runner快照 (source path: `docs/dual-bound-audit-2026-09-14/evidence/snapshots/euler4/gurobi-20260903-135908-06dcd3f6/run_gurobi.py`)
- 实际输入快照 (source path: `docs/dual-bound-audit-2026-09-14/evidence/snapshots/euler4/gurobi-20260903-135908-06dcd3f6/model.mps.gz`)
- 全局终端 (source path: `instances/nag/runs/gurobi-20260903-135908-06dcd3f6/solver.log`)
- API与参数 (source path: `instances/nag/runs/gurobi-20260903-135908-06dcd3f6/result.json`)
- 此前原模型加Start身份重建 (source path: `docs/dual-bound-audit-2026-09-14/checks/strict_round2_model_identity.json`)
