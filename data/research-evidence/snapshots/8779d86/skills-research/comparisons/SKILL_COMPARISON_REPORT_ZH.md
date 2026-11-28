# General、Primal 与 Dual Skill 的完整实验比较报告

报告日期：2026-09-20。覆盖同一组 20 个最小化 MIPLIB 实例，以及其中 18 个 Dual Skill 最终求解器 COPT 重放实例。

## 1. 结论与适用范围

现有证据支持的主要结论是：general skill 改善了多项 primal 结果和证明产出；专用 dual skill 在 Gurobi 下明显提高了多数实例的最终全局下界；专用 primal skill 在 graphdraw 与 r4l4 上进一步改善了 general 的解，但没有在整个样本上全面超过 general。三类 skill 的价值具有实例依赖性，也受搜索目标、投入预算、起始信息和数值验收标准影响。

主横向比较全部采用历史 **Gurobi** 结果，不选取 COPT/Gurobi 之间的逐题最大值。这里统一的是求解器家族：历史 Gurobi 小版本、线程与预算仍不完全一致，因此是可审计的历史描述性比较，不能当作仅改变 skill 的随机受控因果实验。COPT 部分仅比较已存在的 COPT 数据，单独列示。


| 比较（前者相对后者） | 指标 | 胜 / 平 / 负 | 解释 |
| --- | --- | --- | --- |
| general vs 不加研究 skill | 选定 P，绝对阈值 1e-7 | 11 / 9 / 0 | 20 题；包含 6 个 general 容差分层点 |
| general vs 不加研究 skill | 原问题全局 D | 8 / 0 / 12 | 20 题；D 越大越好 |
| general vs 不加研究 skill | 统一 symmetric gap | 9 / 0 / 11 | 20 题；gap 越小越好 |
| primal vs general | 选定 P，绝对阈值 1e-7 | 3 / 12 / 5 | 20 题原始数值统计；不可直接解释为有效可行解排名 |
| dual（Gurobi）vs general | 最强有效全局 D | 16 / 2 / 2 | 20 题；数值证据与独立认证证据分别标记 |
| dual（Gurobi）vs 不加研究 skill | 最强有效全局 D | 17 / 1 / 2 | 20 题历史比较 |
| dual COPT terminal vs 原 Gurobi | D 的精确存储数值 | 2 / 3 / 13 | 18 题；相同最终路线重放，主机和部分参数语义不同 |
| dual COPT vs 原 COPT（10h） | 同 COPT 家族的最终 D | 10 / 0 / 7 | 17 个有效配对；另 1 题原 COPT abort；模型与预算未完全匹配 |


最可靠的局部 primal 结论为：primal 在 graphdraw 上比 general 低 5，在 r4l4 上低 35,658；general 在 oparau 上比 primal 低约 0.6。两组精确证书闭合的实例均为 ns1456591 和 sandon，不能把“2 + 2”解释为 4 个不同问题被解决。

本报告不发布一个混合 P、D、证据强度和时间的“总冠军分数”。Primal Skill 未搜索全局 dual，相关字段应为空；Dual Skill 没有提供可与其余三组同口径排名的完整 primal 结果。缺失指标不能记为零，也不能判为失败。

## 2. 数据来源与实验身份

“不加 skill”指未采用本次结构研究 skill 的 AI 研究实验，仍包括结构分析、针对性试验和其他通用工具，并不等于默认求解器直接跑原始 MPS。General 的历史名称是 milp-structure-research。Primal 与 Dual 分别是 mip-primal-improve 和 mip-dual-improve。

用户提供的《请先阅读.md》相对链接在当前根目录下失效，本次在 worktrees/publish-primal-skill-20260920 下找到了对应完整发布材料。Dual 原实验顶层的 report_zh.md 属于旧 general 实验，本次明确未将它作为 dual 结果源。


| 组别 | 运行 ID / 权威结果 | 历史求解器 | 规模与目的 |
| --- | --- | --- | --- |
| 不加研究 skill | miplib20_controlled_20260911T1453CST；最后 4 题为 batch5_clean_20260913T0052CST | Gurobi 13.0.1 / 13.0.2 | 20 题综合研究 |
| general | controlled_miplib20_20260911_1451 | 主要 13.0.1；本地例外 13.0.2 | 20 题结构研究，兼顾 P / D / 证明 |
| primal | mip_primal_skill20_20260914T2328CST | Gurobi 13.0.2 | 20 题可行解改进 |
| dual 主实验 | miplib20_dual_skill_20260917T0231CST | Gurobi 13.0.2 | 20 题全局下界改进 |
| dual COPT 重放 | copt_replay_core/comparison.csv | COPT 8.0.4 | 18 条已选最终路线，仅重放末端 |
| 外部 COPT10h | 重放包内已转录截图显示值 | 版本未闭合 | 本次使用 18 题子集，17 个有效 D；名称匹配 |


模型身份核对通过：general、primal、dual 的 20 题压缩模型摘要逐题相同；不加 skill 的前后批次混合使用压缩或解压模型摘要，均与 primal 保存的相应摘要匹配。本次核对的是保存的 SHA-256 链及来源文件，未重新解压并散列全部原始 MPS。外部 COPT10h 缺少模型 SHA-256，不能纳入同样级别的身份核对。具体见 model_identity_audit.csv。

三个历史 skill 均有冻结版本。General：f8a09b104f0af3786b2e702f60dde3de7fd54a1aac581dff9bdd8a3325c84b4f；Primal：1bab6d94a097dcb4f0506a4b03120aee57fa9c829ca7250ed066fd7782feb341；Dual：61cc3bbe39f9b690ff6b0115cc7bb02475b786e6732af7de727b5b5280d16535。当前 skill 的 COPT-first 策略是后来修订，不代表上述历史实验用的是 COPT。

## 3. 比较规则

全部为最小化：可行目标 P 越小越好，原问题全局下界 D 越大越好。保留原符号、目标尺度和常数。读取数值时使用十进制字符串及有理数运算，不先转成 binary64；展示表中 † 表示为阅读而缩略的大数，精确词法保存在 CSV 中。

主要历史胜平负使用绝对目标差阈值 1e-7，与已有 general 对照口径一致。另提供 max(1e-7, 1e-9 × max(1, |a|, |b|)) 的尺度敏感性表。这只是“数值差是否可区分”的分析阈值，不是可行性容差，更不是数学证明。

统一 gap = (P − D) / max(1, |P|, |D|)，在 P ≥ D 时计算；若缺少任一端或出现 P < D，则单列原因，不取绝对值掩盖矛盾。本报告的百分比 gap 与某些求解器采用 |P| 作分母的日志 gap 不同，不直接混用。

P 的有效性看原始 MPS witness、行残差、界违反、整数违反与接受阈值；D 的有效性看原问题全局作用域与回映射。受限邻域最优值不是原问题全局 D，cutoff 不可行结果要有全局排除论证及格点/目标恢复规则。已保存验证结论按其原有证据层级使用，本次未重新执行所有 witness 或证书验证器。

## 4. General Skill 与不加研究 Skill

### 4.1 逐题结果

下表 P/D 都取各自历史最终记录；“G 容差点”表示 general 的选定 P 属于容差分层，不可当作统一严格验收的 incumbent。


| 实例 | 无 skill P | General P | G 容差点 | 无 skill D | General D |
| --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 68609.5 | 68595.5 | 否 | 36415.8465747 | 36159.784210526326 |
| polygonpack4-10 | -53594508.70758318 | -53594508.70758325 | 是 | -93676649.5393 | -93676450.23559369 |
| scpm1 | 537 | 537 | 否 | 415 | 414 |
| ger50-17-trans-dfn-3t | 3969.433399999997 | 3969.433399999999 | 否 | 3917.155362335 | 3929.073502371996 |
| eva1aprime6x6opt | -18.100995280293148 | -18.101002981361386 | 是 | -239.4227696265 | -495.3702539490355 |
| cmflsp60-36-2-6 | 73891245.64760005 | 73891244.22159792 | 是 | 73188341.59842 | 71322258.264677 |
| r4l4-02-tree-bounds-50 | 499110528 | 499097063 | 否 | 480648435.4129 | 479452299.6156765 |
| sct1 | -187.52764944960393 | -187.52765083903063 | 是 | -200.2450490980 | -201.483830038592 |
| shipsched | 111919.9869111547 | 111919.8337342348 | 是 | 81014.60455187 | 79152.37747691161 |
| rocII-8-11 | -8.739844934961763 | -8.739845027008393 | 是 | -11.8377922287 | -11.854388559168083 |
| ns1856153 | 34.16347439886857 | 34.01697312588408 | 否 | 0.003362513402564 | 28.900000000000006 |
| dc1l | 1758647.6800999984 | 1758647.6801 | 否 | 1749186.534225 | 1748341.9142596035 |
| neos-5221106-oparau | 52.669999994631496 | 52.07 | 否 | 0.0 | 42.54 |
| zeil | 1081.3585000000078 | 1081.3585 | 否 | 815.3797428765 | 833.8312541332446 |
| cdma | -2.296609568000e+16 † | -2.477847840000e+16 † | 否 | -3.176344800000e+16 † | -6.382890198083e+16 † |
| ns1456591 | 988.1412834399998 | 988.14128344 | 否 | 473.415027263 | 988.14128344 |
| seqsolve1 | 4279 | 4277 | 否 | 4272 | 4269 |
| stockholm | 129 | 122 | 否 | 106 | 104 |
| supportcase22 | 110 | 110 | 否 | 1.4000000000000001 | 6.0 |
| neos-3682128-sandon | 34666770 | 34666770 | 否 | 21672926.242906883 | 34666770 |


