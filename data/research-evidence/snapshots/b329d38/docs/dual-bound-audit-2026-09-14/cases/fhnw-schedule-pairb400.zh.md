# 11. fhnw-schedule-pairb400

**采用下界：-36.276966742368865136；旧COPT PDF下界：-98.8384308；数值差：62.561464057631134864。**

**判定：通过。证据类型：本地精确分支对偶证书＋精确原MPS可行解。**

安全release-suffix松弛，完整0/1分支，叶弱对偶证明，再用原解闭合。

**证明怎样成立：**

1. 本题单独从原MPS重建PairB的三行AND约束及选中后生效的两条分离行。按字面有理系数，为每个作业取各成对分离量中最小的正时长p_i，核对release r_i、latest start ℓ_i和原显式零fixing。任意原选中作业的缩短区间[s_i,s_i+p_i)两两不交。

2. 定义D=max(ℓ_i+p_i)，只遍历未显式固定为0的作业。对每个release值t，有Σ[r_i≥t]p_i z_i≤D−t。这是任何原解都满足的必要条件；latest start没有被误作completion deadline，舍去其他条件得到安全松弛。

3. 把负成本改写为收益q=−c。证书每次同时分支z_j=0和1，检查器自行沿树计算fixing并拒绝缺分支、环或重复节点。叶剩余容量若为负则严格不可行；否则验证非负有理乘子y，并取上界乘子u_j=max(0,q_j−A_jᵀy)。

4. 每叶收益≤固定收益+yᵀb′+Σu_j。全树取最大收益U再取负，得到本题原目标≥-36.276966742368865136。另用全部原MPS行验证精确可行解达到相同值，故本题不仅下界成立，而且精确LB=UB。

**我实际核查了什么：** 本题完整证书实际重放退出0：3145个树节点；原可行解检查399096条约束，行、变量界和整数性全部零违约。算术使用Fraction/高精度Decimal并禁止发生隐式舍入。五题共7699节点，公共逻辑只审查一次，各题参数、域与原行分别核对。

**范围与保留事项：** 采用认证值；旧headline末位偏高，不能把旧字面十进制恢复为严格下界。最终证明不依赖已撤回的旧energy cuts或浮点D_safe。精确树证书是后续补全，不冒充旧搜索轨迹重放。

**关键出处：**

- [共用数学推导及逐题认证值](../proofs/fhnw-complete-proof.md)
- 原MPS映射与树检查器 (source path: `docs/dual-bound-audit-2026-09-14/checks/verify_exact_suffix_certificate.py`)
- 本题完整证书 (source path: `docs/dual-bound-audit-2026-09-14/checks/exact_suffix/pairb400.json.gz`)
- 本题重放与primal记录 (source path: `docs/dual-bound-audit-2026-09-14/evidence/package/reviewer-reruns/portable_exact_replay.json`)
