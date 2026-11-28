# 20道MIPLIB实例：下界证明校对结果与逐题证明链

整理日期：2026-09-14。本文汇总本任务此前实际审查、精确检查重放、文献核对及最近两题复查的结果。本次整理没有重新执行20题检查或启动商业优化。文中的“我核查了”指对应已保存的审查工作；执行记录另列，不能把材料中的verified标志当作证明。

采用用户明确的标准：已发表定理核对适用条件和迁移；归约必须证明覆盖任意原可行解或有成本不增替换；商业solver部分接受模型范围正确且合理的全局日志。独立精确证书、文献迁移和数值支持分别标注，不把三者混成一种证据。

20题均已完成审查并列出采用值。其中9题是本地精确组合/证书证明，2题是文献结果迁移，2题CVRP组合外部固定车数结果、模型证明与计算排除，其余7题含商业全局数值证据。19题按相应标准通过；minutedispatchstrategy按用户决定采用新数值界，但旧PDF可行值的冲突仍待核，不能说20题所有疑点都已消除。cmflsp通过限于约定的数值日志标准，原全局runner仍缺。

表中“旧COPT PDF下界”取证据包冻结的tmptxs67slf.pdf及case_index.json保存的dual列；不是GitHub上一版本下界，也不是当前MIPLIB最佳已知界。差值只做数值比较，不代表同硬件、同预算或因果性能优势。数值证据标“≈”，API完整数字为记录精度，不是严格逐位认证。五题fhnw使用修正精确值；两题graphdraw使用后续补全的新全局证书值。

|序号|实例|采用下界|旧COPT PDF下界|证据类型|结论|
|---:|---|---:|---:|---|---|
|1|[circ10-3](cases/circ10-3.zh.md)|242|141|文献计算结果迁移|通过|
|2|[a2864-99blp](cases/a2864-99blp.zh.md)|-257|-282.960474|严格文献定理迁移|通过|
|3|[ramos3](cases/ramos3.zh.md)|156|146.482178|本地精确组合证明＋全量有限核算|通过|
|4|[sorrell7](cases/sorrell7.zh.md)|-210|-223.02692|本地精确组合证明＋全量模型核算|通过|
|5|[cvrpb-n45k5vrpi](cases/cvrpb-n45k5vrpi.zh.md)|751|0|原MPS精确投影＋外部固定车数结果＋历史数值排除|通过|
|6|[cvrpa-n64k9vrpi](cases/cvrpa-n64k9vrpi.zh.md)|1401|0|原MPS精确投影＋外部结果＋数值排除＋精确大车数证书|通过|
|7|[fhnw-schedule-paira100](cases/fhnw-schedule-paira100.zh.md)|-15.113116512593401992|-23.8016842|本地精确分支对偶证书＋精确原MPS可行解|通过|
|8|[fhnw-schedule-paira200](cases/fhnw-schedule-paira200.zh.md)|-19.36996120464520581|-46.9081453|本地精确分支对偶证书＋精确原MPS可行解|通过|
|9|[fhnw-schedule-pairb200](cases/fhnw-schedule-pairb200.zh.md)|-19.36996120464520581|-51.5610835|本地精确分支对偶证书＋精确原MPS可行解|通过|
|10|[fhnw-schedule-paira400](cases/fhnw-schedule-paira400.zh.md)|-36.276966742368865136|-95.8844179|本地精确分支对偶证书＋精确原MPS可行解|通过|
|11|[fhnw-schedule-pairb400](cases/fhnw-schedule-pairb400.zh.md)|-36.276966742368865136|-98.8384308|本地精确分支对偶证书＋精确原MPS可行解|通过|
|12|[neos-3594536-henty](cases/neos-3594536-henty.zh.md)|≈401092|397821.689|严格结构归约＋历史两种solver数值闭合|通过|
|13|[minutedispatchstrategy](cases/minutedispatchstrategy.zh.md)|≈3109.9034777596576|3109.78686|原模型＋历史全局solver数值闭合；历史差异保留备注|采用新数值界；旧PDF差异待核|
|14|[graphdraw-mainerd](cases/graphdraw-mainerd.zh.md)|31882|31493.2257|本地精确几何投影＋四方向分支对偶证书|通过|
|15|[graphdraw-opmanager](cases/graphdraw-opmanager.zh.md)|58950|56741.4457|本地精确几何投影＋四方向分支对偶证书|通过|
|16|[cmflsp40-36-2-10](cases/cmflsp40-36-2-10.zh.md)|≈65928415.306808524|64134678.7|原模型身份重建＋历史全局solver数值支持|通过（数值标准；runner缺失保留）|
|17|[siena1](cases/siena1.zh.md)|≈10219502.195349596|10214130.1|原MPS与runner可追溯＋历史全局solver数值支持|通过|
|18|[neos-3355120-tarago](cases/neos-3355120-tarago.zh.md)|≈-11123832.676970437|-11712060.9|原MPS与runner可追溯＋历史全局solver数值支持|通过|
|19|[nag](cases/nag.zh.md)|≈550.5405405405405|465|原MPS与runner可追溯＋历史全局solver数值支持|通过|
|20|[sing11](cases/sing11.zh.md)|≈18853382.0323116|18776564.1|原MPS＋历史根节点全局solver数值支持|通过|

逐题完整证明链见完整报告 (source path: `docs/dual-bound-audit-2026-09-14/PROOF_REVIEW_20.zh.md`)。