### 4.2 结果解释

选定 P 的历史数值统计是 general 11 胜、9 平、0 负。移除 general 的 6 个容差分层实例后，剩余 14 题为 7 胜、7 平、0 负；这是排除敏感实例的结果，仍不是新做过统一 witness 验收的严格排名。6 题为 polygonpack4-10、eva1aprime6x6opt、cmflsp60-36-2-6、sct1、shipsched、rocII-8-11。

相对各自冻结公共记录，general 报告 4 个新严格 primal 改善：graphdraw、r4l4、ns1856153、oparau；不加研究 skill 为 2 个。General 还得到 ns1456591 与 sandon 的精确闭合，不加研究 skill 为 0 个。这里的“新”仅相对该实验冻结记录，不表示已被官方收录或全球首次发现。

全局 D 的结果反而为 general 8 胜、12 负，统一 gap 为 9 胜、11 负。因此 general 的可行解、结构化求解与证明产出有进展，但不能据此声称下界或剩余 gap 全面改善。一个直观例子是 graphdraw：P 从 68609.5 改善为 68595.5，而 D 从 36415.8465747 降为 36159.784210526326，最终统一 gap 略变差。这体现了有限预算内任务重心不同。

## 5. General 与 Primal Skill：上界比较

### 5.1 逐题 P 与原始数值判定

胜负方向为 primal 相对 general，阈值 1e-7。此列用于如实展示数值，解释列决定它是否能支持有效改善结论。


| 实例 | General P | Primal P | 原始数值 | 证据解释 |
| --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 68595.5 | 68590.5 | 胜 | Primal 低 5；保存的行/整数残差为 0。 |
| polygonpack4-10 | -53594508.70758325 | -53594508.707583256 | 平 | 差约 6e-9，同一容差层；不计新离散改善。 |
| scpm1 | 537 | 537.0 | 平 | 均为 537。 |
| ger50-17-trans-dfn-3t | 3969.433399999999 | 3969.4334 | 平 | 约 1e-12 差异；同值。 |
| eva1aprime6x6opt | -18.101002981361386 | -18.100996765491708 | 负 | General 选定 P 是容差点；严格固定模式参考不同，不能直接定优劣。 |
| cmflsp60-36-2-6 | 73891244.22159792 | 73891245.26398355 | 负 | 两组验收层不统一；general 严格参考为 73891245.64760002。 |
| r4l4-02-tree-bounds-50 | 499097063 | 499061405.0 | 胜 | Primal 低 35658；保存的行/整数残差为 0。 |
| sct1 | -187.52765083903063 | -187.52765083903063 | 平 | 相同容差点；general 严格修复参考 -187.52764944960396。 |
| shipsched | 111919.8337342348 | 111919.99954622652 | 负 | General 选定 P 为容差点，严格参考 111920；不宜数值直排。 |
| rocII-8-11 | -8.739845027008393 | -8.739844934961763 | 平 | 差 9.204663e-8；general 1e-9 witness 与 primal 点相同。 |
| ns1856153 | 34.01697312588408 | 34.01697312588409 | 平 | 约 1e-14 差异；同值。 |
| dc1l | 1758647.6801 | 1758647.6800999984 | 平 | 约 1.6e-9 差异；同值。 |
| neos-5221106-oparau | 52.07 | 52.66999999999962 | 负 | General 低约 0.6，历史局部优势清楚。 |
| zeil | 1081.3585 | 1081.3584999996644 | 平 | 约 3.36e-10 差异；同值。 |
| cdma | -2.477847840000e+16 † | -2.477847840000e+16 † | 负 | 绝对差 5.9324，但目标约 2.48e16；尺度敏感性判平，不作明确胜负。 |
| ns1456591 | 988.14128344 | 988.1403051801293 | 胜 | Primal 低于已证最优值约 0.00097826；不能计有效胜出。 |
| seqsolve1 | 4277 | 4277.0 | 平 | 均为 4277。 |
| stockholm | 122 | 122.0 | 平 | 均为 122。 |
| supportcase22 | 110 | 110.0 | 平 | 均为 110。 |
| neos-3682128-sandon | 34666770 | 34666770.0 | 平 | 相同值 34666770；primal 本轮未搜索精确证明。 |


### 5.2 可以下什么结论

原始数值为 primal 3 胜、12 平、5 负；尺度敏感性阈值下变为 3 胜、13 平、4 负，仅 cdma 转为平。两套统计都保留了 ns1456591 的“数字更小”，所以都不能称为严格可行解排名。

保守地排除 6 个 general 容差分层实例，再排除 cdma 大尺度差异和 ns1456591 与精确最优值矛盾，共排除 8 题。剩余 12 题按保存证据和 1e-7 阈值为 primal **2 胜、9 平、1 负**。这是可解释的历史子集，不是完整 20 题已统一复核结论；2 胜是 graphdraw 与 r4l4，1 负是 oparau。

Primal 的运行内统计为：20/20 保存数值验证后的解，6 个实例发生共 13 次 primal 更新，其中 4 个被原报告归类为有意义改进，另有数值 polishing 等路线。这些是相对 primal 本轮起点的进展，分母与“相对 general 最终值”的比较不同。Primal 相对不加 skill 的原始 P 为 10 胜、9 平、1 负，唯一数值较差的是 shipsched，同样受容差分层影响。

ns1456591 是必须保留的异常：general/dual 精确原问题最优值为 988.14128344，而 primal 保存的数值点为 988.1403051801293，其近 1e-6 的可行性违反足以解释低于精确最优值。不能将其作为更好的合法 incumbent，也不能把与精确 D 的负 gap 截成零。

## 6. General 与 Dual Skill：下界比较

### 6.1 Gurobi 下的最终全局界

本表使用 dual 的 strongest_accepted_dual；数值最佳与独立认证最佳另有完整 CSV 字段。最后一列是脱离原求解器搜索树可核验的独立认证层；它可以比数值界弱，空缺表示没有该层证据。ns1856153 的精确认证实质为 7936/707，源 summary 的十进制只是显示值。


| 实例 | General D | Dual Gurobi D | Dual 相对 General | 独立认证 D |
| --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 36159.784210526326 | 53510.5 | 胜 | 35762.0 |
| polygonpack4-10 | -93676450.23559369 | -76521127.37712 | 胜 | — |
| scpm1 | 414 | 416 | 胜 | 414 |
| ger50-17-trans-dfn-3t | 3929.073502371996 | 3934.3152 | 胜 | — |
| eva1aprime6x6opt | -495.3702539490355 | -96.70380539695806 | 胜 | — |
| cmflsp60-36-2-6 | 71322258.264677 | 73054818.85442139 | 胜 | — |
| r4l4-02-tree-bounds-50 | 479452299.6156765 | 483755247.8932753 | 胜 | 476622475 |
| sct1 | -201.483830038592 | -199.81870652161473 | 胜 | — |
| shipsched | 79152.37747691161 | 85777.6824670317 | 胜 | 0 |
| rocII-8-11 | -11.854388559168083 | -11.82 | 胜 | -12 |
| ns1856153 | 28.900000000000006 | 32.6971654879775 | 胜 | 7936/707 |
| dc1l | 1748341.9142596035 | 1748926.03079 | 胜 | — |
| neos-5221106-oparau | 42.54 | 24.71937119987213 | 负 | 15.11 |
| zeil | 833.8312541332446 | 817.284526478749 | 负 | 813.5094878037870948029898… |
| cdma | -6.382890198083e+16 † | -2.700669263025e+16 † | 胜 | -6.382890201000e+16 † |
| ns1456591 | 988.14128344 | 988.14128344 | 平 | 988.14128344 |
| seqsolve1 | 4269 | 4275.0 | 胜 | 3737.0 |
| stockholm | 104 | 106.0 | 胜 | 87 |
| supportcase22 | 6.0 | 6.4 | 胜 | 6.0 |
| neos-3682128-sandon | 34666770 | 34666770 | 平 | 34666770 |


### 6.2 结果与机制

Dual 比 general 为 16 强、2 平、2 弱。相同的两题为精确闭合 ns1456591、sandon；较弱的是 oparau（24.71937119987213 vs 42.54）与 zeil（817.284526478749 vs 833.8312541332446）。Dual 比不加研究 skill 为 17 强、1 平、2 弱：平的是 stockholm，弱的是 cmflsp60-36-2-6 与 dc1l。专用 dual 也没有在所有实例上支配历史综合研究。

Dual 主实验相对各自 300 秒原始 Gurobi 数值基线，20/20 有数值改善，共 109 次被接受；9/20 的独立认证序列有改善，共 51 次。最终 14/20 有独立认证值，6/20 没有；“最终有证书”与“本轮证书数值有改善”是不同指标。两个精确闭合使 P 与 D 在原始 MPS 上一致。

这些 dual 结果不能概括成“直接把 MPS 丢给 Gurobi”。流程包括：读取原 MPS、审计目标与变量域、300 秒探测、推导松弛/投影/有效割/对称性或 cutoff 排除、验证模型映射、调用求解器、恢复到原目标空间、记录数值和独立认证两条证据轨迹。最终很多最强界依赖 Gurobi 浮点搜索，但被求解的模型及原问题界转移经过结构工作。也有路线在原模型上添加全局有效强化，具体方法随题而异。

结构贡献清楚的例子包括：graphdraw 的分量投影与全局有效割；polygon 的冲突松弛；ns1856153 的连通性投影；scpm1 的 cutoff 不可行与目标格点；ns1456591 的路线投影/完整 DP 与原 MPS lift；sandon 的有限状态/配置结构与精确有理证书。证明后处理本身不能把浮点树变成独立精确树证明。

Gurobi 对最强数值界的贡献确实重要，但现有实验没有同一预算下“原模型长跑 / 同一结构模型 / 多求解器全流程”的完整消融，无法把优势量化分解为 skill 百分之几、solver 百分之几。COPT 重放进一步说明同一结构路线的末端结果对 backend 敏感，详见第 8 节。

## 7. Gap 与上下界互补性

下面同时展示无 skill/general 各自运行的 gap，以及“primal 最终 P + dual Gurobi 最终 D”的事后组合。组合列不是任何一组独立得到的结果，也不是一次 150 分钟实验；其搜索来自两次每题约 150 分钟运行，模型设计和证据整理另计。对含容差点的行只作数值诊断，不宣称统一严格可行 gap。


| 实例 | 无 skill gap % | General gap % | Primal + Dual 事后 gap % | 组合状态 |
| --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 46.923026 | 47.285486 | 21.985552 | 事后组合，非独立运行 |
| polygonpack4-10 | 42.787761 | 42.787639 | 29.961162 | 数值诊断；P 容差分层 |
| scpm1 | 22.718808 | 22.905028 | 22.532588 | 事后组合，非独立运行 |
| ger50-17-trans-dfn-3t | 1.317015 | 1.016767 | 0.884716 | 事后组合，非独立运行 |
| eva1aprime6x6opt | 92.439735 | 96.345965 | 81.282022 | 数值诊断；P 容差分层 |
| cmflsp60-36-2-6 | 0.951268 | 3.476712 | 1.131970 | 数值诊断；P 容差分层 |
| r4l4-02-tree-bounds-50 | 3.698999 | 3.936061 | 3.066989 | 事后组合，非独立运行 |
| sct1 | 6.350918 | 6.926699 | 6.151104 | 数值诊断；P 容差分层 |
| shipsched | 27.613819 | 29.277613 | 23.358039 | 数值诊断；P 容差分层 |
| rocII-8-11 | 26.169975 | 26.273338 | 26.058841 | 数值诊断；P 容差分层 |
| ns1856153 | 99.990158 | 15.042412 | 3.879850 | 事后组合，非独立运行 |
| dc1l | 0.537978 | 0.586005 | 0.552791 | 事后组合，非独立运行 |
| neos-5221106-oparau | 100.000000 | 18.302285 | 53.067455 | 事后组合，非独立运行 |
| zeil | 24.596723 | 22.890396 | 24.420576 | 事后组合，非独立运行 |
| cdma | 27.696465 | 61.179845 | 8.250600 | 事后组合，非独立运行 |
| ns1456591 | 52.090350 | 0.000000 | — | P < 精确 D，排除 |
| seqsolve1 | 0.163590 | 0.187047 | 0.046762 | 事后组合，非独立运行 |
| stockholm | 17.829457 | 14.754098 | 13.114754 | 事后组合，非独立运行 |
| supportcase22 | 98.727273 | 94.545455 | 94.181818 | 事后组合，非独立运行 |
| neos-3682128-sandon | 37.482130 | 0.000000 | 0.000000 | 事后组合，非独立运行 |


19 题可以按已报告 P/D 算出非负组合数值，ns1456591 因 P < D 排除。若改用其已有精确可行解 988.14128344，可得到精确零 gap，但这属于显式更换 P 来源，不能伪装成 primal 本轮证明。Sandon 数值吻合已有精确闭合，不新增一个被解决的实例。

General 在 oparau、zeil 的 D 更强，说明未来组合策略有保留综合结构路线的价值。本报告未将这两题替换后再宣传为“dual skill 独立结果”，所有组别保持原始最终值。

## 8. Dual COPT 与原 COPT 比较，以及 Gurobi 重放诊断

### 8.1 Dual COPT vs 原 COPT（10 小时基准）

这里“原 COPT”指此前提供并已转录核对的 COPT 10 小时基准表；“Dual COPT”指 18 个最终结构模型在 COPT 8.0.4 上的末端重放。它不同于“不加研究 skill 的 AI + Gurobi”组。原 COPT 的具体版本尚未确认，所以这里匹配的是 COPT 家族。

**结果：18 个重放实例中，Dual COPT 更强 10 个、相同 0 个、更弱 7 个，1 个无法配对；有效配对胜率为 10/17 = 58.82%。** cdma 原 COPT 在 0.1 秒 abort，没有有效下界，不计作 Dual COPT 胜出。两题精确闭合实例没有运行 COPT terminal，不纳入分母。


| 实例 | 原 COPT D | Dual COPT D | D 改善量（后者−前者） | Dual COPT 判定 | 末端时限秒 |
| --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 36314.1643 | 53513.5 | 17199.3357 | 强 | 1800 |
| polygonpack4-10 | -93676573.4 | -76521127.37712 | 17155446.02288 | 强 | 60 |
| scpm1 | 415.555435 | 416 | 0.444565 | 强 | 1800 |
| ger50-17-trans-dfn-3t | 3831.36744 | 3804.3084 | -27.05904 | 弱 | 1800 |
| eva1aprime6x6opt | -140.895641 | -495.3861144006825 | -354.4904734006825 | 弱 | 2400 |
| cmflsp60-36-2-6 | 72075510.1 | 73054377.92989132 | 978867.82989132 | 强 | 1080 |
| r4l4-02-tree-bounds-50 | 478217938 | 479851927.2511892 | 1633989.2511892 | 强 | 3000 |
| sct1 | -202.560756 | -203.6909587469025 | -1.1302027469025 | 弱 | 3600 |
| shipsched | 67029.7019 | 65764.27180253016 | -1265.43009746984 | 弱 | 2550 |
| rocII-8-11 | -11.889881 | -11.8200000000000002842170… | 0.069880999999999715782905… | 强 | 1500 |
| ns1856153 | 0 | 18.500000000000004 | 18.500000000000004 | 强 | 2200 |
| dc1l | 1751049.95 | 1748766.82965 | -2283.12035 | 弱 | 800 |
| neos-5221106-oparau | 0 | 24.672961932591758 | 24.672961932591758 | 强 | 1500 |
| zeil | 834.502247 | 820.6945892684043 | -13.8076577315957 | 弱 | 2400 |
| cdma | — | -4.779538473995e+16 † | — | — | 900 |
| seqsolve1 | 4268.52039 | 4256 | -12.52039 | 弱 | 1200 |
| stockholm | 93.5364881 | 94 | 0.4635119 | 强 | 900 |
| supportcase22 | 0.88353308 | 6.4 | 5.51646692 | 强 | 600 |


更强的 10 题：graphdraw-grafo2、polygonpack4-10、scpm1、cmflsp60-36-2-6、r4l4-02-tree-bounds-50、rocII-8-11、ns1856153、neos-5221106-oparau、stockholm、supportcase22。

更弱的 7 题：ger50-17-trans-dfn-3t、eva1aprime6x6opt、sct1、shipsched、dc1l、zeil、seqsolve1。


差值为原始目标单位，正值表示全局下界加强。所有非 abort 的原 COPT 配对行记录时间为 36000 秒；Dual COPT 列为末端 arm 时限，不是完整 skill 研究时间。不同题的目标尺度不同，不能把这些绝对改善量求和作为总收益。完整精确值与配对状态另存 dual_copt_vs_original_copt.csv。

### 8.2 与其他 Skill 的关系及 backend 重放

当前没有 general-COPT 和 primal-COPT 的完整 20 题历史主实验。因此现有数据不能完成 COPT 内 general / primal / dual 三组横向比较。可做的同 COPT 比较是：Dual 冻结路线的 COPT terminal 与外部 COPT10h 显示界。它是低证据等级的辅助对照，因为截图缺版本、硬件、模型摘要及完整日志，且预算不同。

下表前两列 backend 结果用于回答“只换最后 solver 后怎样”；COPT10h 列用于同 COPT 的历史显示值对照。两个精确闭合实例按重放协议排除，不把它们补进 COPT 组。


| 实例 | terminal 时限秒 | 原 Gurobi D | COPT terminal D | COPT vs Gurobi（精确） | COPT10h D |
| --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 1800 | 53510.5 | 53513.5 | 强 | 36314.1643 |
| polygonpack4-10 | 60 | -76521127.37712 | -76521127.37712 | 平 | -93676573.4 |
| scpm1 | 1800 | 416 | 416 | 平 | 415.555435 |
| ger50-17-trans-dfn-3t | 1800 | 3934.3152 | 3804.3084 | 弱 | 3831.36744 |
| eva1aprime6x6opt | 2400 | -96.70380539695806 | -495.3861144006825 | 弱 | -140.895641 |
| cmflsp60-36-2-6 | 1080 | 73054818.85442139 | 73054377.92989132 | 弱 | 72075510.1 |
| r4l4-02-tree-bounds-50 | 3000 | 483755247.8932753 | 479851927.2511892 | 弱 | 478217938 |
| sct1 | 3600 | -199.81870652161473 | -203.6909587469025 | 弱 | -202.560756 |
| shipsched | 2550 | 85777.6824670317 | 65764.27180253016 | 弱 | 67029.7019 |
| rocII-8-11 | 1500 | -11.82 | -11.8200000000000002842170… | 弱 | -11.889881 |
| ns1856153 | 2200 | 32.6971654879775 | 18.500000000000004 | 弱 | 0 |
| dc1l | 800 | 1748926.03079 | 1748766.82965 | 弱 | 1751049.95 |
| neos-5221106-oparau | 1500 | 24.71937119987213 | 24.672961932591758 | 弱 | 0 |
| zeil | 2400 | 817.284526478749 | 820.6945892684043 | 强 | 834.502247 |
| cdma | 900 | -2.700669263025e+16 † | -4.779538473995e+16 † | 弱 | 不可用：abort |
| seqsolve1 | 1200 | 4275 | 4256 | 弱 | 4268.52039 |
| stockholm | 900 | 106 | 94 | 弱 | 93.5364881 |
| supportcase22 | 600 | 6.4 | 6.4 | 平 | 0.88353308 |


COPT 对原 Gurobi strongest 按精确存储数值为 2 强、3 平、13 弱。若采用主表的绝对阈值 1e-7，则为 2 强、4 平、12 弱；变化来自 rocII-8-11 的 binary64 cutoff 值与十进制 -11.82 相差约 2.84e-16。不要把两种阈值下的计数混写。

COPT terminal 相对外部 COPT10h 在 18 题中为 10 强、7 弱、1 不可用，cdma 的 abort 与 ±1e20 sentinel 被排除。不能把“更短 terminal 时间取得更好显示界”解释为确定加速比：terminal 模型来自前期 Gurobi 研究，且历史基准缺模型/资源核对。前期模型搜索成本不能当作免费。

12 个被保留的独立认证 fallback 均未超过相应 COPT terminal，所以本次 replacement strongest 全部来自 COPT 末端；没有悄悄保留原 Gurobi 数值界。COPT 更强的 graphdraw 与 zeil 也不能与原 Gurobi 其余结果拼成一个虚构的单 solver 结果组。

Graphdraw 有特别的数值敏感性：COPT 原始界 53513.00000000001 经 0.5 格点向上取整成为 53513.5。原始值只略高于格点，这 0.5 的最后一跳依赖浮点界可信度；本报告保留历史接受值，并同时保留原始值与规则，不将它升级为独立精确证明。即使只看约 53513 的原始数值，也高于原 Gurobi 53510.5，但严格保证仍需要数值误差控制或可复核证书。

重放固定最终模型、逐题 terminal-arm 时限、8 线程和回映射；主机由主要 euler4（Xeon 8358 / Ubuntu 20.04）变为 altman（Xeon 8469C / Ubuntu 22.04），求解器和部分参数语义一并改变，且路线在 Gurobi 驱动下筛选。由此不能推导一般意义上的 Gurobi 比 COPT 更强，也不是同机对称调参 benchmark。

## 8A. 新增：两种 Skill 最优组合与 Gurobi、COPT 的 Gap 比较

本节回答两个组合问题：组合 A 从 general、primal、dual 三类 skill 中取最低有效 P 和最高有效 D；组合 B 仅从 primal、dual 两类 skill 中选择。主表按照“已有结果最好”纳入 dual 的 Gurobi 和 COPT terminal，另列 Gurobi-only 敏感性统计。两种组合都是事后包络，不是任何单次 skill 运行，也不是单一求解器组的实验成绩。

Primal skill 未搜索 D，不将空值填零。Dual 的两个精确闭合记录包含原 MPS 精确可行解 lift，因此 ns1456591 与 sandon 的精确 P 可以进入两种组合。ns1456591 的 primal skill 候选 988.1403051801293 小于已证最优值，被排除；使用 988.14128344 的精确可行解。这一来源变更显式保存在 CSV 中。其余 P 仍按历史数值验收层使用，本次未重新统一验证，不能将全部组合 gap 升级为严格认证 gap。

Gurobi 基准沿用“不加研究 skill 的 AI + Gurobi”20 题结果，**不是新增的原 MPS 纯 Gurobi 固定时限试验**。COPT 基准为原 COPT 10 小时表，用其各自 P 和 D 重算 gap。±1e20 与 abort 视为缺失，不当作数值。胜平负采用 gap fraction 差阈值 1e-9（等于 1e-7 个百分点）；平均改善仅在双方 gap 均可用的相同子集上计算，不将缺失计零。

### 8A.1 汇总


| 组合 | 取值范围 | 比较基准 | gap 更小 / 相同 / 更大 | 无法比较 | 平均 gap 减少（百分点） |
| --- | --- | --- | --- | --- | --- |
| 三个 skill 最优组合 | 所有已存在 backend | 不加研究 skill / Gurobi | 18 / 0 / 2 | 0 | 17.622885 |
| 三个 skill 最优组合 | 所有已存在 backend | 原 COPT 10h | 16 / 0 / 1 | 3 | 24.271846 |
| 三个 skill 最优组合 | 仅 Gurobi 及独立证书 | 不加研究 skill / Gurobi | 18 / 0 / 2 | 0 | 17.622667 |
| 三个 skill 最优组合 | 仅 Gurobi 及独立证书 | 原 COPT 10h | 16 / 0 / 1 | 3 | 24.271589 |
| primal + dual 最优组合 | 所有已存在 backend | 不加研究 skill / Gurobi | 18 / 0 / 2 | 0 | 15.823879 |
| primal + dual 最优组合 | 所有已存在 backend | 原 COPT 10h | 16 / 0 / 1 | 3 | 24.200378 |
| primal + dual 最优组合 | 仅 Gurobi 及独立证书 | 不加研究 skill / Gurobi | 18 / 0 / 2 | 0 | 15.807893 |
| primal + dual 最优组合 | 仅 Gurobi 及独立证书 | 原 COPT 10h | 16 / 0 / 1 | 3 | 24.181571 |


### 8A.2 三个 skill 最优组合：逐题结果

百分比列统一使用 (P−D)/max(1,|P|,|D|)。来源列依次为 P 来源、D 来源；大数缩略只影响显示。


| 实例 | 组合 P | 组合 D | P / D 来源 | 组合 gap % | Gurobi 基准 gap % | 原 COPT gap % |
| --- | --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 68590.5 | 53513.5 | primal skill / dual skill COPT terminal | 21.981178 | 46.923026 | 66.972561 |
| polygonpack4-10 | -53594508.707583256 | -76521127.37712 | primal skill / dual skill Gurobi; dual skill COPT terminal | 29.961162 | 42.787761 | 44.664053 |
| scpm1 | 537.0 | 416 | primal skill; general skill / dual skill Gurobi; dual skill COPT terminal | 22.532588 | 22.718808 | 34.038820 |
| ger50-17-trans-dfn-3t | 3969.433399999999 | 3934.3152 | general skill / dual skill Gurobi | 0.884716 | 1.317015 | 11.982609 |
| eva1aprime6x6opt | -18.101002981361386 | -96.70380539695806 | general skill / dual skill Gurobi | 81.282016 | 92.439735 | 101.217109 |
| cmflsp60-36-2-6 | 73891244.22159792 | 73054818.85442139 | general skill / dual skill Gurobi | 1.131968 | 0.951268 | 3.245014 |
| r4l4-02-tree-bounds-50 | 499061405.0 | 483755247.8932753 | primal skill / dual skill Gurobi | 3.066989 | 3.698999 | 6.709762 |
| sct1 | -187.52765083903063 | -199.81870652161473 | primal skill; general skill / dual skill Gurobi | 6.151104 | 6.350918 | 15.668547 |
| shipsched | 111919.8337342348 | 85777.6824670317 | general skill / dual skill Gurobi | 23.357925 | 27.613819 | 48.635455 |
| rocII-8-11 | -8.739845027008393 | -11.82 | general skill / dual skill Gurobi | 26.058841 | 26.169975 | 60.264823 |
| ns1856153 | 34.01697312588408 | 32.6971654879775 | general skill / dual skill Gurobi | 3.879850 | 99.990158 | 100.000000 |
| dc1l | 1758647.6800999984 | 1748926.03079 | primal skill / dual skill Gurobi | 0.552791 | 0.537978 | 0.508531 |
| neos-5221106-oparau | 52.07 | 42.54 | general skill / general skill Gurobi | 18.302285 | 100.000000 | — |
| zeil | 1081.3584999996644 | 833.8312541332446 | primal skill / general skill Gurobi | 22.890396 | 24.596723 | 38.799674 |
| cdma | -2.477847840000e+16 † | -2.700669263025e+16 † | general skill / dual skill Gurobi | 8.250600 | 27.696465 | — |
| ns1456591 | 988.14128344 | 988.14128344 | general skill; dual skill exact feasible lift / dual skill Gurobi; general skill Gurobi | 0.000000 | 52.090350 | 64.846988 |
| seqsolve1 | 4277.0 | 4275.0 | primal skill; general skill / dual skill Gurobi | 0.046762 | 0.163590 | 2.344535 |
| stockholm | 122.0 | 106.0 | primal skill; general skill / dual skill Gurobi | 13.114754 | 17.829457 | 31.725191 |
| supportcase22 | 110.0 | 6.4 | primal skill; general skill / dual skill Gurobi; dual skill COPT terminal | 94.181818 | 98.727273 | — |
| neos-3682128-sandon | 34666770.0 | 34666770 | primal skill; general skill; dual skill exact feasible lift / dual skill Gurobi; general skill Gurobi | 0.000000 | 37.482130 | 37.890750 |


### 8A.3 primal + dual 最优组合：逐题结果

百分比列统一使用 (P−D)/max(1,|P|,|D|)。来源列依次为 P 来源、D 来源；大数缩略只影响显示。


| 实例 | 组合 P | 组合 D | P / D 来源 | 组合 gap % | Gurobi 基准 gap % | 原 COPT gap % |
| --- | --- | --- | --- | --- | --- | --- |
| graphdraw-grafo2 | 68590.5 | 53513.5 | primal skill / dual skill COPT terminal | 21.981178 | 46.923026 | 66.972561 |
| polygonpack4-10 | -53594508.707583256 | -76521127.37712 | primal skill / dual skill Gurobi; dual skill COPT terminal | 29.961162 | 42.787761 | 44.664053 |
| scpm1 | 537.0 | 416 | primal skill / dual skill Gurobi; dual skill COPT terminal | 22.532588 | 22.718808 | 34.038820 |
| ger50-17-trans-dfn-3t | 3969.4334 | 3934.3152 | primal skill / dual skill Gurobi | 0.884716 | 1.317015 | 11.982609 |
| eva1aprime6x6opt | -18.100996765491708 | -96.70380539695806 | primal skill / dual skill Gurobi | 81.282022 | 92.439735 | 101.217109 |
| cmflsp60-36-2-6 | 73891245.26398355 | 73054818.85442139 | primal skill / dual skill Gurobi | 1.131970 | 0.951268 | 3.245014 |
| r4l4-02-tree-bounds-50 | 499061405.0 | 483755247.8932753 | primal skill / dual skill Gurobi | 3.066989 | 3.698999 | 6.709762 |
| sct1 | -187.52765083903063 | -199.81870652161473 | primal skill / dual skill Gurobi | 6.151104 | 6.350918 | 15.668547 |
| shipsched | 111919.99954622652 | 85777.6824670317 | primal skill / dual skill Gurobi | 23.358039 | 27.613819 | 48.635455 |
| rocII-8-11 | -8.739844934961763 | -11.82 | primal skill / dual skill Gurobi | 26.058841 | 26.169975 | 60.264823 |
| ns1856153 | 34.01697312588409 | 32.6971654879775 | primal skill / dual skill Gurobi | 3.879850 | 99.990158 | 100.000000 |
| dc1l | 1758647.6800999984 | 1748926.03079 | primal skill / dual skill Gurobi | 0.552791 | 0.537978 | 0.508531 |
| neos-5221106-oparau | 52.66999999999962 | 24.71937119987213 | primal skill / dual skill Gurobi | 53.067455 | 100.000000 | — |
| zeil | 1081.3584999996644 | 820.6945892684043 | primal skill / dual skill COPT terminal | 24.105226 | 24.596723 | 38.799674 |
| cdma | -2.477847840000e+16 † | -2.700669263025e+16 † | primal skill / dual skill Gurobi | 8.250600 | 27.696465 | — |
| ns1456591 | 988.14128344 | 988.14128344 | dual skill exact feasible lift / dual skill Gurobi | 0.000000 | 52.090350 | 64.846988 |
| seqsolve1 | 4277.0 | 4275.0 | primal skill / dual skill Gurobi | 0.046762 | 0.163590 | 2.344535 |
| stockholm | 122.0 | 106.0 | primal skill / dual skill Gurobi | 13.114754 | 17.829457 | 31.725191 |
| supportcase22 | 110.0 | 6.4 | primal skill / dual skill Gurobi; dual skill COPT terminal | 94.181818 | 98.727273 | — |
| neos-3682128-sandon | 34666770.0 | 34666770 | primal skill; dual skill exact feasible lift / dual skill Gurobi | 0.000000 | 37.482130 | 37.890750 |


原 COPT 无法形成有限 gap 的实例：neos-5221106-oparau、cdma、supportcase22。相应格留空，不能默认组合胜出。

两组组合相对 Gurobi 基准的 gap 较大实例均为 cmflsp60-36-2-6、dc1l；相对原 COPT 的 gap 较大实例均为 dc1l。两组胜负数量相同，但逐题 gap 和平均改善不同，不能因此视为同一结果。


### 8A.4 解释边界与复算

组合 A 的候选集合包含组合 B，因此在同一有效性筛选和 backend 范围内，A 的 gap 不大于 B 是集合包含关系所保证的，不能单独证明 general 在同预算下更高效。两组组合都利用多次运行的累计搜索与事后选择；尤其 dual COPT 重放复用了前期 Gurobi 选出的结构路线，不可只用 terminal 时限与原 COPT 10 小时算加速比。

仅 Gurobi 的两组对照保留了主报告的同求解器家族口径。主组合中如果 D 来源为 COPT，必须按混合 backend 包络解读，不能称为纯 Gurobi 或纯 COPT skill 运行。COPT 原基准仍只有名称层模型匹配；预算、硬件和验证层级限制继续适用。

完整 80 行结果（两组组合 × 两种 backend 范围 × 20 题）、原始候选排除、每个边界的来源、相对两个基准的逐题百分点变化，见 skill_portfolio_gap_comparison.csv；8 行汇总见 skill_portfolio_gap_summary.json。未启动新求解运行。


## 9. 预算、资源和协议差异


| 组别 | 每题预算/资源 | 累计 active 分钟 | 累计 solver 分钟 |
| --- | --- | --- | --- |
| 不加研究 skill | 实际 active 约 90–108 分钟；B1–4 16 线程/SoftMemLimit=96，B5 8 线程/32 | 1862.1535 | 1791.3151 |
| general | B1 40–120 active，B2–5 90–150 active；8 线程/SoftMemLimit=32 | 1729.5301 | 1010.2245 |
| primal | 每题 150 wall 分钟；12 线程/SoftMemLimit=80；进程地址空间 80 GiB | 2627.1180 | 2559.1227 |
| dual | 每题计划 150 wall 分钟；8 线程/SoftMemLimit=56 | 已知 15 题 2148.0705；5 题 unknown | 1986.3834 |
| COPT terminal | 逐题 60–3600 秒；8 线程；仅重放已选末端 | 不等于完整 skill 研究时间 | 见逐题 time limit；不把上限当实耗 |


表中 SoftMemLimit 保留参数数值；历史文档部分标为 GiB，参数单位标签并不统一，本报告不将它们当作同一操作系统硬内存上限。Primal 的 80 GiB 地址空间上限是另一个控制项。

Primal 保存的逐题 wall 合计 3000.0015 分钟，dual 合计 3011.8495 分钟；这是实例时间之和，不是四题并行时的现实日历用时。Dual 的后处理/记录延迟和提前闭合说明见原协议台账，不能从 150 分钟预算推定每题所有元数据恰好在 150.000 分钟写出。Active、solver 累计与 wall 不能相加为一个总时长；solver 时间也不是线程 CPU 时间。

General 的总 active 少于两组专用 skill，特别是 B1 实际只有约 42–58 分钟。Primal 使用更多线程和内存；不加 skill 前 16 题又有更多线程。故最终界强弱不能单独归因于 skill。数据还存在运行日期、公开/外部 incumbent、局部种子变化以及本地主机例外，尚不能排除后续实验见到更丰富先验信息的影响。

保存的协议偏差也应随结果交接：primal 的 scpm1 控制器有约 35.2 秒重叠，某一快照出现 5 个搜索进程而仍为 4 个实例；checkpoint 陈旧状态与 ger50 重复时间观测已保留。Dual 有 SSH 重连、模型暂存、进程中断及记录写出延迟等逐题说明。它们不自动推翻已保存目标值，但限制把这些运行解释为完美一致的预算实验。

## 10. 方法、证据与实验流程的交接

整体流程可概括为：冻结实例、公共参考和 skill 版本 → 固定五批四题 → 读取原模型与基线 → 各 skill 按目标设计结构试验 → 原空间验证或全局界转移 → 保存时间轨迹、失败路线和协议偏差 → 最终关闭并封存 → 本次按实例与模型摘要做跨运行比较。COPT 只接在 dual 已完成结构研究后的末端重放阶段。

General 强调综合结构识别、针对性邻域、松弛和证明；primal 强调有效可行解、离散模式构造/迁移与修复、结构邻域；dual 强调全局松弛、有效割、分解、穷尽 case/cutoff 排除，以及数值证据与独立证书双轨记录。具体逐题方法见附录；同名“结构研究”不表示三组执行了同一个算法。

本次做了：权威源定位、20 题模型摘要链核对、精确数值读取、统一方向/gap 计算、两类阈值的胜平负、COPT 隔离、缺失与矛盾标记、来源文件 SHA-256 封存。没有启动新求解实验，也没有重新验证所有原始 witness。因此报告是基于已有实验证据的重新分析，不是新生成的求解证书。

## 11. 总体判断及后续公平实验设计

现有历史结果适合支持三条结论：general 对可行解和精确证明有可见收益，但下界不全面胜过不加 skill；dual 专门投入后在多数题上显著加强 Gurobi 全局界；primal 的额外价值集中在部分实例，不能仅凭几处小数改善宣称整体优胜。已有证据更支持按目标选择或组合 skill，尚不支持一个通用总排名。

若下一阶段要验证 skill 的因果收益，建议固定 COPT 8.0.4 为一条完整实验线，按 no-skill / general / primal / dual 四组匹配同一机器、线程、内存、每题墙钟预算、初始解、公开资料冻结时间、agent 模型及可用工具，再单独做 Gurobi 对应线；同 solver 先比较，跨 solver 后分析交互。每组至少使用多个预定种子/重复，失败和超时都保留。

每次运行记录统一 30/60/90/120/150 分钟 P/D 轨迹，并预先冻结 witness 容差、目标差阈值、模型哈希和证据等级。专用 skill 不搜索的一端可由各组完全相同、预算明确的测量程序提供，不能给某组偷偷增加搜索。原模型直接求解必须作为单独 baseline，与“不加研究 skill 的 AI”分开。最终才可报告同预算 gap、time-to-target、积分与配对不确定性。本次因时间序列和验收不统一，不估计这些性能量，也不做显著性因果宣称。

## 附录 A：逐题方法及证据入口

以下方法标签来自原始结果表，保留原文以便后续 AI 对照日志，详细成功/失败路线应继续阅读相应逐题记录。


### graphdraw-grafo2

General：objective-graph degree and disconnected-component restricted LNS with original-MPS replay

Primal：center-free;center-free:compact-order-release;center-free:cost-connected;center-free:order-release;coordinate-aux-completion;geometry-VNS;local-branching;local-branching:pair-hamming;norel;norel:compact-geometry;primal-baseline;primal-baseline:component-placement

Dual：edge-disjoint star projections; exact per-component 61Z lattices; complete component-support accounting; globally valid component cuts in the full model; bound-focused branch-and-cut

Dual 最强界证据：completed floating-point Gurobi global bound on a replay-validated global strengthening, followed by separately proved exact 0.5 objective-lattice rounding


### polygonpack4-10

General：projection-equivalent canonical slice links plus core local branching

Primal：['untouched-model incumbent transfer and primal warm start', 'matrix-backed minimal pair-slice representation', 'integer-fixed continuous recourse', 'fixed rotation core with free slice completion', 'constructed polygon insertion/drop rotation designs', 'constructed polygon selection envelopes with all candidate rotations free', 'connected geometry neighborhoods enlarged from 2 to 8 objects', 'binary-domain local branching', 'unrestricted NoRel primal restarts', 'bounded public-layout current kick and rotation-core crossover']

Dual：canonical one-hot slices; exhaustive triple conflicts; validated four-, five-, and six-polygon conflict-master separation

Dual 最强界证据：replay-validated numerical global lower bound from a valid conflict relaxation


### scpm1

General：exact rational LP-dual replay plus deterministic cost-1 RWLS

Primal：['diversification', 'local-branching', 'mixed_cost_compound_pivot', 'norel', 'primal-baseline', 'rins', 'row_weighted_cost_one']

Dual：exact nonnegative row aggregation and integer DP; exact rational LP-dual reduced-cost filtering; verified cutoff equivalence; complete bound-focused cutoff infeasibility

Dual 最强界证据：numerical complete Gurobi cutoff infeasibility transferred through an independently verified exact reduced-cost cutoff map; exact 414 certificate tracked separately


### ger50-17-trans-dfn-3t

General：audited rounded logical cutset strengthening

Primal：LP_guided_primal_dictionary_selection;diversification;norel;semantic_capacity_LNS:LP_guided_global_dictionary;semantic_capacity_LNS:compact_global_dictionary;semantic_capacity_LNS:diverse_capacity;semantic_capacity_LNS:fixed_integer_continuous_recourse;semantic_capacity_LNS:high_cost;semantic_capacity_LNS:physical_coupling;semantic_capacity_LNS:recombination

Dual：rounded multicommodity balance/capacity cuts; full-model branch-and-cut; exact 1/5000 objective lattice; public feasible cutoff after validation

Dual 最强界证据：global numerical Gurobi bound on replay-validated strengthening with exact objective-lattice rounding


### eva1aprime6x6opt

General：material-choice structure recovery, strict fixed-pattern recourse, conflict cliques, symmetry-aware exact/local neighborhoods, redundant indicators, cardinality shell, and strict untouched-original control

Primal：active_core_exchange;component_insert_eject_recourse;equilibrium_connected;fixed_integer_recourse;packing_connected;parent_union_equilibrium_extension;parent_union_recombination;public_design_crossover;public_pattern_lp_completion;public_pattern_lp_completion_1;public_pattern_lp_completion_2;public_pattern_lp_completion_3;recourse_connected;warm_primal_baseline;whole_core_norel;whole_core_primal

Dual：exact binary-alias extraction; integral set-packing conflict graph; 6676 maximal-clique cuts; generic-cut suppression; objective-support priority branching; targeted indicator diagnostics

Dual 最强界证据：global numerical Gurobi bound on a replay-validated clique-cut strengthening with objective-priority branching


### cmflsp60-36-2-6

General：exact fixed-pattern LP recourse plus declared Y/Z neighborhoods and untouched-original confirmation

Primal：DP_partial_core_repair;continuous_interval_path_column_master;coupled_period_setup_window;full_interval_arc_difference_flow_reformulation;integer_fixed_continuous_recourse;integer_fixed_continuous_recourse_gap0;unrestricted_primal_NoRel_restart;verified_setup_design_crossover;verified_transfer_primal_pilot;whole_family_horizon_release

Dual：original-model branch-and-cut; capacity Lagrangian probe; exact activation-prefix, family-activation, and active-period OR extensions

Dual 最强界证据：replay-validated numerical global lower bound on an exact active-period extension


### r4l4-02-tree-bounds-50

General：five independently audited BFS fundamental-cycle inequalities plus Gurobi 13.0.1

Primal：accepted_new_integer_pattern_full_continuous_recourse;all_original_chord_L1_period_deviation_with_continuous_recourse;coefficient_proved_phase_propagation_with_tree_lift;finite_choice_all_event_binary_selection_with_original_tree_lift;fixed_shift_all_event_binary_selection_with_original_tree_lift;full_original_diversification;full_original_norel;full_original_rins;integer_pattern_continuous_recourse;native_integer_row_graph_joint_lns;new_pattern_incumbent_transfer_full_original_rins;pesp_connected_event_incident_chord_lns;pesp_verified_chord_pattern_recombination;precise_fixed_period_pattern_continuous_recourse;warm_original_primal_baseline

Dual：exact spanning-tree elimination of PESP potentials; bound-focused branch-and-cut on the exact projection; exact edge-disjoint cycle-congruence packing with independent integer replay

Dual 最强界证据：numerical Gurobi bound on an independently verified exact-equivalent fixed-tree PESP projection; exact cycle-congruence certificate tracked separately


### sct1

General：structure-guided exact fixed-outside neighborhoods, local branching, exact LP dual certification, and an original-model global control

Primal：LP_selected_group_repair;bounded_original_primal_baseline;bounded_worsening_diverse_center;coupled_resource_groups;distinct_verified_pattern_coherent_crossover;enlarged_selector_bridge_groups;fixed_integer_recourse;full_original_primal_diversification;high_degree_gate_and_assignment_groups;objective_penalty_completion_groups;original_active_choice_alternation_exchange;original_binary_hamming_local_branching_repair;original_reward_choice_insertion_exchange;penalty_gate_ejection;tight_resource_groups;verified_solution_crossover;verified_solution_crossover__full_core_fallback

Dual：exact activation-integrality strengthening for 818 variables; full-model branch-and-cut; validated public start/cutoff; group-OR diagnostic

Dual 最强界证据：global numerical Gurobi bound on an independently replayed optimal-value-preserving strengthening


### shipsched

General：precedence-pattern recourse, paper-motivated scheduling neighborhoods, independently verified directed-cycle inequalities, and matched global branch-and-cut controls

Primal：canal_event_corridor;checked_parent_whole_pair_recombination;multi_ship_expanded_order_star;multi_ship_order_star;pair_state_anchor_recourse;post_pilot_full_core_norel;public_pattern_original_recourse_1;public_pattern_original_recourse_2;public_pattern_original_recourse_4;temporal_pair_conflict_search;warm_primal_baseline;whole_core_norel

Dual：exact event-chain tight-M reformulation; triangle and fixing cuts; indicator representation; exact zero-offset core projection; measured full-model branch-and-cut fallback; validated public cutoff/start diagnostic

Dual 最强界证据：global numerical Gurobi bound on the untouched original model, kept separate from an exact objective-domain floor


### rocII-8-11

General：strict public-pattern repair, audited temporal restrictions, and final untouched-original control

Primal：configuration_marginal_extension;control_beam_fixed_configuration_original_recourse;coupled_confidence_period_configuration_window;public_ID2_integer_core_continuous_repair;unrestricted_confidence_control_NoRel_restart;unrestricted_primal_NoRel_waiting_structure;verified_public_transfer_primal_pilot

Dual：exact objective-cardinality certificate; exhaustive P#0#10 split; ordered confidence-endpoint hull; successive cutoff exclusion

Dual 最强界证据：replay-validated numerical global lower bound over an exhaustive binary split


### ns1856153

General：exact connectivity projection; transpose/tree optimum-value equivalence; incumbent-cutoff interval big-M tightening

Primal：coupled_flow_tree_placement_master;dependency_closed_multi_coordinate_LNS;full_original_RINS_diversification;integer_pattern_continuous_recourse;matrix_proved_compact_gate_core;perspective_forest_tree_placement_master;spanning_tree_exchange_original_LP;warm_original_primal_baseline

Dual：exact projection from staged Boolean connectivity to undirected cutsets; branch-and-cut on the all-cutset model; exact cluster contraction, spanning-tree enumeration, and matching certificate

Dual 最强界证据：numerical Gurobi bound on an independently verified exact-equivalent all-cutset connectivity projection; exact 7936/707 combinatorial certificate tracked separately


### dc1l

General：exact structural quotient and rational certificate chain, audited restricted neighborhoods, and matched untouched-original control

Primal：bounded_full_original_primal_baseline;crew_cover_connected_replacement;fixed_crew_original_continuous_recourse;forced_crew_cover_original_repair;original_full_norel_crew_diversification;original_full_rins_crew_recombination

Dual：exact slack-substitution cover projection; duplicate-column aggregation; sign-valid Lagrangian relaxation; exact 1/100000 objective lattice; validated public cutoff/start

Dual 最强界证据：numerical Gurobi bound on replayed Lagrangian relaxation with exact original-objective lattice rounding


### neos-5221106-oparau

General：incumbent-capped exact mode-4 projection plus exact route exchange and assignment-radius search

Primal：bottleneck_complete_route_refit;bottleneck_pair_route_exchange;diverse_verified_pool_whole_core_norel;initial_whole_core_norel;whole_core_norel_route_escape;whole_core_primal;whole_core_rins

Dual：exact tight-M/service equivalence; route-cost projection; size-2/3/4 subtour cuts; customer-count and demand flows; cheapest-mode aggregation; exact assignment dual; strengthened full-model branch-and-cut

Dual 最强界证据：global numerical Gurobi bound on an original-equivalent replayed full formulation, kept separate from an exact assignment-dual/lattice certificate


### zeil

General：exact w projection with support cuts

Primal：fixed_initial_best_integer_continuous_recourse;matrix_exact_positive_part_projection_benders;matrix_exact_positive_part_projection_benders_feasible_incumbent_search;original_NoRel_fallback;original_NoRel_primal_pilot;public_timetable_integer_crossover_difference;public_timetable_recombination_union;semantic_timetable_choice_group_destroy;tight_peak_interval_precedence_connected_LNS;unrestricted_original_NoRel_diversification

Dual：cumulative-chain SOS equivalence; continuous and explicit-binary representation probes; exact LP-dual certificates; exact weighted-window closure/min-cut relaxation; bound-focused branch-and-cut

Dual 最强界证据：replay-validated numerical global lower bound on an equivalent chain-SOS formulation


### cdma

General：public-pattern repair plus OR-hull bounded-box Lagrangian certificate and bounded structural falsification

Primal：all_original_binary_local_branching_radius_2;all_original_binary_local_branching_radius_32;all_original_binary_local_branching_radius_8;all_original_binary_local_branching_radius_96;cold_original_NoRel_and_primal_search;cold_original_feasibility;external_ID4_rounded_integer_pattern_original_continuous_recourse;full_original_diversification_seed_route;full_original_norel_seed_route;objective_guided_row_closure_LNS_width_1800;objective_guided_row_closure_LNS_width_800;original_row_coupled_binary_LNS;public_diff_closure1000;public_diff_closure2500;public_diff_closure400;public_diff_exact;public_lb16;public_lb192;public_lb64;unrestricted_original_RINS_diversification;unrestricted_original_partition_12_buckets;verified_diverse_253a3665c1b5_181c54207732_closure2000;verified_diverse_253a3665c1b5_181c54207732_closure800;verified_diverse_253a3665c1b5_181c54207732_diff;verified_diverse_253a3665c1b5_181c54207732_lb24;verified_diverse_253a3665c1b5_181c54207732_lb96;verified_diverse_cdaecf089b46_181c54207732_closure2000;verified_diverse_cdaecf089b46_181c54207732_closure800;verified_diverse_cdaecf089b46_181c54207732_diff;verified_diverse_cdaecf089b46_181c54207732_lb24;verified_diverse_cdaecf089b46_181c54207732_lb96;verified_diverse_cfab57f2018e_181c54207732_closure2000;verified_diverse_cfab57f2018e_181c54207732_closure800;verified_diverse_cfab57f2018e_181c54207732_diff;verified_diverse_cfab57f2018e_181c54207732_lb24;verified_diverse_cfab57f2018e_181c54207732_lb96

Dual：full original-model baseline; binary and normalized continuous projections; full-feasible-set conservative objective scaling; bound-focused Gurobi trees; exact rational LP-Lagrangian certificate

Dual 最强界证据：numerical Gurobi global bound transferred through an independently verified pointwise objective lower estimator on the identical full feasible set; exact LP-Lagrangian certificate tracked separately


### ns1456591

General：exact route quotient; Held-Karp/set-partition DP; rational complete-master dual; original-MPS lift

Primal：clean_fixed_integer_original_continuous_recourse;initial_original_primal_baseline;matrix_proved_multi_route_block_exchange;unrestricted_original_norel_diversification;unrestricted_original_rins_transfer

Dual：exact 20-layer symmetry canonicalization; metric route projection; exact reverse/forward Held-Karp route enumeration; exact set-partition DP; integer route-master dual; exact lift to untouched MPS

Dual 最强界证据：exact scaled-integer route-projection dual certificate with matching route partition lifted to the untouched original MPS


### seqsolve1

General：structure-audited activation/rounding/Hall strengthenings with untouched-MPS baseline and exact witness replay

Primal：active_pairday_integer_hour_recourse;fixed_z_active_pair_weekday_recourse;mapping_failed_whole_core_diversification;mapping_failed_whole_core_rins;shortage_site_complete_person_block_11;shortage_site_complete_person_block_13;shortage_site_complete_person_block_14;shortage_site_complete_person_block_15;shortage_site_complete_person_block_16;shortage_site_complete_person_block_17;shortage_site_complete_person_block_2;shortage_site_complete_person_block_24;shortage_site_complete_person_block_27;shortage_site_complete_person_block_3;shortage_site_complete_person_block_32;shortage_site_complete_person_block_4;shortage_site_complete_person_block_8;verified_public_integer_difference_crossover;whole_core_diversification;whole_core_norel;whole_core_norel_between_person_blocks;whole_core_primal_baseline;whole_core_rins

Dual：fixed original baseline; exact capacity max-flow/min-cut relaxation; person-z packing; odd-capacity pairday CG and tight-M; person/site day-subset Hall packing; integer-target cutoff exclusion

Dual 最强界证据：numerical_solver_dual_plus_independently_replayed_exact_equivalence_mapping_and_exact_objective_lattice_rounding


### stockholm

General：untouched-original audit plus exact-recourse monotone combinatorial Benders

Primal：active_toll_incident_cluster_destroy;all_public_signature_union;incident_expansion_of_public_differences;matrix_backed_toll_support_combinatorial_benders;matrix_backed_toll_support_local_benders_continuation;official4_positive_support_fixed_continuous_recourse;official4_rounded_binary_fixed_continuous_recourse;original_NoRel_fallback;original_NoRel_primal_pilot;public1_signature_difference;public2_signature_difference;public3_signature_difference;public4_signature_difference;unrestricted_original_NoRel_diversification

Dual：original-model cut-focused branch-and-cut; exact same-OD path-cover replay; disjoint packing; iterative integer/fractional cover separation; exact rational cover-LP dual weighting; equivalent full-model strengthening

Dual 最强界证据：replay-validated numerical global lower bound on an untouched/equivalent full model


### supportcase22

General：DEC-master violated-original-row generation with independent subset audit and exact 1/5 objective lattice; exact alias/support quotient; scoped neighborhoods

Primal：degree_completion_high12p5;degree_completion_high25;degree_completion_high50;degree_completion_high75;full_original_NoRel;full_original_RINS;full_original_diversification;full_original_primal_baseline;majority_defect_closure_d10;majority_defect_closure_d100;majority_defect_closure_d1000;majority_defect_closure_d25;majority_defect_closure_d50;majority_repair_full_dictionary;majority_repair_public_varying274;majority_repair_varying_plus_violation337;post_degree_full_original_NoRel;post_degree_full_original_RINS;post_repair_full_original_NoRel;post_repair_full_original_RINS;post_repair_full_original_diversification;weighted_boolean_repair_seed0;weighted_boolean_repair_seed1;weighted_boolean_repair_seed2;weighted_boolean_repair_seed3;weighted_boolean_repair_seed4;weighted_boolean_repair_seed5;weighted_boolean_repair_seed6;weighted_boolean_repair_seed7

Dual：fixed original baseline; objective-support lattice lifting; complete objective cutoffs; exact interval propagation with equality substitution; exhaustive 140-way 27/5-cost branch certificate; exact objective-support pattern shells

Dual 最强界证据：global_numerical_solver_cutoff_exclusion_plus_exact_objective_support


### neos-3682128-sandon

General：complete machine-configuration enumeration with exact rational duals and an exact original-MPS lift

Primal：sandon_active_penalty_two_hop;sandon_anonymous_block_00_one_hop;sandon_anonymous_block_01_one_hop;sandon_anonymous_block_02_one_hop;sandon_anonymous_block_03_one_hop;sandon_anonymous_block_04_one_hop;sandon_anonymous_block_05_one_hop;sandon_anonymous_block_06_one_hop;sandon_anonymous_block_07_one_hop;sandon_anonymous_block_08_one_hop;sandon_changed_y_two_hop;sandon_named_core_one_hop;sandon_public_difference_one_hop;sandon_public_equal_objective_difference;sandon_y_block_00_one_hop;sandon_y_block_01_one_hop;sandon_y_block_02_one_hop;sandon_y_block_03_one_hop;sandon_y_block_04_one_hop;sandon_y_block_05_one_hop;sandon_y_block_06_one_hop;sandon_y_block_07_one_hop;whole_core_diversification;whole_core_diversification_escape;whole_core_norel;whole_core_primal_baseline;whole_core_primal_escape;whole_core_rins;whole_core_rins_escape

Dual：objective-lattice rounding; exact setup and assignment relaxations; deadline/machine finite-state DP; sequence decomposition; forced machine-4 prefix; fixed-sequence aggregate start cuts

Dual 最强界证据：exact rational structural certificate and exhaustive finite-state DP with an independently exact-checked feasible original-MPS solution


## 附录 B：权威来源与复算文件


- General vs 无 skill 既有比较与来源说明
- General 实验报告
- 不加研究 skill 汇总报告
- Primal 实验交接说明
- Dual 总入口
- Dual Gurobi 权威报告
- COPT 末端重放报告



机器可读主表 per_instance_comparison.csv 保留全部精确目标字符串、差值、判定、残差、时间、方法与路径；model_identity_audit.csv 保存逐题模型身份链；metrics.json 保存复算汇总；source_manifest.json 保存本次输入文件 SHA-256。build_report.py 可从本地权威源重新生成这些表和报告。缺失数值为空或 unavailable，不当作 0。源文件与本报告输出均不覆盖历史封存。
