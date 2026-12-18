# 可验证的最优性：price 夹逼、切割下界与最优性证书

## Verifiable Optimality: price Bounds, Cut Lower Bounds, and Certificates of Optimality

> 系列论文 P10。承接 `papers/p6-intrinsic-geometry/paper.md` §7（price、切割下界与最优性证书）与 §12，承接 `papers/p4-stratified-self-reference/paper.md` 的 $\mathcal L_0/\Pi$ 与 A4 诚实边界，以及 `COMMON/corrigenda.md` 修正 6。本篇不修改 `COMMON/`，对共享公理的表述建议写入附录 C 与 `claims.md`。

---

**作者**：deepseek-v4.1-flash-1214、标星指月

## 摘要

求解器说“这是最优解”时，它说的是三句不同的话：答案是这条路径（值）；这条路径合法（有见证）；不存在代价更低的合法路径（否证一个存在命题）。本篇把三问形式化为三种见证对象，并给出可独立检查的接口：定义规则系统上的代价与 price、四族下界（层级切割、单元增益求和版切割、集合覆盖、LP 对偶）与两族上界（可行、贪心）；在有限、单调、非负与同一代价定义下证明夹逼 $L\le\operatorname{price}\le U$；定义证书 $\mathrm{cert}=(\mathfrak P,\pi,L,U)$ 与三值验证器 $V$（$\mathtt{Certified}/\mathtt{Invalid}/\mathtt{Unknown}$，预算耗尽降级 $\mathtt{Halt}$）并证明其 soundness。理论层：判定 $\operatorname{price}\le k$ 是 NP-完全、$L_{\mathrm{cover}}$ 的计算 NP-hard；若存在对一切实例都多项式长度且多项式可验的完备下界证书族，则 $\mathrm{NP}=\mathrm{coNP}$；LP 对偶证书长 $O(|\mathcal R|+|J|)$ 而不完备（3 原子例 $3/2<2$），DP 势函数证书完备而长 $2^{|G\setminus S_0|}$。第二轮补三处：**分支限界树→证书的精确翻译**（定义 B&B 树与节点界证书，证残差 Bellman 恒等式与翻译定理：每个剪枝叶在残差实例上有有效下界且 $g_v+L(v)\ge U$ 即得 cert，长 $O(\#\text{节点}\cdot\text{单节点长})$；单节点树即四族证书；由此得“多项式可验树族 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$”）；**长度下界的层次**（无条件下界仍缺；加性族在显式子集族上相对间隙 $1-O(1/\log|J|)$，同族上树形族多项式字段即可闭合（去重后 $\Theta(\sqrt{k}|J_k|)$ 节点）而 DP 要 $2^{|J|}$）；**负代价/删除的失效边界**（负代价使 price 无界、切割族越界 $3>-7$、LP 对偶不可行、DP 的 J1 约束不可满足；删除不伤四族有效性但破坏“长度 $\le n$”）。零依赖 Rust 原型逐位复现 P6-E4（0/200 违反、30/200 闭合、间隙 0.1547）、三值验证器 0 误拒、7/7 变异被拒；新增读数：树形族 200/200 闭合（单节点 LP 与 DP 各 30/200）、4 个翻译负对照被拒（Rev.15 增补“可行内部节点”伪造树，见 §4.6 注记）、负代价与删除各 4 条读数。第三轮把两处缺口推进，并把一条自我批评撤回：**CUT 族的可算化**（层级切割有闭式，$O(|\mathcal R|n)$；一般 sup 版等于瓶颈值，$O(|\mathcal R|^2+|\mathcal R|n)$ —— 第二轮“$L_{\mathrm{cut}}$ 需枚举 $2^n$”的判断据此更正；但两族结构性不完备，相对间隙可达 $1-O(1/m)$）、**删除系统的状态图势函数族 GRA**（sound、完备、长 $2^{|J|}$，取 $h=h^*$ 时覆盖任何最优值；多项式长度版等价于 $\mathrm{NP}=\mathrm{coNP}$）；原型新增读数：闭式与枚举 0/400 不一致、瓶颈界 0 违反但 0 闭合、GRA 在随机删除族 200/200 闭合而删除松弛的覆盖族 35/200。我们承认数学内核属已有基础，增量收窄为可检查接口、见证类型分离、翻译定理、长度分层、可算化边界与失效边界。

**关键词**：最优性证书；下界证书；三值验证器；price 夹逼；切割下界；集合覆盖松弛；LP 对偶；证书长度；NP/coNP

**Keywords**: optimality certificate; lower-bound certificate; three-valued verifier; price sandwich; cut lower bound; set-cover relaxation; LP duality; certificate length; NP/coNP

---

## 1 问题与动机

### 1.1 三问：一个求解器要回答什么

《内在几何》一稿（P6 §7.2）把"求解"拆成三问：

- **R1（答案是什么？）** 给出候选执行序列 $\pi$ 与它的代价；
- **R2（为什么成立？）** 逐步说明每条规则的前置被满足、结论被加入、目标被覆盖；
- **R3（为什么不存在代价更低的合法答案？）** 给出一个下界 $L$，并说明任何合法序列的代价都不小于 $L$，且 $L$ 达到上界。

这三问不是同一件事的三种说法。R1 是一个**值**；R2 是**存在一个有限见证**（$\pi$ 本身即见证）；R3 是**否证一个存在命题**——"不存在代价 $<L$ 的合法序列"，它是 $\Pi_1$ 型（在有限状态图上即 coNP 型）。因此它们的证明长度、验证代价、可回答条件都可以不同。本篇的第一项工作就是把这个类型差别写成定义，并让验证器对三问分别给答复。

### 1.2 不对称：发现难，验证易

$n$ 个原子的知识状态空间有 $2^n$ 个状态（P6 §10.1 命题 10.1）。求精确最优值需要在这个空间上求解；而**给定**一条路径与一组对偶权重，检查它们是合法与可行的，只需要沿路径重放一次、逐条检查线性不等式。原型 E3 段给出具体量级：$n$ 从 4 增到 12（状态数 16→4096，规则数 12→28），验证一个 LP 对偶证书的确定性操作数从 41 增到 105（增大 2.56 倍），而验证同一实例的 DP 势函数证书的操作数从 202 增到 114714（增大 568 倍，约 $2^n|\mathcal R|$）。求最优值的构造侧则必须展开 $2^n$ 状态。

这个不对称是本文的杠杆：**若把"最优"当成输出值，用户只能相信求解器；若把"最优"当成可检查对象，用户可以独立核查**。这与可检查计算/证明携带代码的动机同源 [23,24,25]，但在"最优性"这一侧的具体形式（下界证明对象、证书长度、完备性边界）需要单独做。

### 1.3 场外上帝："自称最优"

工程界与理论界都常见三种失败模式：

1. **界无效**：给出的下界其实越过了真最优（例如把松弛做错了方向，把"忽略前置的覆盖代价"当成了"忽略前置后仍满足可执行性"的下界，或把 min/max 用反）；
2. **界不可验**：只给数值 $L,U$ 而不给对象，等于让读者相信一个场外神谕（"我们的启发式给出了下界"）；
3. **界未闭合**：把间隙 $[L,U]$ 里的某个数当成答案，或者反过来把"未闭合"当成"错"。

三种失败都指向同一个要求：**界必须是可检查的对象，且验证器的三种输出（真/假/未知）必须分清**。第 3 条尤其重要：在有限资源下，求解器**应当**允许回答"我只知道最优值在 $[L,U]$ 内"；这正是 A4 的诚实条款（无证据即报 UNKNOWN）在最优性问题上的落地 [36]。

### 1.4 本篇贡献与结构

1. **形式化**（§3–§4.1）：代价与 price 的定义；四个下界族与两个上界；命题 4.1–4.5 与夹逼定理 4.6。数学内核（割下界、松弛下界、可行上界、弱对偶）属**已有基础** [3,8,10,13,15]，本篇的增量是统一形式化与把"松散的下界"变成"可检查的证明对象"。
2. **证书与验证器**（定义 3.6–3.7、§4.2–§4.3）：$\mathrm{cert}=(\mathfrak P,\pi,L,U)$；四项检查 J1–J4；三值 + $\mathtt{Halt}$；推论 4.7（soundness）与定理 4.8（验证器 soundness 与不完备性的三条来源）；与 $\mathcal L_0$、$\Pi$、A4 的逐项对应。
3. **理论层**（§4.4–§4.5）：命题 4.10（NP-完全、NP-hard、可判定但不可行）；定理 4.11（多项式长度完美证书 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$）；命题 4.12（DP 势函数证书的存在性与长度）；命题 4.13（LP 族整数间隙例）；命题 4.2（单元增益求和版切割下界，附显式假设）；命题 4.9（三问的见证类型分离）。
3b. **分支限界的翻译**（§3.4、§4.6）：定义 B&B 树与节点界证书；命题 4.14（残差 Bellman 恒等式）；定理 4.15（B&B 树 → cert 的翻译、soundness 与长度）；推论 4.16（与四族的对应、严格更强、完备性方向）；定理 4.17（多项式可验树族 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$，条件已证）；命题 4.18（三条障碍与反例）。
3c. **长度下界的层次与失效边界**（§4.7–§4.8）：命题 4.19（加性族 $\Theta(\log|J|)$ 间隙的显式实例族）；命题 4.20（树形证书长度 = 节点数 × 单节点长，含计数下界）；命题 4.21–4.23（负代价与删除规则的失效反例与恢复条件）。
3d. **CUT 族的可算化与删除系统的完备证书族**（§3.5、§4.10，第三轮）：命题 4.24（层级切割的闭式 $\operatorname{cut}(X_k)=\min\{c_r:|A_r\cap G|\le k,\ (B_r\cap G)\not\subseteq(A_r\cap G)\}$，$O(|\mathcal R|\cdot n)$ 可算可验）；命题 4.25（一般 sup 版 $L_{\mathrm{cut}}$ = 瓶颈值 $\beta=\min_\pi\max_t c_{r_t}$，$O(|\mathcal R|^2+|\mathcal R|n)$）；命题 4.26（删除系统上的状态图势函数族 **GRA**：sound、**完备**、长度 $2^{|J|}$）；命题 4.27（三族切割界的结构性不完备与任意大相对间隙；GRA 的多项式长度版 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$）。**并在此更正第二轮的一条自我批评**：$L_{\mathrm{cut}}$ 的求值**不需要**枚举 $2^n$ 状态。
4. **实验**（§7）：`experiments/p10-e0-bounds-ladder.md`、`p10-e1-verifier-controls.md`、`p10-e2-certificate-tradeoff.md`、`p10-e3-bb-cert-translation.md`、`p10-e4-negcost-nonmonotone.md`、`p10-e5-cut-and-potential.md`；原型 `experiments/p10_proto/`（零依赖 Rust）；读数落盘 `experiments/p10_proto/results-实验数据/p10_proto_output.txt`（76 行）。
5. **最强反驳的显式回应**（§6）：承认内核是常识，并把"常识之后的增量"逐条列出，同时给出自我弱化（单原子族退化）。

结构：§2 相关工作与名称区分；§3 形式化；§4 命题与证明；§5 三问的语义区分；§6 最强反驳与回应；§7 实验；§8 局限与开放问题；§9 结论；附录 A 记号、附录 B 声称—证据对照、附录 C 对 COMMON 的建议。

---

## 2 相关工作

### 2.1 真正相关且已有

**(a) 最短路与可采纳启发式。** 最短路的 Bellman 方程与 Dijkstra 算法 [1,2] 给出最优值的计算框架；重赋权势函数（对偶势）[6] 把"可行势"作为最短路算法的核心对象；A* [3] 与 IDA* [4,5] 使用可采纳启发式 $h\le h^*$，这正是本篇 $L\le\operatorname{price}$ 的搜索侧对应物：$h$ 是"剩余代价的下界"，$g+h$ 是"完整路径代价的下界"，A* 的最优性证明就是夹逼的一个特例。**已有基础**：本篇不主张"下界 ≤ 最优"是新发现。

**(b) 分支限界与割平面。** 分支限界由 Land 与 Doig 提出 [8]，割平面与支割法 [9,12]，综述见 [10]；树规模的显式下界见 [11]。分支限界的"incumbent（可行解代价）/bound（下界）"是一对上下界，"gap 为零即终止"与本篇的"$L=U$ 即证书"在数值层等价。**差别**在于：分支限界维护的是**搜索过程中的量**（bound 随节点、分支策略、剪枝顺序变化），而本片要求一个**事后可独立核查的对象**。

**(c) 松弛下界与规划启发式。** 忽略前置/删除效应的松弛给出可采纳启发式：规划中的删除松弛与 $h^{\max}$ [15] 与本文的集合覆盖下界 $L_{\mathrm{cover}}$ 是同一族对象（忽略 $A_r$，只要求 $B_r$ 之并覆盖目标）。覆盖问题的贪心近似界 $H_n$ 与阈值 $\ln n$ [19,20] 给了 $U_{\mathrm{greedy}}$ 的质量背景。**已有工作**，见 C-P10-10(a)。

**(d) 证书与验证器。** 证明携带代码 [23]、程序自检 [24]、可认证算法（certifying algorithms）[25]、SAT 不可满足性证明的检查 [26,27]、以及 PCP 定理 [28] 构成"验证"这一脉。可认证算法主要针对结构性质（如最短路的"前驱树 + 势函数"构成可检查证书）；本篇针对**最优性**本身，并给出长度与完备性的量化。

**(e') 可验证最优性证书在自动规划与混合整数规划里已出现。** 规划一侧，Dold 等 [43] 为经典规划任务给出**下界证书**（伪布尔约束上的推理），可由第三方独立核查，并用它证明任务不可解或解最优；他们把 A* 改成产出最优性证明，模式数据库与 $h^{\max}$ 为例。MIP 一侧，Cheung–Gleixner–Steffy [41] 给出整数规划结果的验证方案（借助 LP 对偶与伪布尔证明日志）；支配/对称剪枝的**带证书**版本见 Bogaerts 等 [44]。**这是与本篇最接近的已有工作**：它同样把“最优性”写成可独立检查的对象，且同样从搜索算法产生证书。C-P10-10(b) 因此把“可验证最优性证书这一想法本身”记为已有工作，本篇增量收窄为：三值验证器（含 $\mathtt{Unknown}/\mathtt{Halt}$）与 $\mathcal L_0/\Pi$ 的接口、三问见证类型分离、**B&B 树→cert 的显式定义—命题—证明与长度公式**、长度分层（$\Theta(\log)$ 间隙族与树形/DP 分离）、以及负代价/删除的失效边界。

**(f) 分支限界树规模的下界。** [42] 对 general B&B（允许一般析取）构造显式 packing、set covering、TSP 实例，证明任何求解它们的一般 B&B 树都是指数规模，并将其与 Chvátal 等的割平面下界工作对照 [42]；[11] 给出 lot-sizing 的显式树规模下界。**已有基础**：树规模可以指数地大。本篇的差别是把它接到**证书长度**上：定理 4.17 给出条件性的接口（多项式可验树族 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$），命题 4.20 在自建实例族上给计数下界（该族上是多项式，故诚实标注不能冒充指数下界）。

**(g) 复杂度与证明复杂度。** NP-完全性 [16,17,18]；命题证明系统的相对效率 [21] 与特定系统的指数长度下界 [22] 是定理 4.11 的框架来源。

### 2.2 表面相似必须区分

- **price of anarchy（PoA）**：Koutsoupias–Papadimitriou [29] 与 Roughgarden–Tardos [30] 的"price of X"指**均衡代价与最优代价之比**。本篇的 $\operatorname{price}(T,G)$ 是**最优执行代价**本身（一个代价，不是比值）。两者都能写成"夹逼"，但被夹的对象不同：PoA 夹的是一个比值，本篇夹的是一个代价。本文全文不用 "price of $\cdot$" 表示比值，且不用"无序代价"等 PoA 术语，以免混淆。
- **LP 对偶可行解**：弱对偶是已有基础 [13,14]。本篇借用它不是新发明，而是把它当作**一个具体下界证书的实例**（字段数 $O(|\mathcal R|+|J|)$，见命题 4.12 与命题 4.13 的对照）。
- **分支限界的终止** vs **证书**：见 §2.1(b)。把分支限界的完整轨迹转成证书已在 §3.4/§4.6 **形式化**（定义 3.8–3.9、定理 4.15）：节点的界必须是**残差实例**上的可验证下界，且 $(g_v+L(v))\ge U$ 要逐个剪枝叶检查；缺任一条即被验证器拒绝（命题 4.18，E3 三个负对照）。
- **规划/MIP 的最优性证书** [41,43,44]：它们把最优性写成伪布尔证明日志或 LP 对偶 + 日志，验证器是二值的（接受/拒绝）。本篇的 $V$ 是三值的（$\mathtt{Certified}/\mathtt{Invalid}/\mathtt{Unknown}$ + 预算 $\mathtt{Halt}$），且把“未闭合”当成合法的诚实输出而非失败；此外本篇要求证书**带长度上界**并与下界族的完备性对照。
- **树规模下界** [11,42]：那些工作量大在“树多大”，本篇量在“证书多长、能否被第三方按固定检查项核完”，两者在定理 4.15 处接上（长度 = 节点数 × 单节点长）。
- **PCP / 交互式证明** [28]：其验证者随机化、只保证概率；本篇验证器**确定性**、三值，且"未知"是逻辑上的第三值而非概率失败。
- **SAT 证明系统** [26,27]：技术手段相近（把否证写成可检查对象），但对象不同：SAT 检查"不可满足"，本篇检查"不存在更廉价的合法执行序列"。SAT 的判定是 NP-完全的；最优性的"无更优"是 coNP 型（命题 4.10 把这一点在本文模型里具体化）。

### 2.3 本文声称的增量（与 claims 对应）

| 增量 | 与已有工作的关系 | 编号 |
| --- | --- | --- |
| 三值验证器 $V$ + 四项检查 J1–J4 + 与 $\mathcal L_0/\Pi$ 的接口 | 可认证算法/证明携带代码的"最优性版本"；内核已有 | C-P10-03、C-P10-04 |
| 三问的见证类型分离（值 / NP 见证 / coNP 见证） | 把 P6 §7.2 的口号形式化 | C-P10-05 |
| 判定层：NP-完全、NP-hard、可判定但下界求值 NP-hard | 标准复杂度框架；本文给出模型内的短归约 | C-P10-06 |
| 条件性长度定理：多项式长度完备证书族 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$ | Cook–Reckhow 框架 [21,22] 的直接应用 | C-P10-07 |
| 证书长度—强度权衡（LP $O(\lvert \mathcal R\rvert +\lvert J\rvert )$ vs DP $2^{\lvert G\setminus S_0\rvert }$）+ 整数间隙例 | LP 弱对偶/集合覆盖整数间隙属已有；本文的增量是把它组织成"证书族的完备性分层" | C-P10-08 |
| 单元增益求和版切割下界 $\sum_k \operatorname{cut}(X_k)$ | 割下界已有；求和的**有效条件**（单元增益）在本文中给出显式检验与反例边界 | C-P10-02 |
| 原型与可复现读数（复现 E4 + 负对照） | 判据实验，非性能基准 | C-P10-09 |
| B&B 树 → cert 的翻译定理（定义—命题—证明、长度 $O(\#\text{节点}\cdot\ell)$、与四族的对应、三条障碍） | 分支限界与树规模下界 [8,10,11,42] 属已有；**"把轨迹翻成可独立核查的证书并给出长度公式"是本文的** | C-P10-13 |
| 多项式可验树族 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$（条件已证） | 由定理 4.11（Cook–Reckhow [21,22]）加翻译定理的接口 | C-P10-14 |
| 加性族 $\Theta(\log)$ 间隙的显式实例族 + 树形/DP 长度分离（同族上 $O(|J|^2)$ 闭合 vs $2^{|J|}$） | 集合覆盖 LP 间隙 $\Theta(\log n)$ 属已有 [19,40]；增量是把它读成证书长度分层并给出树形族的长度对比 | C-P10-15 |
| 负代价 / 删除规则的失效反例与恢复条件 | 模型边界属自有（P6 §6.5 已有声明）；反例与"J1 在负代价下不可满足"的判定是本文的 | C-P10-16、C-P10-17 |

---

## 3 形式化

### 3.1 规则系统、合法序列与 price

**定义 3.1（规则系统）** 一个规则系统是 $T=(J,\mathcal R,c,S_0,G)$：$J$ 为有限原子集，$|J|=n$；$\mathcal R$ 为有限规则集，每条 $r=(A_r,B_r,c_r)$ 满足 $A_r,B_r\subseteq J$、$c_r\in\mathbb R_{\ge0}$（原型取整数）、$B_r\not\subseteq A_r$；$S_0\subseteq J$ 为初始知识状态；$G\subseteq J$ 为目标。可执行谓词：$\mathrm{ex}(r,S)\iff A_r\subseteq S$；状态更新 $S\mapsto S\cup B_r$（单调：只有加入，没有删除）。记 $\mathcal A(S)=\{r\in\mathcal R:\mathrm{ex}(r,S)\}$。

**定义 3.2（合法序列、代价、price）** 一条合法序列是 $\pi=(r_1,\dots,r_m)$（$m\ge0$），满足 $S_t=S_{t-1}\cup B_{r_t}$、$S_t\ne S_{t-1}$（等价于 $B_{r_t}\not\subseteq S_{t-1}$）且 $\mathrm{ex}(r_t,S_{t-1})$（$t=1..m$），称 $\pi$ 覆盖 $G$ 若 $G\subseteq S_m$。**（Rev.15 补：合法步必须真正改变状态；否则允许 $S\cup B_r=S$ 的无操作步，“长度 $\le n$”“下确界可达”均不成立，旧定义的反例见命题 4.21。）**其代价 $C(\pi)=\sum_{t=1}^m c_{r_t}$。定义
$$\operatorname{price}(T,G)=\inf\{C(\pi):\pi\ \text{合法且覆盖}\ G\},$$
约定空下确界为 $+\infty$（不可达）。有限性：$|\mathcal S|\le 2^n$ 且由合法步条件状态沿严格增的原子集单调上升，故最长合法序列长度 $\le n$，下确界可达，$\operatorname{price}\in[0,n\max_r c_r]\cup\{+\infty\}$，且存在最优序列 $\pi^*$。

（注：本篇只处理单调、确定、非负代价的情形。遗忘/撤销/矛盾/概率观测需要扩展状态与转移，沿用 P6 §6.5 的边界声明；本节的命题在此边界内成立。）

### 3.2 下界族

**定义 3.3（切割与层级切割下界）** 称 $X\subseteq\mathcal S$ 为 $S_0$-$G$ 割，若 $S_0\in X$ 且 $\forall S'\supseteq G: S'\notin X$。定义
$$\operatorname{cut}(X)=\inf\{c_r:\exists S\in X,\ r\in\mathcal A(S),\ S\cup B_r\notin X\},\qquad L_{\mathrm{cut}}(T)=\sup_{X}\operatorname{cut}(X).$$
层级割取 $X_k=\{S:|S\cap G|\le k\}$（$k=|S_0\cap G|,\dots,|G|-1$），对应 $L^{\mathrm{hier}}_{\mathrm{cut}}=\max_{k}\operatorname{cut}(X_k)$；再定义求和版 $L^{\Sigma}_{\mathrm{cut}}=\sum_{k=|S_0\cap G|}^{|G|-1}\operatorname{cut}(X_k)$（**仅在单元增益假设下有效**，见命题 4.2）。原型中 $L_{\mathrm{cut}}$ 指 $L^{\mathrm{hier}}_{\mathrm{cut}}$。

**定义 3.4（覆盖松弛与 LP 对偶下界）** 令 $N=G\setminus S_0$。忽略前置与执行顺序，只要求所选规则的 $B_r$ 之并覆盖 $N$：
$$L_{\mathrm{cover}}=\min\Big\{\sum_{r\in R'}c_r:\ R'\subseteq\mathcal R,\ \bigcup_{r\in R'}B_r\supseteq N\Big\},$$
若无 $R'$ 可覆盖则取 $+\infty$。其 LP 松弛的对偶为
$$L^{\mathrm{LP}}_{\mathrm{cover}}=\max\Big\{\sum_{a\in N}y_a:\ y_a\ge0,\ \forall r\in\mathcal R:\ \sum_{a\in B_r}y_a\le c_r\Big\}.$$

**定义 3.5（可行上界与贪心上界）** 任一覆盖 $G$ 的合法序列 $\pi$ 给上界 $U(\pi)=C(\pi)$，记 $U=\min\{U(\pi):\pi\ \text{通过}\ \mathcal L_0\}$（$\mathcal L_0$ 的角色见 §3.3 与定义 3.7）。贪心机（原型）：每步在 $\mathcal A(S)$ 中选"每新增目标原子代价最低"的规则，得到 $\pi_{\mathrm{greedy}}$；若它覆盖 $G$ 则 $U_{\mathrm{greedy}}=C(\pi_{\mathrm{greedy}})$，否则该实例不上界（原型用精确最优序列代偿，并在 `p10_proto` 中 200/200 都可行）。

### 3.3 证书与验证器

**定义 3.6（证书）** 一个证书是四元组 $\mathrm{cert}=(\mathfrak P,\pi,L,U)$：$\mathfrak P$ 是下界证明对象，取以下四族之一

| 族 | $\mathfrak P$ | 它证明的下界 | 长度（字段数） |
| --- | --- | --- | --- |
| CUT | 层级 $k$ 与各层跨割最小值 | $L^{\mathrm{hier}}_{\mathrm{cut}}$ | $O(\lvert G\rvert )$ |
| CUT$\Sigma$ | 同上（需单元增益） | $L^{\Sigma}_{\mathrm{cut}}$ | $O(\lvert G\rvert )$ |
| COVER-LP | 对偶权重 $y\in\mathbb Q^{N}$ | $L^{\mathrm{LP}}_{\mathrm{cover}}$ | $\lvert N\rvert $ |
| COVER-DP | 势函数 $h:2^{N}\to\mathbb Q$ | $L_{\mathrm{cover}}$ | $2^{\lvert N\rvert }$ |

$\pi$ 是上界见证（规则下标序列），$U$ 是其声明代价，$L$ 是下界值。

**（Rev.15 限定：$+\infty$ 实例）** 证书格式要求 $\pi$ 是覆盖 $G$ 的合法路径，故 $\operatorname{price}=+\infty$ 时**不存在**这样的证书；本篇凡称某族“完备”（命题 4.12、4.26，推论 4.11.1、4.16）均指**可达/有限最优**实例，除非另行给出 $\infty$ 证书。单调系统的不可达性可由闭包 $\mathrm{cl}(S_0)$ 在 $O(n|\mathcal R|)$ 内判定；带删除系统的不可达性不在本篇的完备性声称内。

**定义 3.7（验证器与三值判定）** $V(T,\mathrm{cert})\in\{\mathtt{Certified}(U),\ \mathtt{Invalid}(code),\ \mathtt{Unknown}(code),\ \mathtt{Halt}(code)\}$，执行四项检查：

- **J1（下界证明）**：按族检查 $\mathfrak P$ 的约束。
   - CUT/CUT$\Sigma$：核对每一层的 $\operatorname{cut}(X_k)$ 合规；对 CUT$\Sigma$ 还须先验**单元增益假设** $\forall r\in\mathcal R:\ |B_r\cap G|\le1$，不满足则 `Invalid(cutsum_unit_gain_violated)`（Rev.15 补：多原子下同一步跨多层会被重复计数，CUT$\Sigma$ 的 $L$ 可超过 price，见命题 4.2 边界）。**（第三轮更正）** 层级切割有闭式 $\operatorname{cut}(X_k)=\min\{c_r:\ |A_r\cap G|\le k,\ (B_r\cap G)\not\subseteq(A_r\cap G)\}$，故这一项是 $O(|\mathcal R|\cdot n)$ 的**多项式重算**，不需要枚举 $X_k$（命题 4.24）；一般 sup 版 $L_{\mathrm{cut}}$ 等于瓶颈值，可在 $O(|\mathcal R|^2+|\mathcal R|n)$ 内重算（命题 4.25）。第二轮写的“需枚举 $X_k$，成本 $O(2^{n}|\mathcal R|)$”**是错的，已更正**（§4.10、§8.3 修正）。代价是：这两个族多项式可验但**结构性不完备**（命题 4.27）。
   - COVER-LP：$y\ge0$，$y$ 支撑在 $N$ 上，$\forall r:\sum_{a\in B_r}y_a\le c_r$，且 $L=\sum_{a\in N}y_a$。
   - COVER-DP：$h[\varnothing]\le0$，$\forall m\subseteq N,\ \forall r:\ h[m]\le c_r+h[m\setminus B_r]$，且 $L=h[N]$。
- **J2（路径重放）**：$S\leftarrow S_0$；对 $\pi$ 中每个下标 $i$：$i$ 越界、或 $\mathrm{ex}(r_i,S)$ 不成立 $\Rightarrow\mathtt{Invalid}(\text{path\_inapplicable})$；否则 $S\leftarrow S\cup B_{r_i}$，累加代价；终态 $G\not\subseteq S\Rightarrow\mathtt{Invalid}(\text{path\_incomplete})$；累计代价 $\ne U\Rightarrow\mathtt{Invalid}(\text{path\_cost\_mismatch})$。
- **J3（预算）**：操作计数超过 $\Pi$ 的 $B_{\text{step}}$ $\Rightarrow\mathtt{Halt}(\text{budget})$（不得作为证据，沿用 P4 定义 4）。
- **J4（闭合）**：$L>U\Rightarrow\mathtt{Invalid}(\text{lb\_above\_ub})$（两部分各自有效时此分支不可达，属防御性自检）；$L=U\Rightarrow\mathtt{Certified}(U)$；$L<U\Rightarrow\mathtt{Unknown}(\text{gap})$，并报告间隙 $U-L$ 与相对间隙 $(U-L)/U$。

三值语义与 A4 的对应：$\mathtt{Certified}$ 是"有限检查通过且未发现反例"，**不是**"定义了真"；$\mathtt{Invalid}$ 是"被某条有限规则证伪"；$\mathtt{Unknown}$ 是"无足够证据（下界不足）"；$\mathtt{Halt}$ 是"超预算，弃答"。这正是 P4 定义 3 的四值框架在最优性问题上的特例。

### 3.4 分支限界树与树形证书（第二轮新增）

**定义 3.8（分支限界树）** 固定模型 M0（定义 3.1：有限、单调、非负代价）。对状态 $S$ 定义**有效可执行规则集**
$$\mathcal A^+(S)=\{r\in\mathcal R:\ A_r\subseteq S,\ S\cup B_r\neq S\},$$
即从 $S$ 出发真正改变状态的可用规则（$\mathcal A(S)$ 去掉"加了也不变"的那些）。一棵**分支限界树**（B&B 树）是有限有根树 $\mathfrak T$，每个节点 $v$ 带前缀 $\pi_v\in\mathcal R^*$ 与子节点表，满足

- **(T0) 前缀一致**：根的前缀为空；若 $w$ 是 $v$ 的子节点，则 $\pi_w=\pi_v\cdot r$ 对某条 $r$，且 $\pi_v$ 是合法序列。记 $S_v$ 为沿 $\pi_v$ 到达的状态，$g_v=C(\pi_v)$。
- **(T1) 分支完备**：若 $v$ 是内部节点，则 $\{r:\exists w\in\mathrm{ch}(v),\ \pi_w=\pi_v\cdot r\}=\mathcal A^+(S_v)$。
- **(T2) 叶分类**：每个叶属于且仅属于三类之一：$\mathtt{Feas}$ 叶（$G\subseteq S_v$）、$\mathtt{Infeas}$ 叶（$G\not\subseteq S_v$ 且 $\mathcal A^+(S_v)=\varnothing$）、$\mathtt{Prune}$ 叶（带节点界证书 $\beta_v$，见定义 3.9）。约定 $G\subseteq S_v\Rightarrow v$ 是 $\mathtt{Feas}$ 叶（不再展开）。**（Rev.15：这条约定等价于“内部节点必满足 $G\not\subseteq S_v$”；JB0 现显式核验它，见下。）**

**定义 3.9（节点界证书与树形证书族 BBT）** 节点界证书 $\beta_v=(\text{族},\mathfrak q,L(v))$，其中 $\mathfrak q$ 是定义 3.6 四族之一的对象，**在残差实例** $T_v=(J,\mathcal R,c,S_v,G)$ **上**按 J1 检查（以 $S_v$ 代替 $S_0$）；通过则证 $M(S_v):=\operatorname{price}(T_v,G)\ge L(v)$。

记 **(T3)** 为 "每个 $\mathtt{Prune}$ 叶 $v$ 满足 $\beta_v$ 在 $T_v$ 上通过 J1 且 $g_v+L(v)\ge U$"（即下面的 JB4）。

**树形证书**（BBT 族）是二元组 $\mathrm{cert}=(\mathfrak T,\pi)$：$\mathfrak T$ 为定义 3.8 的树，$\pi$ 为 $T$ 上的合法覆盖路径；令 $U:=C(\pi)$。验证器的**树形检查**（JB0–JB5）为

| 检查 | 内容 | 失败码 |
| --- | --- | --- |
| JB0 内部节点不可已覆盖 | 每个 $\mathtt{Internal}$ 节点：$G\not\subseteq S_v$（(T2) 的约定）且 $\mathcal A^+(S_v)\ne\varnothing$（Rev.15 补；此前 JB1 只核 (T0)(T1)、JB2 只核已声明的 Feas 叶，可行状态被继续展开的伪造树会通过） | `feasible_internal_node`、`empty_internal_node` |
| JB1 结构 | 逐节点重放 $\pi_v$ 得 $S_v,g_v$；内部节点枚举 $\mathcal A^+(S_v)$ 与子节点规则集比对（(T0)(T1)） | `branch_incomplete`、`child_prefix_bad`、`node_prefix_inapplicable` |
| JB2 可行叶 | $\mathtt{Feas}$ 叶：$G\subseteq S_v$ 且 $g_v\ge U$ | `feas_leaf_below_threshold` |
| JB3 不可行叶 | $\mathtt{Infeas}$ 叶：$G\not\subseteq S_v$ 且 $\mathcal A^+(S_v)=\varnothing$ | `infeas_leaf_expandable` |
| JB4 剪枝叶 | $\mathtt{Prune}$ 叶：$\beta_v$ 在 $T_v$ 上通过 J1，且 $g_v+L(v)\ge U$ | `lb_constraint_violated`、`node_bound_insufficient` |
| JB5 见证路径 | 重放 $\pi$ 并核 $U=C(\pi)$（即原 J2） | `path_*` |

BBT 族的字段数 $\le\sum_v(1+|\pi_v|)+\sum_{v\in\mathtt{Prune}}|\beta_v|+|\pi|$；若每节点证书长 $\le\ell_{\max}$，则总长 $O(|\mathfrak T|\cdot(\ell_{\max}+n))$ 字段、验证 $O(|\mathfrak T|(n+|\mathcal R|))+\sum_v\operatorname{cost}_{J1}(\beta_v)$。**与四族的关系**：单节点树（根即 $\mathtt{Prune}$ 叶）就是四族证书，故 BBT 族是四族的扩张（推论 4.16(a)）。

---

### 3.5 状态图势函数证书族 GRA（第三轮新增）

前四族（定义 3.6）都长在“覆盖松弛”或“层级割”上，它们在删除规则（$S\mapsto(S\cup B_r)\setminus D_r$）下仍有效（命题 4.23）但**不完备**（命题 4.27）。第三轮补上一个在**状态图**上定义的族：

**定义 3.10（带删除系统与状态图）** 一个带删除的规则系统是 $T'=(J,\mathcal R,c,S_0,G)$，其中 $r=(A_r,B_r,D_r,c_r)$，$c_r\ge0$，状态更新 $S\mapsto S'=(S\cup B_r)\setminus D_r$（$D_r=\varnothing$ 即单调情形）；$r$ 在 $S$ **可执行**当 $A_r\subseteq S$。其**状态图** $\Gamma(T')$ 的顶点为 $2^J$，边 $S\to S'$ 对应“某条在 $S$ 可执行的 $r$ 产生 $S'$”，权为 $c_r$。$M(S):=\operatorname{price}(T',S,G)$ 为从 $S$ 出发的最小覆盖代价（$+\infty$ 若不可覆盖）。

**定义 3.11（GRA 族：状态图势函数证书）** 一个 GRA 证书是三元组 $(D,h,\pi)$：$D\subseteq 2^J$（势函数域）、$h:D\to\mathbb Q$、$\pi$ 为 $T'$ 上的合法覆盖序列。令 $U:=C(\pi)$、$L:=h(S_0)$。**检查项**为

| 检查 | 内容 | 失败码 |
| --- | --- | --- |
| (G0) 域与目标 | $S_0\in D$；所有 $S\supseteq G$ 属于 $D$ 且 $h(S)\le0$ | `lb_domain_not_closed`、`lb_constraint_violated` |
| (G1) 反向闭性 | $S\notin D$ 且 $r$ 在 $S$ 可执行 $\Rightarrow S'\notin D$ | `lb_domain_not_closed` |
| (G2) 局部不等式 | $S,S'\in D$ 且 $r$ 在 $S$ 可执行 $\Rightarrow h(S)\le c_r+h(S')$ | `lb_constraint_violated` |
| (G3) 闭合 | J2 重放 $\pi$ 得 $U=C(\pi)$；$L=h(S_0)$；$L=U\Rightarrow\mathtt{Certified}(U)$，$L<U\Rightarrow\mathtt{Unknown}$ | `path_*`、`lb_above_ub` |

字段数 $|D|+|\pi|$（最坏 $2^{|J|}+n$），验证 $O(|D|\cdot|\mathcal R|)$。**与 COVER-DP 的关系**：COVER-DP（定义 3.6、命题 4.12）是 GRA 的一个**投影**（只看 $S\cap(G\setminus S_0)$、且完全忽略 $D_r$），故 GRA 严格强于它（命题 4.26(e)）；代价是域从 $2^{|G\setminus S_0|}$ 变成 $2^{|J|}$。

---

## 4 命题与证明

以下固定定义 3.1 的 $T$（有限、单调、非负、$B_r\not\subseteq A_r$，$c_r\ge 0$）。所有不等式针对**同一个** $C(\pi)$。

### 4.1 四个下界与两个上界的有效性

**命题 4.1（层级切割下界有效，已有基础）** 设 $X$ 是任意 $S_0$-$G$ 割，则 $\operatorname{price}(T,G)\ge\operatorname{cut}(X)$；特别地 $\operatorname{price}\ge L^{\mathrm{hier}}_{\mathrm{cut}}$。

*证明*：取任一覆盖 $G$ 的合法序列 $\pi=(r_1,\dots,r_m)$，$S_t$ 为其轨迹。$S_0\in X$，$S_m\supseteq G\Rightarrow S_m\notin X$。令 $t^*=\min\{t:S_t\notin X\}$，则 $1\le t^*\le m$，$S_{t^*-1}\in X$，且 $S_{t^*}=S_{t^*-1}\cup B_{r_{t^*}}\notin X$，故按定义 $c_{r_{t^*}}\ge\operatorname{cut}(X)$。所有代价非负，故 $C(\pi)\ge c_{r_{t^*}}\ge\operatorname{cut}(X)$。对 $\pi$ 取下确界并用 $|\mathcal S|\le 2^n$（下确界可达）得 $\operatorname{price}\ge\operatorname{cut}(X)$。对 $X$ 取上确界得 $L^{\mathrm{hier}}_{\mathrm{cut}}$。∎

（说明：$\operatorname{cut}$ 用下确界定义，故当"最便宜的跨越步"只在下确界意义下达到时不等号仍成立；原型用枚举取最小，是下确界的实例化。）

**命题 4.2（单元增益求和版，已有割下界 + 本文的假设检验）** 若对每条规则 $|B_r\cap G|\le 1$（**单元增益假设**），则
$$L^{\Sigma}_{\mathrm{cut}}=\sum_{k=|S_0\cap G|}^{|G|-1}\operatorname{cut}(X_k)\ \le\ \operatorname{price}(T,G),$$
且 $L^{\Sigma}_{\mathrm{cut}}\ge L^{\mathrm{hier}}_{\mathrm{cut}}$。

*证明*：记 $\ell(S)=|S\cap G|$。单元增益假设给出 $\ell(S\cup B_r)\le\ell(S)+1$。设 $\pi$ 的轨迹为 $S_0,\dots,S_m$，$S_m\supseteq G$ 故 $\ell(S_m)=|G|$。对每个 $k\in\{|S_0\cap G|,\dots,|G|-1\}$，因 $\ell$ 从 $\le k$ 单调增到 $>k$，存在唯一 $t_k\ge1$ 使 $\ell(S_{t_k-1})\le k<\ell(S_{t_k})$。由 $\ell$ 每步至多增 1，必有 $\ell(S_{t_k-1})=k$ 且 $\ell(S_{t_k})=k+1$，即该步把状态从 $X_k$ 跨出，故 $c_{r_{t_k}}\ge\operatorname{cut}(X_k)$。**不同的 $k$ 给出不同的步**：$t_k$ 由 $\ell(S_{t_k-1})=k$ 唯一确定，而一个步的前态只有一个 $\ell$ 值。于是
$$C(\pi)=\sum_{t=1}^m c_{r_t}\ \ge\ \sum_{k}\ c_{r_{t_k}}\ \ge\ \sum_k \operatorname{cut}(X_k).$$
取下确界即得。又 $\sum_k\operatorname{cut}(X_k)\ge\max_k\operatorname{cut}(X_k)=L^{\mathrm{hier}}_{\mathrm{cut}}$（非负项）。∎

*等号情形（Rev.15 补）*：上式只保证 $\ge$，不保证严格大于；当各层 $\operatorname{cut}(X_k)$ 相等（或恰有一层非零）时取等（例如命题 4.27(a) 的链式实例 $L^{\Sigma}_{\mathrm{cut}}=m=\operatorname{price}$）。因此 C-P10-02 的“严格强于”已改为“$\ge$，且可严格”。

*边界*：多原子增益下命题 4.2 **不成立**——同一步可以同时跨出多个 $X_k$，其代价会被重复计数。原型中该假设被逐实例检验；E0（单原子族）200/200 满足假设且 $\sum_k\operatorname{cut}(X_k)>\operatorname{opt}$ 出现 0 次（支持），E2b（多原子族）不适用（诚实标注）。这条"求和必须单元增益"的边界正是 P6-E4 只用 $\sup$ 版的原因。

**命题 4.3（集合覆盖下界有效，已有基础思想）** $\operatorname{price}(T,G)\ge L_{\mathrm{cover}}$。

*证明*：取任一覆盖 $G$ 的合法序列 $\pi$，其规则集 $R'=\{r_1,\dots,r_m\}$（按重数去重，因 $c\ge0$ 不低于原代价）。$S_m=S_0\cup\bigcup_t B_{r_t}\supseteq G$ 推出 $\bigcup_{r\in R'}B_r\supseteq G\setminus S_0=N$，故 $R'$ 是覆盖 $N$ 的候选，其代价和 $\ge L_{\mathrm{cover}}$。取下确界即得。∎

**命题 4.4（LP 对偶下界有效，弱对偶，已有基础）** $L^{\mathrm{LP}}_{\mathrm{cover}}\le L_{\mathrm{cover}}\le\operatorname{price}(T,G)$。

*证明*：设 $R'$ 是 $N$ 的覆盖，$y\ge0$ 对偶可行。则 $\sum_{a\in N}y_a\le\sum_{a\in\bigcup_{r\in R'}B_r}y_a\le\sum_{r\in R'}\sum_{a\in B_r}y_a\le\sum_{r\in R'}c_r$，第一个不等号因 $N\subseteq$ 并集且 $y\ge0$，第二个因按规则分解求和（重数不降低），第三个因对偶约束。对 $R'$ 取最小得 $\sum_{a\in N}y_a\le L_{\mathrm{cover}}$；对 $y$ 取最大即得。∎

**命题 4.5（可行上界有效）** 若 $\pi$ 合法且覆盖 $G$，则 $\operatorname{price}(T,G)\le U(\pi)$。*证明*：$\operatorname{price}$ 是下确界。∎

**定理 4.6（price 夹逼）** 在定义 3.1 的条件下，
$$L(T,G)\le\operatorname{price}(T,G)\le U(T,G),\qquad L=\max\{L^{\mathrm{hier}}_{\mathrm{cut}},L^{\mathrm{LP}}_{\mathrm{cover}},L_{\mathrm{cover}},\dots\}$$
其中 $L$ 取任一已证有效下界族的上确界（若含 $L^{\Sigma}_{\mathrm{cut}}$ 须先验证单元增益假设），$U=\min\{U(\pi):\pi\ \text{通过}\ \mathcal L_0\}$。若不可达，约定 $\operatorname{price}=U=+\infty$ 并须验证下界亦为 $+\infty$。

*证明*：下界侧：每一族已证 $\le\operatorname{price}$（命题 4.1、4.2、4.3、4.4），取 max 仍 $\le\operatorname{price}$。上界侧：若可达，任一合法 $\pi$ 给出 $\operatorname{price}\le U(\pi)$，取 min 得 $\operatorname{price}\le U$；若无合法序列，则 $\operatorname{price}=+\infty$，按约定成立。∎

### 4.2 证书的 soundness

**推论 4.7（证书 soundness）** 若 $\mathrm{cert}=(\mathfrak P,\pi,L,U)$ 满足（i）$\mathfrak P$ 是其族内的有效下界证明（J1 通过），（ii）$\pi$ 合法且覆盖（J2 通过），（iii）声明一致（$L$ 与 $\mathfrak P$ 对应、$U=C(\pi)$），且（iv）$L=U$，则 $\operatorname{price}(T,G)=L=U$ 且 $\pi$ 最优。

*证明*：由（i）+命题 4.1–4.4 得 $L\le\operatorname{price}$；由（ii）（iii）+命题 4.5 得 $\operatorname{price}\le U=C(\pi)$；由（iv）得 $L\le\operatorname{price}\le L$。∎

**定理 4.8（验证器的 soundness 与不完备边界）** 设 $V$ 为定义 3.7 的验证器。

(a) **soundness**：$V(T,\mathrm{cert})=\mathtt{Certified}(U)\Rightarrow\operatorname{price}(T,G)=U$ 且 $\pi$ 最优，且 $U$ 与精确最优值相等（无需外部信息）。
(b) **$\mathtt{Invalid}$ 的正确性**：$V=\mathtt{Invalid}(code)$ 时，至少存在一项与定义 3.6/3.7 不符的结构事实（可由失败码定位），**且**若 $\mathfrak P$ 有效、$\pi$ 合法且一致，则 $V\ne\mathtt{Invalid}$（即诚实证书不被误拒）。
(c) **不完备的三条来源**：$V=\mathtt{Unknown}(\text{gap})$ 当且仅当证书结构有效但 $L<U$，其来源只能是（c1）下界族不够强（族的完备性不足，如命题 4.13 的 LP 族）；（c2）上界路径不最优（$\pi\ne\pi^*$）；（c3）下界族与实例结构不匹配（如多原子增益下的 CUT$\Sigma$ 被 J1 拒绝、或层级切割太弱）。
(d) **$\mathtt{Halt}$ 是弃答**：预算耗尽时 $V$ 不给出任何关于最优性的结论。

*证明*：(a) 由 J1+J2+J3+J4 通过的定义，五条件（i）–（iv）的推论 4.7 前提全部满足；"$U=\operatorname{opt}$" 由 $\operatorname{price}=L=U$ 直接给出。(b) 后一半：若 $\mathfrak P$ 有效则 J1 的每个约束成立（命题 4.1–4.4 的证明给出"有效 $\Leftrightarrow$ 约束成立"在四族中的逐条对应）；若 $\pi$ 合法且覆盖且 $U$ 一致则 J2 通过；J3 只依赖预算；J4 在 $L\le U$ 时只给 $\mathtt{Certified}$ 或 $\mathtt{Unknown}$，故不产生 $\mathtt{Invalid}$。(c) 由 (a)(b) 的否定与三值的穷尽性：$L<U$ 时证书结构可以完全有效，故"未闭合"不能被判为"错误"；三个来源互斥且穷尽（下界或上界不足）。(d) 由定义 3.7 的 J3。∎

*诚实注记*：定理 4.8(a) 的强度依赖 J1 对 CUT 族的处理。**（第三轮更正）** 第二轮在这里写“层级切割需枚举 $X_k$（$O(2^n|\mathcal R|)$），所以 CUT 族的验证实质上是重算而非短证明检查”——这一句**过悲观的**：层级切割的 $\operatorname{cut}(X_k)$ 有闭式（命题 4.24），一般 sup 版等于瓶颈值（命题 4.25），所以 J1 的 CUT 项是 $O(|\mathcal R|n)$ / $O(|\mathcal R|^2+|\mathcal R|n)$ 的**多项式重算**，字段数也只有 $O(1)$（或 $O(|G|)$）。真正的局限换成了另一条：这两个族**结构性不完备**（命题 4.27），相对间隙可以任意接近 $1$。故“短、完备、多项式可验不可兼得”的三条腿在第三轮后仍然站住，但站法变了：不是“CUT 要枚举”，而是“CUT 不看状态所以弱”。

### 4.3 三问的见证类型分离

**命题 4.9（三问的见证类型）** 对每个实例 $T$，三问对应的见证对象与判定条件如下，且其"长度"与"可回答性"互不相同：

| 问 | 见证对象 | 判定（有限、确定） | 见证长度 | 可回答条件 |
| --- | --- | --- | --- | --- |
| R1 答案是什么 | 值 $\operatorname{price}$ 或序列 $\pi$ | 直接读出 | $O(\lvert π\rvert )$ | 总能（若可达） |
| R2 为什么成立 | $\pi$ + 逐步前置/结论检查 | J2（重放） | $O(\lvert π\rvert \cdot n)$ | 总能（若可达） |
| R3 为何无更低代价 | 下界证明 $\mathfrak P$ + 闭合 $L=U$ | J1+J4 | $O(\lvert N\rvert )$（LP）到 $2^{\lvert N\rvert }$（DP） | 仅当某个有效族紧（否则只能 $\mathtt{Unknown}$ 报间隙） |

并且：R3 的见证**不是** R2 见证的特例化——由命题 4.10，$\{T:\operatorname{price}\le k\}$ 是 NP-完全的而 $\{T:\operatorname{price}\ge k\}$ 是其补，故 R3 的见证类型（coNP）与 R2（NP）不可互相归约（除非 $\mathrm{NP}=\mathrm{coNP}$）。

*证明*：R1/R2 的见证即 $\pi$ 与其重放，判据 J2 是逐步有限检查（命题 4.5 与定义 3.7）。R3 的见证是 $\mathfrak P$，其有效性由命题 4.1–4.4 保证，闭合由 J4 检查；长度为各族的字段数（定义 3.6 的表）。类型不可互换：命题 4.10(a) 给出 $\{T:\operatorname{price}\le k\}\in\mathrm{NP}$ 完全；\(\{T:\operatorname{price}\ge k\}\) 是其余集，若它是 NP 则 $\mathrm{NP}=\mathrm{coNP}$。∎

### 4.4 判定层与复杂度

**命题 4.10（判定层）** 记 $\mathcal T_{\mathrm{all}}$ 为有限规则系统（$c_r\in\mathbb N$，$n$ 与 $|\mathcal R|$ 输入）。

(a) $\mathrm{OPT}=\{(T,k):\operatorname{price}(T,G)\le k\}\in\mathrm{NP}$ 且为 NP-完全；故 $\mathrm{NO\text{-}OPT}=\{(T,k):\operatorname{price}(T,G)\ge k\}$ 是 coNP-完全的。
(b) 计算 $L_{\mathrm{cover}}$ 是 NP-hard；特别地判定 $L_{\mathrm{cover}}\le k$ 是 NP-完全的。
(c) 判定 "$L(T,G)=U(T,G)$" 是**可判定**的：$L_{\mathrm{cut}}$、$L^{\mathrm{hier}}_{\mathrm{cut}}$、$L_{\mathrm{cover}}$、$L^{\mathrm{LP}}_{\mathrm{cover}}$、$U_{\mathrm{greedy}}$ 都可在 $O(2^{n}(|\mathcal R|+n))$ 时间内算出，故判定可在 $O(2^n(|\mathcal R|+n))$ 完成。

并且**不存在多项式时间的下界求值器**（除非 $\mathrm P=\mathrm{NP}$），但这里要分清两个族（**第三轮更正**）：由 (b) 的归约，$L_{\mathrm{cover}}$ 的精确求值是 NP-hard 的（限制到 $A_r=\varnothing,S_0=\varnothing,c_r=1$ 就是集合覆盖的最优值）；而 $L_{\mathrm{cut}}$ 与 $L^{\mathrm{hier}}_{\mathrm{cut}}$ **不是** NP-hard：层级版有闭式（$O(|\mathcal R|n)$）、一般 sup 版等于瓶颈值（$O(|\mathcal R|^2+|\mathcal R|n)$），见命题 4.24、4.25。第二轮写的“$L_{\mathrm{cut}}$ 的求值需枚举 $2^n$ 状态”**据此撤回**。因此“构造闭合证书”在一般实例上不是多项式时间可达的，理由只能是**族不完备**（$L_{\mathrm{cover}}$ NP-hard、切割族结构性弱，命题 4.27）而不是“所有下界都要枚举状态”。至于“判定 $L=U$ 本身是否存在多项式算法”，本篇只给指数上界，更强断言列为 [缺口]（§4.9）。

*证明*：(a) 属于 NP：猜一条长度 $\le n$ 的序列，按 J2 验证（多项式时间）并比较代价。NP-hard：取 $S_0=\varnothing$、$A_r=\varnothing$、$c_r=1$、$B_r$ 任意，则 $\operatorname{price}$ 就是覆盖 $N=G$ 的最少规则数，即集合覆盖（Karp 21 问题之一 [17,18]）：问"覆盖数 $\le k$"。故补集 coNP-完全。(b) 同上模型下 $L_{\mathrm{cover}}$ 正是带权集合覆盖的最优值；判定 $L_{\mathrm{cover}}\le k$ 与 (a) 的归约同构，且显然在 NP 中。(c) 可判定性：状态空间 $|\mathcal S|\le2^n$；对每个 $k$ 枚举 $X_k$ 的 $2^n$ 状态求 $\operatorname{cut}(X_k)$；$L_{\mathrm{cover}}$ 用 $2^{|N|}$ 状态 DP；LP 用多项式时间线性规划；$U_{\mathrm{greedy}}$ 是多项式时间贪心；然后逐项比较。(b) 的 NP-hardness 直接蕴含：若能在多项式时间求出 $L_{\mathrm{cover}}$，则可在多项式时间判定集合覆盖（对 $k$ 二分），与 $\mathrm P\ne\mathrm{NP}$ 矛盾；故不存在多项式时间的下界求值器。∎

*诚实边界*：命题 4.10(c) 的"可判定"是**理论**可判定性（$2^n$ 是有限的），不是可行性；对 $n=40$ 已不可行，这正是 P6 §10 的组合爆炸论点。原型只到 $n=12$。

**定理 4.11（多项式长度完美证书 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$）** 设存在一个证书族 $\mathcal P$ 与验证器 $V'$ 满足：(1) 对每个满足 $\operatorname{price}(T,G)\ge k$ 的实例，存在 $\mathfrak p$ 使 $V'(T,k,\mathfrak p)=\mathtt{accept}$ 且 $|\mathfrak p|\le\mathrm{poly}(|T|,k,\log)$；(2) $V'$ 的运行时间为 $\mathrm{poly}(|T|,k,|\mathfrak p|)$；(3) $V'$ soundness：$V'=\mathtt{accept}\Rightarrow\operatorname{price}\ge k$。则 $\mathrm{NP}=\mathrm{coNP}$。

*证明*：由命题 4.10(a)，$L=\{(T,k):\operatorname{price}(T,G)\ge k\}$ 是 coNP-完全的。由 (1)(2) 与非确定性图灵机"猜 $\mathfrak p$ 再用 $V'$ 验证"得 $L\in\mathrm{NP}$。故 coNP $\subseteq$ NP，于是 NP = coNP。∎

**推论 4.11.1（不可验证实例的条件存在性）** 若 $\mathrm{NP}\ne\mathrm{coNP}$，则不存在满足定理 4.11(1)(2)(3) 的证书族；于是对任意**完备**（对每个真下界陈述都能出证书）的证书族，必存在实例族其证书长度为超多项式——即"最优性正确但无法在多项式长度内被证书化"的实例。

*证明*：直接否定定理 4.11。∎

*注意*：推论 4.11.1 是条件性的（$\mathrm{NP}\ne\mathrm{coNP}$ 未证），并且它只断言"存在实例族"，**不**给出显式实例族（[缺口]，§8）。对具体证书族的不完备性，本篇给出无条件的显式例子（命题 4.13）。**（Rev.15 边界）** 若实例 $\operatorname{price}=+\infty$，任何要求覆盖路径的证书格式都不适用；定理 4.11 的条件 (1) 若要对这类实例成立，需另给 $\infty$ 证书（如单调系统的闭包证书，$O(n|\mathcal R|)$）。因此“完备”须按 §3.3 的限定理解。

### 4.5 证书长度与强度的权衡

**命题 4.12（DP 势函数证书：完备但指数长度）** 令 $N=G\setminus S_0$，$h[m]$（$m\subseteq N$）递归定义为 $h[\varnothing]=0$，$h[m]=\min_{r\in\mathcal R}\{c_r+h[m\setminus B_r]\}$（$m\ne\varnothing$）。则

(a) $h[m]=L_{\mathrm{cover}}$ 在"覆盖 $m$ 的最优覆盖代价"意义上成立（$h[N]=L_{\mathrm{cover}}$）；
(b) $h$ 满足 J1 的全部不等式：$h[m]\le c_r+h[m\setminus B_r]$（$\forall m\subseteq N,r$）且 $h[\varnothing]=0$；故 $(h,\pi,L=h[N],U)$ 是有效证书对象，$V$ 的 J1 通过；
(c) 长度 $2^{|N|}$ 字段；验证 $O(2^{|N|}|\mathcal R|)$ 次运算；
(d) 可达时取 $\pi=\pi^*$（最优序列）时 $V=\mathtt{Certified}(\operatorname{price})$（不可达时无覆盖路径 $\pi$，本族不提供 $\infty$ 证书，见 §3.3 的 Rev.15 限定）。

*证明*：(a) 是集合覆盖 DP 的标准递推（$m$ 的最优覆盖第一步用某条规则 $r$，余下覆盖 $m\setminus B_r$）。(b) 由 (a)：$h[m]$ 是最优值，故任何 $r$ 与 $m\setminus B_r$ 的最优解拼起来是 $m$ 的可行覆盖，于是 $h[m]\le c_r+h[m\setminus B_r]$；$h[\varnothing]=0$ 由定义。(c)(d) 由 J1 的形式与 $h[N]=L_{\mathrm{cover}}$、$\operatorname{price}=L_{\mathrm{cover}}=U(\pi^*)$。∎

**命题 4.13（LP 对偶族的结构性不完备：显式间隙例）** 取 $n=3$、$N=G=\{a_0,a_1,a_2\}$、$S_0=\varnothing$、三条规则 $A_r=\varnothing$、$B_r\in\{\{a_0,a_1\},\{a_1,a_2\},\{a_0,a_2\}\}$、$c_r=1$。则 $\operatorname{price}=L_{\mathrm{cover}}=2$ 而 $L^{\mathrm{LP}}_{\mathrm{cover}}=3/2$；因此 LP 对偶族在该实例上永不能闭合，$V$ 必回 $\mathtt{Unknown}(\text{gap})$，相对间隙 $1/4$。

*证明*：$\operatorname{price}=2$：任取两条规则，其 $B$ 之并含三个原子（如 $\{a_0,a_1\}\cup\{a_1,a_2\}=G$），代价 $1+1=2$；单条规则只覆盖 2 个原子，不能覆盖 $G$，故 $\operatorname{price}\ge2$。$L_{\mathrm{cover}}=2$ 同理。LP 对偶：约束为 $y_{a_0}+y_{a_1}\le1$、$y_{a_1}+y_{a_2}\le1$、$y_{a_0}+y_{a_2}\le1$，$y\ge0$；三式相加得 $2\sum_a y_a\le3$，故 $\sum y_a\le3/2$，取 $y=(1/2,1/2,1/2)$ 达到 $3/2$。于是任何可验的 LP 证书只能给 $L\le3/2<2=U$，J4 只能回 $\mathtt{Unknown}$。原型 E2 实测：LP 族 $\mathtt{Unknown}$（ops 20），DP 族 $\mathtt{Certified}(2)$（ops 30）。∎

**推论（长度—强度权衡）** 由命题 4.12、4.13：在同一个实例上，**短证书**（$|N|=3$ 个有理数）不闭合、**闭合证书**需 $2^{3}=8$ 个势值；在 $n=8$ 的单原子族上二者字段数分别是 $11..16$ 与 $256$（E2 长度行）。加上定理 4.11 的条件性下界，"短、完备、多项式可验"三者不可无条件兼得。

### 4.6 分支限界树到证书的精确翻译

**命题 4.14（残差 Bellman 恒等式与有效分支集）** 在定义 3.1 的条件下，记 $M(S):=\operatorname{price}(T,S,G)$（以 $S$ 为初始状态，其余同 $T$）。则
(i) $M(S)\in[0,\,n\max_r c_r]\cup\{+\infty\}$，且被某条长 $\le n$ 的合法序列达到；
(ii) $G\subseteq S\Rightarrow M(S)=0$；
(iii) $G\not\subseteq S$ 且 $\mathcal A^+(S)=\varnothing\Rightarrow M(S)=+\infty$；
(iv) $G\not\subseteq S$ 且 $\mathcal A^+(S)\neq\varnothing\Rightarrow M(S)=\min_{r\in\mathcal A^+(S)}\big(c_r+M(S\cup B_r)\big)$。

*证明*：(i) 沿合法序列的状态严格增长（$S_t\supsetneq S_{t-1}$），故长度 $\le n$；合法序列只有有限多条，取最小者。(ii) 空序列即覆盖。(iii) 由 $\mathcal A^+(S)=\varnothing$，凡在 $S$ 可执行的规则都不改变状态，故从 $S$ 出发的任何合法序列终态仍是 $S$，而 $G\not\subseteq S$。(iv) 记右端为 $R$。**($\le$)** 对每个 $r\in\mathcal A^+(S)$：先执行 $r$（前置 $A_r\subseteq S$ 满足），再接一条从 $S\cup B_r$ 出发达到 $M(S\cup B_r)$ 的最优序列；拼得的序列合法（后继只依赖状态）并覆盖 $G$，代价 $c_r+M(S\cup B_r)$，故 $M(S)\le c_r+M(S\cup B_r)$ 对每个 $r$ 成立。**($\ge$)** 取一条最优序列 $\pi=(r_1,\dots,r_m)$；因 $G\not\subseteq S$ 且空序列不覆盖，有 $m\ge 1$。由定义 3.2 的合法步条件 $S\cup B_{r_1}\ne S$，故 $r_1\in\mathcal A^+(S)$。后缀自 $S_1=S\cup B_{r_1}$ 起合法并覆盖 $G$，故 $C(\pi)-c_{r_1}\ge M(S_1)$，于是 $M(S)\ge c_{r_1}+M(S_1)\ge R$。∎

（注：证明只用两条 —— **(a) 后继只依赖状态**（Markov 性）与 **(b) 定义 3.2 的合法步条件**（每步改变状态，故首步即属 $\mathcal A^+(S)$，不再需要删去无操作步，Rev.15）。**不**用到“状态只增”（单调性）；这一点在 §4.8 的删除情形要用到。）

**定理 4.15（B&B 树 → 证书 的翻译、soundness 与长度）** 设 $\mathfrak T$ 是 $T$ 上的 B&B 树（定义 3.8），每个 $\mathtt{Prune}$ 叶的 $\beta_v$ 在 $T_v$ 上通过 J1，$\pi$ 是合法覆盖路径、$U=C(\pi)$。若
(A) 每个 $\mathtt{Prune}$ 叶：$g_v+L(v)\ge U$；
(B) 每个 $\mathtt{Feas}$ 叶：$g_v\ge U$；
则 $\operatorname{price}(T,G)=U$ 且 $\pi$ 最优；从而 $\mathrm{cert}=(\mathfrak T,\pi)$ 通过 JB0–JB5 且 $V$ 回 $\mathtt{Certified}(U)$。长度 $O(|\mathfrak T|\cdot(\ell_{\max}+n))$ 字段，验证代价
$$O\big(|\mathfrak T|\cdot(n+|\mathcal R|)\big)+\sum_{v\in\mathtt{Prune}}\operatorname{cost}_{J1}(\beta_v),$$
其中 $\operatorname{cost}_{J1}$ 由所取节点界族决定：COVER-LP 为 $O(|\mathcal R|\cdot n)$；COVER-DP / GRA 为 $O(2^{|N|}|\mathcal R|)$ / $O(2^{|J|}|\mathcal R|)$；**CUT/CUT$\Sigma$ 为 $O(|\mathcal R|\cdot n)$、瓶颈 CUT 为 $O(|\mathcal R|^2+|\mathcal R|n)$（第三轮更正，命题 4.24、4.25；第二轮写的“$O(2^n|\mathcal R|)$”据此撤回）**。

*证明*：对 $\mathfrak T$ 自叶向上归纳证
$$(\star)\qquad g_v+M(S_v)\ \ge\ U\qquad\text{（每个节点 }v\text{）}.$$
- $\mathtt{Feas}$ 叶：$M(S_v)=0$（命题 4.14(ii)），$(\star)$ 即 (B)。
- $\mathtt{Infeas}$ 叶：$M(S_v)=+\infty$（命题 4.14(iii)），$(\star)$ 平凡。
- $\mathtt{Prune}$ 叶：$\beta_v$ 有效 $\Rightarrow M(S_v)\ge L(v)$（命题 4.1–4.4 在残差实例 $T_v$ 上逐族应用；$T_v$ 仍是定义 3.1 的系统），故 $g_v+M(S_v)\ge g_v+L(v)\ge U$ 由 (A)。
- 内部节点：由 (T1) 与命题 4.14(iv)，$M(S_v)=\min_{r\in\mathcal A^+(S_v)}(c_r+M(S_{v\cdot r}))$；而 $g_{v\cdot r}=g_v+c_r$，故 $g_v+M(S_v)=\min_{r\in\mathcal A^+(S_v)}(g_{v\cdot r}+M(S_{v\cdot r}))\ge U$ 由归纳假设。
取根（$\pi_{\mathrm{root}}$ 空、$g=0$、$S=S_0$）得 $\operatorname{price}(T,G)=M(S_0)\ge U$；再由命题 4.5，$\operatorname{price}\le C(\pi)=U$。故等号成立、$\pi$ 最优；JB0–JB5 的检查逐条对应 (T0)(T1)(T2) 与 (A)(B)（JB0 即 (T2) 的约定“可行状态必为叶”，Rev.15 补齐），故 $V=\mathtt{Certified}(U)$。∎

**推论 4.16（与四族的对应、严格更强、完备性方向）**
(a) **包含**：单节点树（根即 $\mathtt{Prune}$ 叶）等价于四族证书——取 $\beta_{\mathrm{root}}$ 为该族在 $T$ 上的对象；长度 $O(\ell_{\max}+n)$。故 BBT 族是 {CUT, CUTΣ, COVER-LP, COVER-DP} 的扩张。
(b) **严格更强**：命题 4.13 的 3 原子实例上根层 LP $=3/2<U=2$，单节点树无法闭合；深度 1 的树（根 + 3 个 $\mathtt{Prune}$ 叶，节点界取残差 LP 值 $L(v)=1$）满足 (A)：$g_v+L(v)=1+1=2\ge U$，闭合。实测（E3）：BBT 族 4 节点 / 21 字段 / `Certified(2)` / 验证 ops 58，单节点 LP 族 `Unknown("gap")` / ops 20。
(c) **完备性方向**：节点界取精确残差值 $L(v)=M(S_v)$ 时，全分支树（每个未覆盖节点展开 $\mathcal A^+(S_v)$）的叶只有 $\mathtt{Feas}$（$g_v\ge\operatorname{opt}$）或 $\mathtt{Infeas}$，深度 $\le n$，故 (A)(B) 自动成立 —— BBT + 精确节点界是**完备**证书族。于是"完备"不必等于"指数长"：同一实例上 COVER-DP 要 $2^{|N|}$ 字段，而树形族要 $O(|\mathfrak T|(n+\ell_{\max}))$，且 $\mathfrak T$ 可以多项式小（命题 4.20）。
(d) **LP 分支限界**：节点界取 COVER-LP 族时，BBT 族就是"LP 界 B&B 的证明系统"，一般严格强于根层 LP（(b)），其长度下界即树规模下界（§4.7）。

**定理 4.17（多项式可验的 B&B 树族 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$；条件已证）** 设 $\mathcal B$ 是一族 BBT 证书，使：(1) 对每个**可达**实例 $T$（$\operatorname{price}(T,G)<+\infty$）与每个整数 $k$，若 $\operatorname{price}(T,G)\ge k$，则存在 $\mathrm{cert}\in\mathcal B$ 经 JB0–JB5 通过且其 $U\ge k$；(2) 每个 $\mathrm{cert}\in\mathcal B$ 的字段数 $\le\mathrm{poly}(|T|)$，且 JB0–JB5 可在 $\mathrm{poly}(|T|)$ 时间内跑完。则 $\mathrm{NP}=\mathrm{coNP}$。

*证明*：由定理 4.15，$\mathrm{cert}$ 通过 JB0–JB5 $\Rightarrow U=\operatorname{price}(T,G)$；配上 (1) 得 $U\ge k$。取 $V'$ 为"猜 $\mathrm{cert}$，跑 JB0–JB5，核 $U\ge k$"，由 (1)(2) 它满足定理 4.11 的三条前提，故 $\mathrm{NP}=\mathrm{coNP}$。∎

*（Rev.15 边界）* 对不可达实例 $\operatorname{price}=+\infty$，不存在覆盖路径 $\pi$，故不存在带 $\pi$ 的 BBT 证书；原 (1) 对这类 $T$ 不可满足、条件命题在它们上为空真。把 (1) 限制到可达实例不削弱结论：单调系统上不可达性由闭包 $O(n|\mathcal R|)$ 判定，且命题 4.10(a) 的 NP-完全归约可限制在可达实例上。

**推论 4.17.1（条件排除；诚实备注）** 若 $\mathrm{NP}\neq\mathrm{coNP}$，则对任何多项式可验的节点界族（如 COVER-LP 族）都存在实例族，使每条**在该族上闭合的**可验 B&B 树有超多项式节点数；特别地，"用 LP 节点界的 B&B 在所有实例上以多项式节点数终止"蕴含 $\mathrm{NP}=\mathrm{coNP}$。这是**条件性**陈述：无条件的树规模指数下界是逐问题类的另一支工作（显式 packing / set covering / TSP 实例上一般 B&B 树的指数下界见 [42]；其节点界型与分支型与本文不同，不能互推）。

**命题 4.18（翻译的障碍：三条前提各不可省）**
(a) **分支不完备（(T1) 失效）**：删去 3 原子例根节点的一个子节点后，其余叶仍满足 (A)，但 $V$ 在 JB1 处回 `branch_incomplete`（E3 实测）。若放弃 (T1)，该树无法排除被删分支上的更优路径；这正是支配/对称剪枝必须随附证明的原因（[44]）。
(b) **节点界不是残差界（(T3) 失效）**：把根层 LP 对偶原封不动当作子节点界，$V$ 回 `lb_support`（E3 实测）：J1 的支撑集按 $N_v=G\setminus S_v$ 检查，界**不可跨节点复用**；这是"节点下界不可组合"的直接形式。
(c) **节点界不可验证**：若节点界来自无证书的启发式（"估计还差 10"），则 $\beta_v$ 不存在，(T3) 不可满足，翻译不成立；此时该树只能算启发式过程，不产生证书。→ 这条把第一轮 §4.6 的 [缺口] 2（本轮改写为 §4.9 之 2）的"未形式化"变成了**定义上的要求**：翻译定理的前提就是每个剪枝叶带可验证 $\beta_v$。

**Rev.15 注记（JB0：可行内部节点与验证器 soundness）** 原 JB1–JB5 只核 (T0)(T1) 与已声明的叶类，没有核定义 3.8 (T2) 的约定“$G\subseteq S_v\Rightarrow v$ 是 $\mathtt{Feas}$ 叶”（**定义性观察**：缺口在检查清单，不在定义）。反例（F-01）：$J=\{a,b\}$、$G=\{a\}$、$S_0=\varnothing$；$r_1:\varnothing\to\{a\}(1)$、$r_2:\{a\}\to\{b\}(1)$、$r_3:\varnothing\to\{a\}(2)$。树取根为 Internal，子节点 $r_1$ 与 $r_3$；$r_1$ 的子节点状态 $\{a\}$ 仍标 Internal（已被 $G$ 覆盖）并继续展开 $r_2$ 到可行叶 $\{a,b\}$；$r_3$ 的子节点 $\{a\}$ 为 Feas 叶；见证 $\pi=(r_3)$、$U=2$。原 JB1–JB5 全部通过并回 $\mathtt{Certified}(2)$，但 $\operatorname{price}=1$（$r_1$ 或 $r_3$）。因此**原“通过 JB0–JB5 即 Certified”的验证器 soundness 声称已撤回（原已证，Rev.15）**；定理 4.15 对满足定义 3.8（含 T2 约定）的真正 B&B 树的归纳证明不受影响，但要作为**验证器**定理必须加 JB0。Rev.15 在 JB1 前增 JB0 并修 `bb_verify` 的 Internal 分支；补后 JB0–JB5 的 soundness 重新成立（定理 4.15 的结论改为“通过 JB0–JB5”）。原型新增第 4 条翻译负对照：该伪造树被 `Invalid("feasible_internal_node")` 拒绝（读数见 `experiments/p10-e3-bb-cert-translation.md` 与 §7.5；这是**自检读数**，验证器与构造器仍同实现同定义，不是独立第二实现）。

### 4.7 证书长度下界：三个层次

先把三件不同的事分开：

| 层次 | 陈述 | 现状 |
| --- | --- | --- |
| (i) 无条件 | 某实例族上任何该族证书都超多项式 | **[缺口]**（等价于证明复杂度下界；对照 [22,46] 对特定命题证明系统的指数下界、[45] 单调电路型技术） |
| (ii) 条件下 | 多项式长度完备族 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$（定理 4.11、4.17） | 已证（条件） |
| (iii) 特定族 | 给定族内的长度—强度权衡与计数下界 | 已证（命题 4.12、4.13、4.19、4.20） |

**命题 4.19（加性证书族的间隙 $\Theta(\log|J|)$）** 设 $k\ge1$，$m=2k$。实例 $I_k$：$J_k=\{a_T:\ T\subseteq[m],\ |T|=k\}$，$|J_k|=\binom{2k}{k}$；$S_0=\varnothing$，$G_k=J_k$；$\mathcal R_k=\{r_i:i\in[m]\}$，$A_{r_i}=\varnothing$，$B_{r_i}=\{a_T:i\in T\}$，$c_{r_i}=1$。则
(a) $\operatorname{price}(I_k)=L_{\mathrm{cover}}(I_k)=k+1$；
(b) $L^{\mathrm{LP}}_{\mathrm{cover}}(I_k)=m/k=2$；
(c) 相对间隙 $1-\frac{2}{k+1}=1-O(1/\log|J_k|)$，且 $k\sim\tfrac12\log_2|J_k|$；
(d) 字段数：COVER-LP 族 $|J_k|$；COVER-DP 族 $2^{|J_k|}$；BBT 族（LP 节点界）$O(|J_k|\cdot (2k)!/k!)$，节点去重后 $\Theta(\sqrt{k}|J_k|)$、字段 $O(k^{3/2}|J_k|)$（Rev.15 修正）。

*证明*：(a) 指标集 $I$ 覆盖全部 $k$-子集 $\iff|[m]\setminus I|\le k-1\iff|I|\ge m-k+1=k+1$；取任意 $k+1$ 个指标可达。因 $A=\varnothing$、$S_0=\varnothing$，由命题 4.3 与命题 4.5 夹逼得 $\operatorname{price}=L_{\mathrm{cover}}=k+1$。(b) 对偶可行域 $\{y\ge0:\forall i,\ \sum_{T\ni i}y_{a_T}\le1\}$。把 $m$ 条约束相加：$k\sum_T y_{a_T}\le m$，故目标 $\le m/k=2$；取 $y_{a_T}\equiv 1/\binom{m-1}{k-1}$，每条约束取等，目标 $=\binom{m}{k}/\binom{m-1}{k-1}=m/k=2$，达到上界。(c) 由 (a)(b)；由 $\binom{2k}{k}\asymp 4^k/\sqrt{\pi k}$ 得 $\log_2|J_k|=2k-\tfrac12\log_2(\pi k)+O(1)$，即 $k\sim\tfrac12\log_2|J_k|$（Rev.15 修正：原写 $k=\log_2|J_k|(1+o(1))$ 差一个因子 2），相对间隙仍为 $1-O(1/\log|J_k|)$。(d) 前三项由定义 3.6，树形项由命题 4.20。∎

（诚实标注：**间隙本身是已有的**——集合覆盖 LP 的整数间隙 $\Theta(\log n)$ 见 Lovász [40]、贪心 $H_n$ 见 Chvátal [19]；本命题的增量是把经典间隙读成"证书长度—强度"分层：长度 $|J_k|$ 的族在该族上相对间隙 $1-O(1/\log|J|)$，而长度 $|J|^2$ 的树形族闭合。）

**命题 4.20（树形证书长度 = 节点数 × 单节点长；该族上的计数下界与 DP 分离）**
(a) 由定义 3.9：$|\mathrm{cert}(\mathfrak T,\pi)|\le|\mathfrak T|(n+1)+|\mathsf{Prune}|\cdot\ell_{\max}+n$。
(b) 在 $I_k$ 上取 LP 节点界：深度 $t<k$ 的节点有 $g_v+L(v)=t+\frac{m-t}{k}$（$m=2k$；残差 LP $=\frac{m-t}{k}$，由命题 4.19(b) 的对称论证，铺 $y\equiv c$ 取等）。要求 (A) 即 $t+\frac{2k-t}{k}\ge k+1\iff t\ge k$；可行叶需 $G\subseteq S_v$，即 $t\ge k+1$。故每个叶深度 $\ge k$，节点数 $\ge\binom{2k}{k}=|J_k|$（深度 $k$ 的不同状态数），于是 $|\mathrm{cert}|=\Omega(|J_k|)$ 字段。
(c) 上界：全分支**前缀**树（不合并同状态）节点数 $=\sum_{t=0}^{k}\frac{(2k)!}{(2k-t)!}$（实测 $k=2$：17；$k=3$：157；$k=4$：2081）；若合并相同状态的节点，节点数 $\le\sum_{t\le k}\binom{2k}{t}=\Theta(\sqrt{k}|J_k|)$（$\sum_{t\le k}\binom{2k}{t}\asymp\tfrac12 4^k$，而 $|J_k|\asymp 4^k/\sqrt{\pi k}$，比值 $\Theta(\sqrt{k})$；Rev.15 修正），字段 $O(k^{3/2}|J_k|)$（仍 $\le O(|J_k|^2)$）。
(d) **分离**：同一实例族上 COVER-DP 需 $2^{|J_k|}$ 字段（$k=3$：$2^{20}$；$k=4$：$2^{70}$），树形族需 $O(|J_k|)\dots O(|J_k|(2k)!/k!)$ 字段。

*证明*：(b) 残差实例的原子是避开所选 $t$ 个指标的 $k$-子集；铺 $y\equiv c$：约束 $c\binom{m-t-1}{k-1}\le1$ 取等给出目标 $\binom{m-t}{k}/\binom{m-t-1}{k-1}=\frac{m-t}{k}$；反向把 $m-t$ 条约束相加得 $k\sum y\le m-t$。(c)(d) 由计数与定义 3.9。∎

（**该族上的计数下界是多项式，故不能冒充指数下界**：这正是层次 (i) 无条件下界无法用计数法得到的表现；要超多项式必须换到"$\mathcal A^+$ 与状态都爆炸"的问题类，即 [42] 那一支。）

**（第三轮补充）层次 (iii) 的两行新登记**：命题 4.24、4.25 把 CUT 族从“需枚举 $2^n$ 的重算”挪到了**多项式长度 + 多项式验证**这一类（字段 $O(|G|)$ 或 $O(1)$，验证 $O(|\mathcal R|n)$ 或 $O(|\mathcal R|^2+|\mathcal R|n)$），但它们**不完备**（命题 4.27 的两个反例：链式实例与带不可达前置的干扰规则实例，相对间隙均 $\to1$）。因此层次 (iii) 现在分两档：

| 档 | 族 | 长度 | 验证 | 完备 |
| --- | --- | --- | --- | --- |
| 多项式长度 | COVER-LP、CUT/CUT$\Sigma$、BOT | $O(\lvert N\rvert )$ / $O(\lvert G\rvert )$ / $O(1)$ | $O(\lvert\mathcal R\rvert n)$ | **否**（命题 4.13、4.27） |
| 指数长度 | COVER-DP、GRA | $2^{\lvert N\rvert }$ / $2^{\lvert J\rvert }$ | $O(2^{\cdot}\lvert\mathcal R\rvert )$ | **是**（$c\ge0$；命题 4.12、4.26） |

这张表就是本文对“长度—强度权衡”的最终陈述形态：**没有任何已知族同时落在“多项式长度”与“完备”两列**，而“存在这样一族”就是定理 4.11 的条件（推论 4.26.1）。

### 4.8 负代价与非单调：失效边界与恢复条件

**命题 4.21（负代价 + 允许状态不变的步 $\Rightarrow\operatorname{price}=-\infty$）** 若删去定义 3.2 的合法步条件（只要求 $\mathrm{ex}$，允许 $S_t=S_{t-1}$；这是 Rev.15 之前的旧定义），且存在 $r,S$ 使 $A_r\subseteq S$、$S\cup B_r=S$、$c_r<0$，则从该 $S$ 出发 $\operatorname{price}=-\infty$，且旧定义下“下确界可达”“最长合法序列 $\le n$”同时失效。实例 N1（$J=\{a\}$，$G=\{a\}$，$r_0:\varnothing\to\{a\}(5)$，$r_1:\varnothing\to\{a\}(-1)$）：长度 $\le L$ 的最小覆盖代价 $=-L$（$L=1..6$ 实测 $-1,-2,\dots,-6$）；改要求状态严格增长后 $\operatorname{price}=-1$（有限）。

**命题 4.22（严格增长 + 负代价：四族的位置）** 设状态严格增长（故每条规则至多用一次），但允许 $c_r<0$。则
(a) **命题 4.1 失败**：N2（$J=\{a,b\}$，$G=\{a,b\}$，$r_0:\varnothing\to\{a\}(3)$，$r_1:\varnothing\to\{b\}(3)$，$r_2:\{a\}\to\{b\}(-10)$）上 $\operatorname{price}=-7$ 而 $L^{\mathrm{hier}}_{\mathrm{cut}}=3$。原因：命题 4.1 的证明用"$C(\pi)\ge c_{r_{t^*}}$"，需 $c\ge0$；**即使状态图无环也不够**（N2 无环）。
(b) **LP 族失去可行解**：若某 $r$ 有 $c_r<0$，则约束 $\sum_{a\in B_r\cap N}y_a\le c_r$ 与 $y\ge0$ 冲突（若 $B_r\cap N=\varnothing$ 则要求 $0\le c_r$）；故该实例上 COVER-LP 族**无任何证书**。
(c) **COVER-DP 族的 J1 约束系统不可满足**：取 $m=\varnothing$，约束为 $h[\varnothing]\le c_r+h[\varnothing]\iff0\le c_r$，一条 $c_r<0$ 即破坏全部 $h$。故命题 4.12 的"完备"必须加 $c\ge0$。（原型另有守卫 $L\ge0$，故 N2 上诚实的 DP 证书被回 `Invalid("lb_negative_weight")`：不是误拒，而是该族确无证书。）
(d) **命题 4.3 的边界是"重数可去"**：严格增长下每条规则至多一次，覆盖族仍有效；若允许**有界重复**（每条至多 $s$ 次），则 N3（$J=\{a,b\}$，$G=\{a,b\}$，$r_0:\varnothing\to\{a\}(5)$，$r_1:\{a\}\to\{b\}(-1)$，$s=2$）上 $\operatorname{price}=3$ 而 $L_{\mathrm{cover}}=4$（子集去重）$\Rightarrow L_{\mathrm{cover}}>U$，定理 4.8(b) 的 `lb_above_ub` 不可达性失效。
(e) **恢复**：(R1) $c_r\ge0$，加上 (R2) 序列长度有界（状态严格增长，或"无负环 + 每规则次数有界"），命题 4.1–4.5、定理 4.6、4.15 的全部证明逐字恢复（它们的证明只引这两条）；但 **(R2) 单独不够**（(a)），必须先有 (R1)。

**命题 4.23（删除规则、非负代价：哪些活、哪些死）** 设规则带删除集 $D_r$（$S\mapsto(S\cup B_r)\setminus D_r$），$c_r\ge0$。则
(a) 命题 4.1、4.3、4.4 的证明不变（只用 $c\ge0$ 与 $S_m\subseteq S_0\cup\bigcup_t B_{r_t}$，删除只使包含更紧）；命题 4.2 的证明只用"$|S\cap G|$ 每步至多增 1"（删除允许下降但不破坏"至多增 1"），故四族**仍然全部有效**。
(b) 失效：单调系统里由合法步推出的“状态严格增”与“最长合法序列 $\le n$”（N4：$n=3$，$G=J$，$r_0:\varnothing\to\{a\}$，$r_1:\{a\}\to\{b\}$，$r_2:\{b\}\to\{a,c\}\setminus\{a\}$，$r_3:\{c\}\to\{a\}$，最短覆盖序列长 $4>3$；实测 $\operatorname{opt}=4$，$L_{\mathrm{cut}}=1$，$L^{\mathrm{LP}}=2$，$L_{\mathrm{cover}}=2$，四族均 $\le\operatorname{opt}$）；$2^{|J|}$ 状态上由"严格增"得到的 DAG 退化为一般有向图，简单路径长度界退化为 $2^{|J|}$。
(c) **翻译仍成立**：把 $\mathcal A^+(S)$ 定义为 $\{r:A_r\subseteq S,\ S'\ne S\}$（“状态改变的规则”），命题 4.14 的证明只用 Markov 性与定义 3.2 的合法步（状态改变）条件（见其注），故命题 4.14、定理 4.15 逐字成立；N4 上残差 Bellman 恒等式对 $8/8$ 个状态实测成立。
(d) 仍需注意：COVER-DP 族仍在覆盖松弛意义下有效，但不再保证贴近 $\operatorname{price}$（N4：$L_{\mathrm{cover}}=2$ vs $\operatorname{opt}=4$）；要"完备"须改在**状态图**上做势函数（长 $2^{|J|}$），本篇未给出该族的量化（[缺口]）。

### 4.9 [缺口] 登记

1. **[缺口] 证书长度的无条件下界**：定理 4.11、4.17 都是条件性的。无条件下界需指定证明系统并证其下界（分辨率型 Haken [22]、Urquhart [46]；单调电路型 Alon–Boppana [45] 是同类技术），并要说明它覆盖本文的族；本篇未做。已做的只是特族结论（命题 4.19 的 $\Theta(\log)$ 间隙、命题 4.20 的计数下界），后者在该族上是**多项式**，不能冒充指数下界。
2. **[缺口] 树规模的超多项式下界（逐问题类）**：翻译已形式化（§4.6），剩下的缺口是"哪些问题类上任何可验 B&B 树都超多项式"。无条件结果见 [42]（general B&B 树的显式指数下界实例）；本文的实例族与节点界型与它不同，不能互推。条件性方向见定理 4.17。
3. **[原缺口 3] 负代价/非单调的完备证书族 —— 第三轮已关闭（限删除、非负代价）**：状态图势函数族 GRA（定义 3.11、命题 4.26）sound 且**完备**（可达实例的有限最优值都有证书，取 $h=h^*$；Rev.15 限定可达），长度 $2^{|J|}$、验证 $O(2^{|J|}|\mathcal R|)$；GRA 严格强于删除松弛的 COVER-DP（N4 上 4 vs 2，随机删除族 200/200 vs 35/200）。**残余微缺口（不影响本条的量级结论）**：①负代价 + 无负环下 GRA 的 sound 仍成立（(G2) 的证明只用 telescoping），但本文未给出其完整量化（需 Bellman–Ford 在 $2^{|J|}$ 状态上的求值与长度）；②多项式长度的完备族在 $\mathrm{NP}\ne\mathrm{coNP}$ 下不存在（推论 4.26.1）——这是**条件性**障碍，不是缺口。
4. **[原缺口 4] CUT 族节点界的「重算」性质 —— 第三轮已关闭并部分撤回（命题 4.24、4.25）**：层级切割有闭式 $\operatorname{cut}(X_k)=\min\{c_r:\ |A_r\cap G|\le k,\ (B_r\cap G)\not\subseteq(A_r\cap G)\}$，$O(|\mathcal R|\cdot n)$ 可算可验（原型实测与枚举 0/400 不一致、ops 457 vs 6908）；一般 sup 版 $L_{\mathrm{cut}}$ **等于瓶颈值** $\beta=\min_\pi\max_t c_{r_t}$，可用单调系统的闭包在 $O(|\mathcal R|^2+|\mathcal R|n)$ 内算出（[47] 为瓶颈路径问题的算法文献，[48] 为规划可达性的复杂度文献）。所以第二轮写的“CUT/CUTΣ 需枚举 $2^n$ 状态、树形证书在该族下退化为可复算数值”**是错的，已撤回**。**新登记的缺口换成另一条**（更难，但位置更准）：这三族（层级/求和/瓶颈）**结构性不完备**，相对间隙可达 $1-O(1/m)$（命题 4.27），因为它们是“规则轮廓函数”与“只看最贵一步”的函数，完全不看状态可达性。故多项式长度的下界证明仍只有 COVER-LP 族（不完备，命题 4.19）。原第二条缺口（§6.3 的翻译）**已关闭**：见定义 3.8–3.9、命题 4.14、定理 4.15、推论 4.16、定理 4.17、命题 4.18。

### 4.10 CUT 族的可算化与删除系统的完备证书族（第三轮新增）

本节把两条缺口（§4.9 之 3、4）办掉，并把第二轮的一条自我批评撤回。三件东西的定位不同，先列清：

| 族 | 字段数 | 验证 | 完备？ | 位置 |
| --- | --- | --- | --- | --- |
| CUT（层级）/ CUT$\Sigma$ | $O(\lvert G\rvert )$ | $O(\lvert\mathcal R\rvert n)$ | 否（命题 4.27） | 命题 4.24 |
| BOT（$=L_{\mathrm{cut}}$，瓶颈） | $O(1)$ | $O(\lvert\mathcal R\rvert^2+\lvert\mathcal R\rvert n)$ | 否（命题 4.27） | 命题 4.25 |
| COVER-LP | $\lvert N\rvert $ | $O(\lvert\mathcal R\rvert n)$ | 否（命题 4.13） | §4.5 |
| COVER-DP | $2^{\lvert N\rvert }$ | $O(2^{\lvert N\rvert }\lvert\mathcal R\rvert )$ | 是（$c\ge0$，命题 4.12） | §4.5 |
| GRA | $2^{\lvert J\rvert }$ | $O(2^{\lvert J\rvert }\lvert\mathcal R\rvert )$ | 是（删除 + $c\ge0$，命题 4.26） | 定义 3.11 |

### 4.10.1 层级切割的闭式

**命题 4.24（层级切割族的闭式：多项式可算、多项式可验）** 设 $T$ 为定义 3.1 的系统（单调、非负代价）。对 $k\in\{|S_0\cap G|,\dots,|G|-1\}$，记 $Q_k=\{r\in\mathcal R:\ |A_r\cap G|\le k,\ \Delta_r\neq\varnothing\}$，其中 $\Delta_r:=(B_r\cap G)\setminus(A_r\cap G)$。则

(a) $\operatorname{cut}(X_k)=\min_{r\in Q_k}c_r$（空 min 取 $+\infty$）；
(b) 它关于 $k$ 单调非增，故 $L^{\mathrm{hier}}_{\mathrm{cut}}=\operatorname{cut}(X_{|S_0\cap G|})$、$L^{\Sigma}_{\mathrm{cut}}=\sum_{k=|S_0\cap G|}^{|G|-1}\operatorname{cut}(X_k)$ 可在 $O(|\mathcal R|\cdot n)$ / $O(|\mathcal R|\log|\mathcal R|+|\mathcal R|n)$ 时间内算出；
(c) **证书形式不用枚举状态**：声明下界 $\ell$ 的 CUT 对象就是一个有理数 $\ell$（加至多一个见证规则下标），J1 的核对是“$\forall r\in Q_k:\ c_r\ge\ell$”（并需 $\exists r\in Q_k:\ c_r=\ell$ 以钉住精确值），代价 $O(|\mathcal R|\cdot n)$。因此定理 4.15 的 $\operatorname{cost}_{J1}$ 对 CUT 族是多项式的，第二轮写的 $O(2^n|\mathcal R|)$ **撤回**；
(d) **结构意义**：$\operatorname{cut}(X_k)$ 只依赖每条规则的轮廓 $\big(|A_r\cap G|,\ B_r\cap G\setminus A_r,\ c_r\big)$ 与 $|G|$、$|S_0\cap G|$，**与** $A_r\setminus G$、$B_r\setminus G$ **以及状态可达性无关**。这一条既是 (a) 所以能那么便宜的原因，也是它不完备的原因（命题 4.27）。

*证明*：(a) **(≤)** 取 $r\in Q_k$，记 $a:=|A_r\cap G|\le k$、$\Delta_r\neq\varnothing$。构造 $S\supseteq A_r$ 使 $|S\cap G|=k$ 且 $|S\cap\Delta_r|$ 取最小可能值 $\max(0,\,k-(|G|-|\Delta_r|))$——可行，因为 $A_r\cap G$ 与 $\Delta_r$ 不交且 $a+|\Delta_r|\le|G|$。于是
$$|(S\cup B_r)\cap G|\ \ge\ |(S\cap G)\cup\Delta_r|\ =\ k+|\Delta_r\setminus S|\ \ge\ k+\min(|\Delta_r|,\,|G|-k)\ \ge\ k+1,$$
最后一步用 $\Delta_r\neq\varnothing$ 与 $k\le|G|-1$。故 $(S,r)$ 是跨割步，$\operatorname{cut}(X_k)\le c_r$；对 $r\in Q_k$ 取 min 得 $\le$。
**(≥)** 任取跳割步 $(S,r)$（$S\in X_k$、$A_r\subseteq S$、$S\cup B_r\notin X_k$）。则 $|A_r\cap G|\le|S\cap G|\le k$；又 $|(S\cup B_r)\cap G|\ge k+1>|S\cap G|$，故存在 $x\in(B_r\cap G)\setminus S$；因 $A_r\subseteq S$ 有 $x\notin A_r$，故 $x\in\Delta_r$，即 $r\in Q_k$。于是 $\min_{Q_k}c_r\le c_r$，取下确界得 $\min_{Q_k}\le\operatorname{cut}(X_k)$。∎
(b) $k\mapsto Q_k$ 随 $k$ 单调递增（条件 $|A_r\cap G|\le k$ 在放宽），故 min 非增；其余是计数。(c) 由 (a)：$\ell\le\min_{Q_k}c_r$ 等价于 $\forall r\in Q_k:\ c_r\ge\ell$；钉住精确值还需一个达到者。检查不需知道 $S$，自然不需枚举状态。(d) 由闭式直接读出。∎

### 4.10.2 一般切割界就是瓶颈值

**命题 4.25（$L_{\mathrm{cut}}$ = 瓶颈值：多项式可算、$O(1)$ 字段可验）** 在定义 3.1 的条件下，令
$$\beta(T):=\min_{\pi\ \text{合法且覆盖}\ G}\ \max_{1\le t\le|\pi|}c_{r_t}.$$
则
(a) $L_{\mathrm{cut}}=\sup_X\operatorname{cut}(X)=\beta(T)$（$\sup$ 取遍历全体 $S_0$-$G$ 割）；
(b) $\beta$ 可在 $O(|\mathcal R|^2+|\mathcal R|\cdot n)$ 时间内算出：把规则按 $c_r$ 升序逐个加入，每加入一批算一次**闭包**（$S\leftarrow S\cup\bigcup_{A_r\subseteq S}B_r$ 的不动点）；$\beta$ 是使闭包 $\supseteq G$ 的最小阈值 $\tau$；
(c) **证书**：对象只是一个有理数 $\tau$（字段 $O(1)$）；J1 核对两条闭包：$\operatorname{cl}(S_0,\{c_r<\tau\})\not\supseteq G$ 且 $\operatorname{cl}(S_0,\{c_r\le\tau\})\supseteq G$，代价 $O(|\mathcal R|^2+|\mathcal R|n)$；第一条单独就是下界证明（所以即使只报下界也 sound）；
(d) $L^{\mathrm{hier}}_{\mathrm{cut}}\le\beta$ 恒成立（层级割是割），可严格（E6 实测：E0 族 168/200、多原子族 136/200 严格）；
(e) **不冲突**：$\beta$ 是多项式长度、多项式可验的不完备族，不满足定理 4.11/4.17 的**完备性**前提；且 $\beta$ 在两组 200 例上一次也没闭合（$\beta=\operatorname{opt}$ 计数 0）。

*证明*：(a) 记 $X_\tau=\{S:\ S$ 可由 $S_0$ 采“代价 $<\tau$”的规则到达$\}$。若 $\tau\le\beta$ 则 $X_\tau$ 不含任何 $S\supseteq G$（否则存在覆盖路径且每步代价 $<\tau$，与 $\beta$ 定义矛盾），故 $X_\tau$ 是 $S_0$-$G$ 割；又任一跳割步 $(S,r)$ 必有 $c_r\ge\tau$（否则 $S\cup B_r\in X_\tau$），故 $\operatorname{cut}(X_\tau)\ge\tau$，取 $\sup$ 得 $L_{\mathrm{cut}}\ge\beta$。反向：对任意割 $X$（$\operatorname{cut}(X)=\gamma$），取一条达到瓶颈的最优路径 $\pi^*$；其轨迹从 $S_0\in X$ 走到 $S_m\notin X$，有首个跳割步，其代价既 $\ge\gamma$ 又 $\le\beta$，故 $\gamma\le\beta$，对 $X$ 取 $\sup$ 得 $L_{\mathrm{cut}}\le\beta$。
(b) 单调系统（效应只增）下，“从 $S$ 用规则集 $\mathcal R'$ 可达”等价于 $S$ 含于闭包 $\operatorname{cl}(S,\mathcal R')$（闭包是唯一极大可达状态：应用更多规则不会关掉任何规则的可执行性）。故 $\beta=\min\{\tau:\ \operatorname{cl}(S_0,\{c_r\le\tau\})\supseteq G\}$，按 $c_r$ 排序后只需至多 $|\mathcal R|$ 次闭包，每次 $O(|\mathcal R|n)$。
(c)(d)(e) 由 (a)(b) 与定义 3.3、定理 4.11 的假设。∎

*诚实标注*：瓶颈路径问题的**算法**属已有工作（[47]；[48] 给了无删除/单调规划可达性的复杂度背景）；本命题的增量不在算法而在**把 $\sup_X\operatorname{cut}(X)$ 读成一个 $O(1)$ 字段的证书并给出闭式性**。另一个不得误读的点：$\beta$ 只是“最贵一步”的值，一般远小于 $\operatorname{price}$（$\beta\le\operatorname{price}$ 是平凡的：总代价 $\ge$ 单步代价）；两者差距在**比值上无界**（链式实例：$\beta=1$、$\operatorname{price}=m$）。

### 4.10.3 删除系统的完备族（GRA）

**命题 4.26（状态图势函数族 GRA：sound、完备、长度 $2^{|J|}$）** 设 $T'$ 是定义 3.10 的带删除系统，$c\ge0$，$D\subseteq 2^J$，$h:D\to\mathbb Q$。

(a) **sound**：若 (G0)(G1)(G2) 成立，则对 $T'$ 上每条合法覆盖序列 $\pi$，$C(\pi)\ge h(S_0)$；特别地 $h(S_0)\le\operatorname{price}(T',G)$。
(b) **完备（Rev.15 限定：可达/有限最优）**：设 $\operatorname{price}(T',G)<+\infty$。取 $D^*=\{S:\ h^*(S)<+\infty\}$、$h^*=M$（定义 3.10 的精确残差值），则 $S_0\in D^*$，(G0)(G1)(G2) 全部成立且 $h^*(S_0)=\operatorname{price}$；即**任何可达实例（有限最优值）都有 GRA 证书**（配上最优路径 $\pi^*$ 时 $L=U$，$V$ 回 $\mathtt{Certified}$）。若 $\operatorname{price}=+\infty$，定义 3.11 的证书格式仍要求覆盖路径 $\pi$，本族不提供 $\infty$ 证书；此时 $S_0\notin D^*$、(G0) 不成立，原文的“任何最优值”不成立（Rev.15 撤回该无限定表述）。
(c) **长度与验证**：$|D|\le 2^{|J|}$ 字段，验证 $O(|D|\cdot|\mathcal R|)$；构造 $h^*$ 需在 $2^{|J|}$ 状态上做最短路（非负代价用反向 Dijkstra / 一般情形用 Bellman–Ford），时间 $O(2^{|J|}|\mathcal R|)$（非负时带堆的 $O(2^{|J|}|\mathcal R|\log 2^{|J|})$）。
(d) **严格强于删除松弛的 COVER-DP**：COVER-DP 是 GRA 的投影（$h[S]:=h_{\mathrm{cov}}[S\cap(G\setminus S_0)]$，且忽略 $D_r$）：它满足覆盖松弛的 J1 但不必满足状态级的 (G2)。在 N4 上 $h^*$ 给 $4=\operatorname{opt}$ 而 COVER-DP 与 LP 都只给 2；随机删除族（$n=6$，200 例）上 GRA 200/200 闭合，COVER-DP 35/200、LP 31/200。
(e) **$D_r=\varnothing$ 时 GRA 并不退化成 COVER-DP**：此时 GRA 仍完备，但长度为 $2^{|J|}$ 而非 $2^{|G\setminus S_0|}$；COVER-DP 之所以能只用更小的表，是因为它额外用了「目标计数单调不降 + 覆盖松弛（忽略前置）」两条，删除下前者死掉（命题 4.23(b)）、后者本来就只是松弛。

*证明*：(a) 沿路径插标 $S_0,\dots,S_m$。从 $S_m\supseteq G$ 开始逆向归纳：由 (G0) 有 $S_m\in D$；若 $S_t\in D$ 则由 (G1) 的逆否（$S\notin D\Rightarrow$ 其后继 $\notin D$，等价于“后继在 $D$ 则自己在 $D$”）得 $S_{t-1}\in D$。于是对每个 $t$，$S_{t-1},S_t\in D$ 且 $r_t$ 在 $S_{t-1}$ 可执行，由 (G2) 得 $h(S_{t-1})\le c_{r_t}+h(S_t)$。相加得 $h(S_0)\le C(\pi)+h(S_m)\le C(\pi)$，最后一步用 (G0) 的 $h(S_m)\le0$。
(b) (G0)：由 $\operatorname{price}<\infty$ 得 $M(S_0)<\infty$，故 $S_0\in D^*$；$S\supseteq G\Rightarrow M(S)=0$（空序列即覆盖），故 $S\in D^*$ 且 $h^*\le0$。(G1)：若 $S'\in D^*$（存在从 $S'$ 出发的覆盖路径）且 $r$ 在 $S$ 可执行产生 $S'$，则“先执行 $r$ 再接那条路径”是从 $S$ 出发的覆盖路径，故 $S\in D^*$。(G2)：由 Bellman 最优性，对 $S\not\supseteq G$ 与每个从 $S$ 可执行的 $r$ 有 $M(S)\le c_r+M(S')$（“先 $r$ 再最优”拼得一条合法覆盖序列）；$S\supseteq G$ 时 $M(S)=0\le c_r+M(S')$（用 $c\ge0$）。最后 $h^*(S_0)=M(S_0)=\operatorname{price}$。
(c) 计数。(d) 由定义与 E6 读数。(e) 由 $D^*$ 的定义与命题 4.23(b)。∎

**推论 4.26.1（条件性长度障碍；与定理 4.11 一致）** 若存在一族证书与多项式时间验证器，使**每个**带删除、非负代价的实例都有 $\mathrm{poly}(|T'|)$ 字段的 GRA 型证书且验证器 sound 且完备，则 $\mathrm{NP}=\mathrm{coNP}$。

*证明*：单调系统（$D_r=\varnothing$）是带删除系统的特例；限制到它上就给出一族对一切实例完备、多项式长度、多项式可验的下界证书族，直接满足定理 4.11 的三条前提。∎

### 4.10.4 切割族为何不完备（两个显式反例）

**命题 4.27（三层切割界的结构性不完备，相对间隙无界）**

(a) **链式实例** $C_m$：$J=G=\{a_1,\dots,a_m\}$、$S_0=\varnothing$，规则 $r_0:\varnothing\to\{a_1\}$（代价 1）与 $r_i:\{a_i\}\to\{a_{i+1}\}$（代价 1，$i=1..m-1$）。则 $\operatorname{price}=m$（每步最多增一个目标原子），$L^{\mathrm{hier}}_{\mathrm{cut}}=1$（$Q_0=\{r_0\}$），相对间隙 $1-1/m\to1$；而 $L^{\Sigma}_{\mathrm{cut}}=m$（单元增益假设成立，每层 cut 均为 1）。
(b) **带不可达前置的干扰规则**（**仍满足单元增益假设**）：$G=\{a,b\}$、$J=G\cup\{x\}$、$S_0=\varnothing$；规则 $r_1:\varnothing\to\{a\}$（$k$）、$r_2:\{a\}\to\{b\}$（$k$）、$r_3:\{x\}\to\{b\}$（$1$），其中 $x$ 不可得。则 $\operatorname{price}=2k$，而 $L^{\mathrm{hier}}_{\mathrm{cut}}=1$、$L^{\Sigma}_{\mathrm{cut}}=2$、$\beta=k$：三族同时不完备（$k=2$ 时相对间隙最大的为 $3/4$），且各相对间隙随 $k$ 趋于 $1$。
(c) **结论**：三族都是“轮廓函数”或“最贵一步函数”，不辨状态可达性；所以**多项式可算 + 多项式可验**与**完备**不可同时满足。这与定理 4.11、4.17 **不矛盾**：那两条的假设里都有“完备”。反过来，GRA（命题 4.26）完备但 $2^{|J|}$ 字段。

*证明*：(a) $\operatorname{price}=m$：任一覆盖序列需把 $m$ 个原子全部加入，每条规则至多增一个目标原子，故长度 $\ge m$，而链式序列达到 $m$。$Q_0=\{r:|A_r\cap G|=\varnothing,\ \Delta_r\neq\varnothing\}=\{r_0\}$ 得 $\operatorname{cut}(X_0)=1$（其余规则 $A_r\cap G=\{a_i\}$ 大小 1 不属 $Q_0$）；$k\ge1$ 时 $r_0\in Q_k$ 且 $c_{r_0}=1$ 是最小代价，故 $\operatorname{cut}(X_k)=1$，$L^{\Sigma}=m$。
(b) 只有 $r_1,r_2$ 可用（$r_3$ 需 $x$），且 $r_1$ 必须先于 $r_2$，故 $\operatorname{price}=2k$。$Q_0=\{r_1,r_3\}$ 得 $\operatorname{cut}(X_0)=1$；$Q_1\ni r_3$ 得 $\operatorname{cut}(X_1)=1$，故 $L^{\mathrm{hier}}=1$、$L^{\Sigma}=2$。瓶颈：$\tau<k$ 时只能用 $r_3$，闭包不含任何目标原子；$\tau=k$ 时 $r_1,r_2$ 入集，闭包 $\supseteq G$，故 $\beta=k$。单元增益：每条规则 $|B_r\cap G|\le1$ ✓。∎

*诚实边界*：反例 (b) 同时说明“单元增益求和版”即使假设成立也不完备（此前 E2b 只报告了多原子族上假设不成立，未给出单元增益下也不完备的例子）。这是对命题 4.2 重要性的**下修**（它只是有效的下界，不是有区分度的下界）。

### 4.10.5 本节与定理 4.11/4.17 的和谐性

三件本事必须分开说，否则很容易得出“P10 自相矛盾”的误读：

1. **$L_{\mathrm{cut}}$ 多项式可算**（命题 4.24、4.25）：这**推翻**的是“求值必需 $2^n$ 枚状态”的方法论说法，不是任何定理；命题 4.10(b) 的 NP-hard 性只针对 $L_{\mathrm{cover}}$，第三轮把它从“下界求值器普遍 NP-hard”收窄到“$L_{\mathrm{cover}}$ 的求值 NP-hard”。
2. **多项式可验 ≠ 完备**：CUT/CUT$\Sigma$/BOT/COVER-LP 都是多项式可验的，但都不完备（命题 4.27、命题 4.13）。定理 4.11 的条件（3）是“对每个真下界陈述都能出证书”，上述四个族都不满足，故推论 4.11.1 不适用。
3. **完备族的长度**：目前只有 COVER-DP（$2^{|N|}$）与 GRA（$2^{|J|}$）完备；把 GRA 压到多项式长度就是定理 4.11 的逆否（推论 4.26.1），因此在 $\mathrm{NP}\ne\mathrm{coNP}$ 下不可能。

因此本节后“短、完备、多项式可验不可兼得”的结论**字面不变，但分工更准**：短板不在 CUT 的“重算”，而在 CUT 的“不看状态”；同时在非单调情形上，完备性不再只能靠指数长的 COVER-DP，而有了一个定位清楚的 GRA（长度 $2^{|J|}$，与 $2^{|N|}$ 同阶但正确——因为删除下 $S\cap G$ 不是景气的充分统计量）。

---

## 5 三问的语义区分（展开）

命题 4.9 的表格可以再讲清楚一点，因为这是本篇与"只报一个数"的求解器最实质的差别。

**R1 是值，不是命题。**"答案是什么"的输出是一个对象（序列）或一个数（代价）。它没有真假可言，只有"合法/非法"与"最优/非最优"。因此 R1 不需要证明，只需要能被读出。

**R2 是存在见证。**"为什么成立"的输出是一个有限见证：序列 $\pi$ 与逐步检查。它的验证是**局部**的：每一步只看当前状态 $S$ 与规则 $r$（$A_r\subseteq S$？$S'=S\cup B_r$？），以及终态 $G\subseteq S_m$、代价一致。这是 $\mathcal L_0$ 式的有限检查（P4 定义 3 的 R1/R5 风格），成本 $O(|π|n)$，且**与 $2^n$ 无关**。所以 R2 总能回答，只要路径存在。

**R3 是全称否定。**"为什么不存在更低的"输出必须是一个**对所有**合法序列成立的断言。它的自然形式是"存在势/下界 $\phi$ 使每一步都满足 $\phi(S)\le c_r+\phi(S')$ 且 $\phi(S_0)=L$、$\phi(G)=0$"（这就是 LP 对偶与 DP 势函数的统一形式），或者"存在割 $X$ 使每个跨越步的代价 $\ge L$"。这两种形式的验证都是局部约束检查（J1），但它们**存在与否**是难的：命题 4.10(b) 说找 $L_{\mathrm{cover}}$ 是 NP-hard；命题 4.13 说某些族根本无法紧；定理 4.11 说"总能用短证书"是 $\mathrm{NP}=\mathrm{coNP}$。

因此三问的实现策略不同：R2 可以"照抄路径"，R3 必须"造出下界对象"。把 R3 的实现等同于"把 $\pi$ 报一遍"是常见混淆——$\pi$ 证明"存在一条代价 $U$ 的路径"，它**不**证明"不存在更便宜的"。这就是为什么夹逼的闭合（$L=U$）是必要的一步，而不是形式主义的装饰。

---

## 6 最强反驳与回应

**反驳（最强形式）**："上下界夹逼是常识。分支限界里的 incumbent 与 bound 就是上下界，gap 为零就终止；A* 的可采纳启发式就是下界；LP 对偶是标准下界；集合覆盖松弛就是规划里的删除松弛。你们所说的每件事都是这些的重新命名，没有新内容。"

这是正确的**大部分**，我们逐层回应，并把让步写进 claim。

**6.1 承认内核。** 命题 4.1–4.5、定理 4.6 的数学内容是已有基础（割下界 [8,10,12]、可采纳启发式 [3,4,5]、删除松弛 $h^{\max}$ [15]、弱对偶 [13,14]）。C-P10-01 的备注与 C-P10-10(a) 明确写"属已有基础"，不声称新颖性。若反驳只针对这些不等式，我们接受。

**6.2 三件分支限界没有做的事。** (i) **对象 vs 过程**：分支限界维护的 bound 是搜索过程的状态量，随分支策略、剪枝顺序、节点处理次序变化；本篇要求 $L$ 与 $\mathfrak P$ 是**事后可独立核查的对象**——把证书交给第三方，不需要知道它是怎么被搜索出来的。第二轮把这条推进了一步：树的**轨迹本身**也可以成为这样的对象（定义 3.8–3.9、定理 4.15），代价是节点界必须逐节点带残差证书、且分支必须完备（命题 4.18 的三条反例）。(ii) **长度与完备性的量化**：本文给出两个显式证书族（LP 与 DP）的长度（$O(|\mathcal R|+|J|)$ 与 $2^{|N|}$）、验证代价（多项式与指数）、以及完备性的边界（命题 4.12、4.13 的显式间隙例）；分支限界的文献主要关心求解时间，不关心"证明长度"这个量。(iii) **判定层的复杂度**：命题 4.10 与定理 4.11 把"证明最优"这件事的复杂度类型钉住（coNP 型、条件性长度下界），这不是"常识"的一部分。

**6.3 两者可互相翻译——第二轮已形式化。** 第一轮我们把这条列为**论证**（最大弱点）；第二轮给出完整链条：定义 3.8（B&B 树：前缀、$\mathcal A^+(S)$ 全分支、叶三类）与定义 3.9（节点界证书、树形证书族 BBT、检查 JB0–JB5）；命题 4.14（残差 Bellman 恒等式，证明只用 Markov 性与定义 3.2 的合法步条件）；定理 4.15（翻译与 soundness：**若每个剪枝叶在残差实例上有有效下界 $\beta_v$ 且 $g_v+L(v)\ge U$，每个可行叶 $g_v\ge U$，则 $\operatorname{price}=U$**，长度 $O(|\mathfrak T|(\ell_{\max}+n))$，验证 $O(|\mathfrak T|(n+|\mathcal R|))+\sum_v\operatorname{cost}_{J1}(\beta_v)$）；推论 4.16（单节点树 = 四族证书；3 原子例上深度 1 的树严格强于根层 LP；取精确节点界时完备）；定理 4.17（多项式可验树族 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$，条件已证）；命题 4.18（三条障碍：分支不完备 / 非残差节点界 / 界不可验证，前两条都有被验证器拒绝的实测）。
  因此"父节点的界是否由子节点的界合成"这个问题现在有明确答案：**不合成，而是各自作为残差实例上的证书独立检查，再由 (A)(B) 与 Bellman 恒等式在归纳里闭合**。剩下的缺口（[缺口] 2）已改为"树规模的超多项式下界"（逐问题类，[42]），而不是"翻译是否存在"。**这是第二轮关闭的最大理论弱点；现在我们承认的最薄弱处换成"无条件的证书长度下界"（§4.9 之 1）。**

**6.4 反驳的最强版本：一个让步。** 如果反驳者说"在随机稀疏实例上，你们的界族弱得几乎没用"，我们接受，并且有数据：单原子新增族（含 P6-E4 的实例族）中每条规则只加一个原子，集合覆盖松弛退化为逐原子取最小，$L^{\mathrm{LP}}=L_{\mathrm{cover}}$ 出现 200/200 次；层级切割下界平均只有 $0.1210\operatorname{opt}$；多原子族上平均相对间隙 0.3453（DP 族）。所以本篇**不**主张"这个界族好用"，只主张"这个接口与它的复杂度/长度性质是清楚可量化的"。把界做强（前置感知松弛、子问题分解、IDA* 剪枝复用）是另一件事，且与已有启发式搜索文献直接接轨。

**6.5 反驳之后剩下的增量（可检验）。** 三条可检验的增量：(a) 三值验证器与负对照（E1：7/7 变异被拒、0 误拒、$\mathtt{Certified}\Rightarrow=\operatorname{opt}$）；(b) 长度—强度权衡的构造与读数（E2/E2b/E3：LP 验证 41→105 vs DP 202→114714）；(c) 条件性长度定理与显式间隙例（定理 4.11、命题 4.13）。若这三条也被认为"早已有之"，我们愿意接受"本篇是综述性重述"的定位。**更进一步的反驳**会更准：规划一侧 [43] 已经给出"下界证书 + 第三方验证 + 由 A* 产生最优性证明"，MIP 一侧 [41,44] 已有验证方案与带证书剪枝；对此我们的让步是：**"可验证最优性证书"这一想法本身不是新的（C-P10-10(b) 已按此改写）**，剩下可争的是 (i) 三值验证器与 $\mathcal L_0/\Pi$ 的接口、(ii) B&B→cert 的定理与长度公式、(iii) 长度分层（$\Theta(\log)$ 间隙族、树形/DP 分离）、(iv) 负代价/删除的失效边界这四条，它们都能被逐条检验；但至今我们未在文献中找到把"三问的见证类型分离 + 三值验证器 + 证书长度的条件性下界"一起给出的表述（检索词与结果见 `refs.md` 的核验记录与"待核实"条目）。

**6.6 第三轮：撤回一条自我批评，并对新结果自我设限。** 第二轮我们把“CUT 族的验证实为重算（$O(2^n|\mathcal R|)$）”当作本文**最诚实的结构结论**之一挂在嘴上（§4.2 注记、§8.3）。第三轮发现这句话是错的：层级切割有闭式（命题 4.24）、一般 sup 版等于瓶颈值（命题 4.25），两者都是 $O(|\mathcal R|n)$ 量级的多项式重算。对反驳者来说这本是“免费的分”，但我们把它当错的东西改回来：**一个理论的诚实性不在于自贬多狠，而在于自贬是不是真的**。随之而来的代价是必须接受新的弱处：（a）CUT 族从“贵但可能强”变成“便宜但结构性弱”（反例见命题 4.27，且这是任意大的相对间隙，不是常数）；（b）非单调情形虽然有了完备的 GRA，但它的长度 $2^{|J|}$，把“删除下的完备证书”从“未给”降级为“给了但指数”；把它多项式化就是 $\mathrm{NP}=\mathrm{coNP}$（推论 4.26.1）——所以若反驳者说“你们的完备族都指数长”，我们接受，并指出这正好是本文定理 4.11 的意思。

**对反驳者可能的下一句的反预判**：“$L_{\mathrm{cut}}$ 只是瓶颈值，这不是图论里 max–min 对偶的常识吗？”——**对**，我们不声称算法新（[47]）；新的是把 $\sup_X\operatorname{cut}(X)$ 写成一个 $O(1)$ 字段、两次闭包即可核的**证书**，以及把它和层级版、求和版、LP 版放在同一张长度—完备性表里。若这一条也被认为已有，我们只保留一个更小的增量：**定理 4.15 的 $\operatorname{cost}_{J1}$ 项现在对四个族已知**（LP、CUT/CUT$\Sigma$/BOT、DP、GRA），所以“翻译的代价”不再有任何未知项。

---

## 7 实验

实验设计与读数的全部细节见 `experiments/p10-e0-bounds-ladder.md`、`p10-e1-verifier-controls.md`、`p10-e2-certificate-tradeoff.md`、`p10-e3-bb-cert-translation.md`、`p10-e4-negcost-nonmonotone.md`、`p10-e5-cut-and-potential.md`；原型 `experiments/p10_proto/src/main.rs`（零依赖 Rust）；产物 `experiments/p10_proto/results-实验数据/p10_proto_output.txt`（**77 行**；前 47 行与第一轮逐位相同，64 行以前与第二轮逐位相同，新增 E6 一段）。构建：`CARGO_TARGET_DIR=$HOME/build/p10b-target cargo build --release --offline`。

### 7.1 E0：复现 E4 + 下界阶梯

判据：违反 $L\le\operatorname{opt}\le U$ 的次数为 0；复现 P6-E4 的三个读数（0、30、0.1547）；单元增益求和版不越界；$n=2$ 小例闭合。

读数：违反 0/200；闭合 30/200；平均相对间隙 0.1547——三项与 `p6_proto` 输出**逐位一致**。下界阶梯（同族 200 实例的平均 $L/\operatorname{opt}$）：$L^{\mathrm{hier}}_{\mathrm{cut}}=0.1210\;<\;L^{\Sigma}_{\mathrm{cut}}=0.3962\;<\;L_{\mathrm{cover}}=0.9323$，且 $\sum_k\operatorname{cut}(X_k)>\operatorname{opt}$ 出现 0 次（支持命题 4.2）；四族闭合次数中切割族 0、DP/LP 30。

### 7.2 E1：三值验证器的负对照

判据：诚实证书 0 误拒；$\mathtt{Certified}\Rightarrow=\operatorname{opt}$；7 项变异全被拒且失败码吻合；预算耗尽得 $\mathtt{Halt}$；有间隙实例得 $\mathtt{Unknown}$。

读数：DP 族 200 实例 $\mathtt{Certified}=30$、$\mathtt{Unknown}=170$、$\mathtt{Invalid}=0$、$\mathtt{Halt}=0$；$\mathtt{Certified}$ 全部等于精确 opt（0 例外）；LP 族 200 实例 0 误拒；M1–M7 共 7 项变异 7/7 通过；预算=3 得 $\mathtt{Halt}$；有间隙实例（$L=34,U=36,\operatorname{opt}=34$）得 $\mathtt{Unknown}$。基准实例 $\operatorname{opt}=22$ 与 E4 实例 2 一致（交叉校验）。

### 7.3 E2/E2b：长度—强度、整数间隙

读数：$n=3$ 间隙例 LP $=3/2$、DP $=2$、$\operatorname{opt}=2$（$V$：LP 族 $\mathtt{Unknown}$、DP 族 $\mathtt{Certified}$）；字段数 LP 11..16 vs DP 256（$n=8$）；多原子族 200 实例中 $L^{\mathrm{LP}}<L_{\mathrm{cover}}$ 出现 13 次（最大相对分离 8.82%：$\operatorname{opt}=17$、$L_{\mathrm{cover}}=11$、$L^{\mathrm{LP}}=9.5$、$L^{\mathrm{hier}}_{\mathrm{cut}}=5$、$U=17$），LP 族闭合 34 少于 DP 族 35；多原子族平均相对间隙 0.3453（DP）/0.3494（LP）。

### 7.4 E3：规模对照

$n=4\to12$：LP 证书字段 8→24、验证操作数 41→105；DP 证书字段 16→4096、验证操作数 202→114714；$n=5,6,8$ 的实例 LP 族闭合、其余未知。说明：**验证一个已给定的短证书的代价与状态空间大小无关；但找到它、或换成闭合所需的证书，代价随 $2^n$ 增长**。

### 7.5 E4（第二轮新增）：B&B 树 → 证书 的翻译

判据：3 原子间隙例上 BBT 族闭合而单节点 LP 族不闭合；三个翻译负对照被拒且失败码吻合；子集族（命题 4.19）上 BBT 闭合且节点数等于解析计数；E0 族 200 实例上 `Certified` 恒等于精确 $\mathrm{opt}$、0 `Invalid`、0 触上限。

读数：间隙例（$n=3$、$\operatorname{opt}=2$）单节点 LP 族 `Unknown("gap")`（相对间隙 0.250、ops 20），BBT 族 **4 节点 / 3 剪枝叶 / 深度 1 / 21 字段 / `Certified(2)` / ops 58**；负对照 3/3 —— 删子节点 `branch_incomplete`、根直接剪枝 `node_bound_insufficient`、把根的对偶当子节点界 `lb_support`；子集族 $k=2$：$|J|=6,\mathrm{opt}=3,L^{\mathrm{LP}}=2$，BBT **17 节点**（= $1+4+12$）、132 字段、`Certified(3)`；$k=3$：$|J|=20,\mathrm{opt}=4,L^{\mathrm{LP}}=2$，BBT **157 节点**（= $1+6+30+120$）、3107 字段、`Certified(4)`（DP 族要 $2^{20}$ 字段）；E0 族 200 实例：**BBT 族闭合 200/200**（`Invalid`=0、触上限=0、`Certified` 值恒等于 $\mathrm{opt}$），节点数均值 76.0、最大 953，字段数均值 923.5（DP 族 256），验证 ops 均值 3235。

读法：**强度**上树形族 200/200 ≫ 单节点 LP 与 DP 的 30/200；**长度**上在 $n=8$ 的 E0 族里树形证书比 DP 长（923.5 vs 256 字段），但在命题 4.19 的实例族上反过来（树形 3107 字段 vs DP 的 $2^{20}$）。故"长度—强度"没有单一排序，只有逐实例的权衡——这比第一轮"短的不闭合、闭合的不短"更细：**同一族上可以通过"把界下沉到节点"用多项式长度换到闭合**。

### 7.6 E5（第二轮新增）：负代价与删除规则的失效边界

判据见 `p10-e4-negcost-nonmonotone.md`，5 条全部通过。读数：(N1) 允许状态不变步时，长度 $\le1..6$ 的最小覆盖代价 $=-1,-2,-3,-4,-5,-6$（下确界 $-\infty$），严格增长变体 $=-1$；(N2) 严格增长 + 负代价：$\operatorname{opt}=-7$ 而 $L_{\mathrm{cut}}=3$（**切割族越界**），$L_{\mathrm{cover}}=-7$，LP 对偶不可行，诚实的 DP/LP 证书被验证器回 `Invalid("lb_negative_weight")`（$L<0$ 触发守卫；且 $m=\varnothing$ 的约束 $0\le-10$ 不成立 $\Rightarrow$ 任意 $h$ 都不可满足）；(N3) 有界重复（每条至多 2 次）：$\operatorname{opt}=3<L_{\mathrm{cover}}=4$ $\Rightarrow$ `lb_above_ub` 可达，严格增长变体恢复 $4=4$；(N4) 删除规则、非负代价：$\operatorname{opt}=4$（最短覆盖序列长 $4>|J|=3$），$L_{\mathrm{cut}}=1,L^{\mathrm{LP}}=2,L_{\mathrm{cover}}=2$（四族仍有效），残差 Bellman 恒等式 $8/8$ 状态成立。

### 7.7 E6（第三轮新增）：CUT 族的可算化与删除系统的 GRA 证书

判据与规格见 `experiments/p10-e5-cut-and-potential.md`（文件名按实验文档序号，输出段编号为 E6），**7 条判据全部通过**。读数：

- **闭式 = 枚举**（命题 4.24）：E0 族（$n=8$，200 例）与多原子族（200 例）各**不一致 0 次**；ops 平均 **457 vs 6908**（约 15×，最坏 15.6×）。
- **瓶颈等价**（命题 4.25）：$\beta\le\operatorname{opt}$ **违反 0 次**；$\beta>L^{\mathrm{hier}}$ 在 E0 族 **168/200**、多原子族 136/200；平均 $\beta/\operatorname{opt}=0.2523$ vs $L^{\mathrm{hier}}/\operatorname{opt}=0.1210$；而 $\beta=\operatorname{opt}$ 两族各 **0 次**（严格变强但一次不闭合）。
- **节点界三族对照**：$n=5$（200 例）三族全闭合、0 `Invalid`、值恒等 $\operatorname{opt}$，节点数 LP 5.7 $<$ 瓶颈CUT 8.9 $<$ 层级CUT 15.5、验证 ops 161.5 / 246.8 / 318.2；$n=8$ E0 族（上限 $4\times10^4$）LP **200/200**（节点均 76.0、ops 3235）、层级 CUT **196/200**（4 例触上限、节点均 5598、ops 228784）、瓶颈 CUT（前 40 例、上限 $10^4$）39/40（1 例触上限、节点均 2159）。
- **CUT 节点界负对照**：3 原子例上诚实树 `Certified(2)`；节点界虚报 $+1$ `cut_value_mismatch`；子节点取根层界 $+1$ `cut_value_mismatch`；瓶颈界虚报 $+1$ `bot_value_mismatch`（3/3）。
- **单元增益反例**（命题 4.27(b)）：$k=3$ 时单元增益成立、$\operatorname{opt}=6$，而 $L_{\mathrm{hier}}=1$、$L^{\Sigma}_{\mathrm{cut}}=2$、$\beta=3$（求和版在单元增益下也不完备）。
- **GRA**（命题 4.26）：N4 上 `Certified(4)`（$8$ 字段、ops 39）而删除松弛的 COVER-DP / LP 均 $=2$；随机删除族（$n=6$，200 例）GRA **200/200** 且值恒等 $\operatorname{opt}$、平均验证 ops 512.7；同批实例 COVER-DP 闭合 **35/200**、LP **31/200**、平均 $L_{\mathrm{cover}}/\operatorname{opt}=0.7106$；负对照 2/2（`lb_constraint_violated`、`lb_domain_not_closed`）。

读法：**闭式把 CUT 从“$2^n$ 重算”的帽子下拿出来**（改成“弱”），而 GRA 把“删除下的完备证书”从“未给”变成“给了，但 $2^{|J|}$ 字段”。两条都没有把任何东西“变强到多项式又完备”：表在 §4.7 里。

### 7.8 未做与证伪

- 未做：与 A*/IDA*/分支限界实现在同一基准上的时间比较（本文是判据实验，不是性能基准）；$n>12$ 的规模；子问题去重（状态合并）后的树形长度；负代价 + 无负环下 GRA 的完整量化（只给了 sound 与删除/非负的完备）；CUT/LP 混合节点界（每节点取 max）；GRA 用作 B&B 节点界。**第三轮把以下两条从未做里摸掉**：CUT 族验证器的“重算 vs 真正短证书”分离实验（已做，成 “闭式 vs 枚举”）；节点界取 CUT 族的树形证书（已做，三族对照）；删除系统的整树验证（GRA 已做，但只对“GRA 证书 + 见证路径”，未做删除下的 BBT 整树）。
- 证伪条件：任一实例 $L>\operatorname{opt}$ 或 $U<\operatorname{opt}$（界无效）；$\mathtt{Certified}(x)$ 而 $x\ne\operatorname{opt}$（soundness 反例）；诚实证书被拒；$\sum_k\operatorname{cut}(X_k)>\operatorname{opt}$（命题 4.2 需撤回）；闭式与枚举在任一实例上不等（命题 4.24 需撤回）；$\beta>\operatorname{opt}$（命题 4.25 定向错）；GRA 的 $h^*$ 违反 (G1)(G2)（命题 4.26 需撤回）。LP 族出现 $L^{\mathrm{LP}}>\operatorname{opt}$（弱对偶失效）。以上均未发生。

---

## 8 局限与开放问题

1. **证书长度无条件下界缺失**（§4.9 之 1）。现阶段只能给条件性定理 4.11、4.17 与具体族的显式不完备例（命题 4.13、4.19）。
2. **树规模的超多项式下界未做**（§4.6 已把翻译形式化，故这一条现在只剩"逐问题类的树规模下界"）。无条件结果见 [42]，但它的节点界型/分支型与本文不同；本文的实例族上树形证书长度是多项式（命题 4.20(b)），故**不能**用它支撑"一般实例上 B&B 树必然指数"。
3. **CUT 族的“验证”不是 $2^n$ 重算（第三轮修正）**。第二轮这里写“需枚举 $X_k$（$O(2^n|\mathcal R|)$）”是错的：层级切割有闭式（命题 4.24）、一般 sup 版等于瓶颈值（命题 4.25），两者都是 $O(|\mathcal R|n)$ / $O(|\mathcal R|^2+|\mathcal R|n)$ 的多项式重算。**修正后的张力变成**：真正多项式长度的下界族现在有四个（COVER-LP、CUT、CUT$\Sigma$、BOT），它们**全部不完备**（命题 4.13、4.27，相对间隙可任意接近 1）；完备族（COVER-DP、GRA）全部指数长。所以“短、完备、多项式可验三者不可兼得”仍成立，但**理由更准**：不是因为“切割验证要枚举”，而是因为“便宜的族看不见状态可达性，看得见状态的族需要把表运开”。
4. **精度前提**：验证的确定性依赖精确有理数运算（原型用 $i128$ 分数 + Bland 规则单纯形）。若把 $y$ 存成浮点，"$\le c_r$" 的检查会因舍入而不确定，soundness 就会退化为"概率意义"。工程上必须写明这条前提（P4 的语义可靠性假设 $A_{\mathrm{rel}}$ 在计算层的对应）。
5. **模型边界**：只处理有限、单调（无遗忘/撤销）、确定、非负代价。第二轮把边界量化了：负代价使 $\operatorname{price}$ 无界（命题 4.21）、切割族越界 $3>-7$、LP 对偶不可行、DP 的 J1 约束不可满足（命题 4.22），删除规则不伤四族有效性但破坏"长度 $\le n$"、且翻译在"状态改变分支"下仍成立（命题 4.23）。恢复条件 (R1)(R2)(R3) 已写明；**第三轮把删除/非负下的完备族补上了**（GRA，定义 3.11、命题 4.26：sound + 完备（可达实例），长度 $2^{|J|}$），并把它严格强于删除松弛的 COVER-DP 这一事实落实到读数（N4：4 vs 2；随机删除族 200/200 vs 35/200）。**仍未给出**的是负代价 + 无负环下 GRA 的完整量化（sound 仍成立，但长度/求值代价未给）与“删除下 BBT 整树”。
6. **实例族退化**（C-P10-10(c)）：单原子新增族上集合覆盖松弛退化为逐原子取最小、LP=DP（200/200）。E4 的 30/200 闭合因此不能读作"松弛结构起作用"的证据；非退化读数是 E2b 的 13/200 分离与 35/34 闭合。
7. **"最优性"只到代价层**：本篇不对"答案的语义正确性"负责（那是 P4 的场外验证与 $A_{\mathrm{rel}}$ 的范围）；只对"代价最优且无更廉价格合法路径"负责。
8. **开放问题**：(a) 更强的下界族（前置感知松弛、子问题分解、IDA* 剪枝复用）的证书长度—强度曲线；(b) 是否存在长度 $\mathrm{poly}(n)$ 且在某受限规则类上完备的下界族（这是定理 4.11 的"逃生口"：条件(3) 的完备性）；(c) 与 P6 的 Q6（紧凑几何表示）的关系：若存在 $\pi:\mathcal S\to\mathcal Z$ 保留最优值，则下界证书能否在 $\mathcal Z$ 上给出从而更短？这是一个自然的猜想，未做；(d)（第三轮新增）**中间族的存在性**：命题 4.27 说明切割族不看状态、GRA 把整张状态表运开；是否存在“只算一部分状态（如可达状态闭包、或按 $|S\cap G|$ 分层的等价类）即可完备”的族，长度在 $2^{|G|}$ 与 $2^{|J|}$ 之间？这是本稿目前最具体的开放问；(e)（第三轮新增）**瓶颈界的收紧**：$\beta$ 只看最贵一步、CUT 只看单规则轮廓；能否用“$k$ 步瓶颈”（$k$-th largest edge cost）在多项式长度内换到更强的界？本文未做。

9. **（Rev.15）两份限定**：①证书格式要求覆盖路径，$\operatorname{price}=+\infty$ 时无证书；“完备”（命题 4.12、4.26）只在可达/有限最优实例上成立（§3.3），定理 4.17 的条件 (1) 也已限定可达。②原型的 BBT 验证器与构造器同实现同定义，“独立验证”仅指不读构造期状态，不是独立第二实现；原 JB1–JB5 漏检可行内部节点（F-01）正说明其局限，Rev.15 补 JB0 并用伪造树负对照覆盖（§4.6 注记、§7.5）。

---

## 9 结论

本篇把《内在几何》§7 的口号推成了一份可检查的规格书：代价与 price 的定义、四族下界与两族上界、夹逼定理、证书与三值验证器、以及三条把"最优性"钉在复杂度与长度层上的结果（NP-完全/coNP-完全、$L_{\mathrm{cover}}$ 的 NP-hard 性、多项式长度完备证书 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$）。我们给出的最实质的诚实结论是**不可能三者兼得**：短证书（LP 对偶，$O(|\mathcal R|+|J|)$）不完备（3 原子例 $3/2<2$），完备证书（DP 势函数）需 $2^{|N|}$ 字段，而"对所有实例都短又完备"等价于 $\mathrm{NP}=\mathrm{coNP}$。原型逐位复现了 P6-E4 的读数，并把验证器的行为钉死在负对照上：0 误拒、$\mathtt{Certified}\Rightarrow$ 等于精确最优、7/7 变异被拒、有间隙时诚实回 $\mathtt{Unknown}$。

第二轮把"分支限界树能不能翻成证书"这个最大弱点办成了定理：定义 3.8–3.9 给出 B&B 树与节点界证书，命题 4.14 给出残差 Bellman 恒等式，定理 4.15 证明"若每个剪枝叶在残差实例上有有效下界且 $g_v+L(v)\ge U$、每个可行叶 $g_v\ge U$，则 $\operatorname{price}=U$"，并给出长度 $O(|\mathfrak T|(\ell_{\max}+n))$ 与验证代价；推论 4.16 接上四族（单节点树 = 族证书；3 原子例上深度 1 的树严格强于根层 LP；精确节点界时完备）；定理 4.17 把"多项式可验树族"接到 $\mathrm{NP}=\mathrm{coNP}$。长度一侧，命题 4.19 给出加性族间隙 $1-O(1/\log|J|)$ 的显式实例族，命题 4.20 给出树形证书长度 = 节点数 × 单节点长与该族上的计数下界，并与 DP 的 $2^{|J|}$ 形成分离（同一族上树形 3107 字段、DP 要 $2^{20}$）。失效边界一侧，命题 4.21–4.23 给出负代价与删除规则的具体反例与读数。无条件的证书长度下界仍是缺口（§4.9 之 1），树规模的超多项式下界仍是逐问题类的缺口（[42]）。

对最强反驳（"这是常识，分支限界早就这么做"），我们承认数学内核是已有基础，并把增量收窄为可检验的几条：与 $\mathcal L_0/\Pi$ 对齐的三值验证器接口、三问的见证类型分离、证书长度与完备性的量化、B&B→cert 的翻译定理、以及负代价/删除的失效边界；也承认在稀疏单原子实例上我们的界族弱到几乎无用（LP=DP 200/200、切割族 0 闭合）。如果这三件增量也被已有文献覆盖，本篇的定位就退化为"把常识整理成接口"——我们认为这个整理本身仍有价值，因为它让"为什么不存在更便宜的"从一句断言变成一份可核查的对象，而这种对象正是形式化验证与符号计算系统之间缺失的接缝。

第三轮把两条口径改了，一改坏一改好，都写在这里：**改坏的一条**是我们主动撤回自己的批评——第二轮说“CUT 族的验证实为重算（$O(2^n|\mathcal R|)$）”，这是错的：层级切割有闭式（命题 4.24）、一般 sup 版等于瓶颈值（命题 4.25），都是 $O(|\mathcal R|n)$ 量级。撤回后，“短、完备、多项式可验不可兼得”**字面不变但理由换人**：四个多项式长度的族（COVER-LP、CUT、CUT$\Sigma$、BOT）全部不完备（相对间隙可任意接近 1），两个完备族（COVER-DP、GRA，均在可达实例上完备）全部指数长。**改好的一条**是删除/非单调情形终于有了**完备**的可验证证书族：状态图势函数 GRA（定义 3.11、命题 4.26），sound 的证明只用一个 telescoping 加一条**反向闭性**（(G1)：域外不得一步进域内），完备的证明取 $h=h^*$（精确残差值）；长度 $2^{|J|}$，且它严格强于删除松弛的 COVER-DP（N4：4 vs 2；随机删除族 200/200 vs 35/200）。把它多项式化就是 $\mathrm{NP}=\mathrm{coNP}$（推论 4.26.1），所以这里的“指数长”不是懒，而是定理 4.11 的意思。无条件的证书长度下界（§4.9 之 1）**仍然开放**，本轮一个字也没推进它。

---

## 附录 A 记号表

| 记号 | 含义 |
| --- | --- |
| $T=(J,\mathcal R,c,S_0,G)$ | 规则系统（定义 3.1） |
| $r=(A_r,B_r,c_r)$ | 规则：前置、新增差量、代价 |
| $\mathcal A(S)$ | 可执行规则集 $\{r:A_r\subseteq S\}$ |
| $\pi=(r_1,\dots,r_m)$, $C(\pi)$ | 合法序列与其代价 |
| $\operatorname{price}(T,G)$ | 最优执行代价（定义 3.2） |
| $X_k=\{S:\lvert S\cap G\rvert \le k\}$ | 层级割 |
| $\operatorname{cut}(X)$ | 跨割最小代价 |
| $L_{\mathrm{cut}},L^{\Sigma}_{\mathrm{cut}},L_{\mathrm{cover}},L^{\mathrm{LP}}_{\mathrm{cover}}$ | 四族下界（定义 3.3、3.4） |
| $U,U_{\mathrm{greedy}}$ | 可行上界、贪心上界（定义 3.5） |
| $\mathrm{cert}=(\mathfrak P,\pi,L,U)$ | 证书（定义 3.6） |
| $V$ | 三值验证器（定义 3.7） |
| $\mathtt{Certified}/\mathtt{Invalid}/\mathtt{Unknown}/\mathtt{Halt}$ | 四种输出 |
| $\mathcal L_0,\Pi$ | P4 的有限证伪规则与硬预算停机律（本文用作 J2/J3 的接口） |
| $N=G\setminus S_0$ | 待覆盖集合 |
| $\mathcal A^+(S)$ | 有效可执行规则 $\{r:A_r\subseteq S,\ S\cup B_r\neq S\}$（定义 3.8） |
| $\mathfrak T$, $\pi_v$, $S_v$, $g_v$ | B&B 树、节点前缀、到达状态、前缀代价（定义 3.8） |
| $\beta_v$, $L(v)$, $M(S)$ | 节点界证书、节点下界、残差最优值 $\operatorname{price}(T,S,G)$（定义 3.9、命题 4.14） |
| BBT, JB0–JB5 | 树形证书族与其六项检查（定义 3.9） |
| $Q_k$, $\Delta_r$ | 可跨 $X_k$ 的规则集、规则的“目标净新增”；$\operatorname{cut}(X_k)=\min_{r\in Q_k}c_r$（命题 4.24） |
| $\beta(T)$, BOT | 瓶颈值 $\min_\pi\max_t c_{r_t}=L_{\mathrm{cut}}$ 与其 $O(1)$ 字段证书族（命题 4.25） |
| $D,h$, (G0)–(G3) | GRA 族的势函数域、势函数与四项检查（定义 3.11） |

## 附录 B 声称—证据对照（摘要，完整表见 `claims.md`）

| 编号 | 声称 | 状态 | 证据/位置 |
| --- | --- | --- | --- |
| C-P10-01 | price 与四族界的定义 + 夹逼定理 | 已证（条件：有限/单调/非负/同代价定义；数学内核已有基础） | §3、命题 4.1–4.5、定理 4.6 |
| C-P10-02 | 单元增益求和版切割下界 + 显式假设 | 已证 + 读数（0/200 越界） | 命题 4.2；E0 |
| C-P10-03 | 证书定义与 soundness | 已证 | 定义 3.6、推论 4.7 |
| C-P10-04 | 三值验证器 soundness/不完备边界 | 已证（抽象层）+ 读数 | 定理 4.8；E1 |
| C-P10-05 | 三问的见证类型分离 | 已证（定义性 + 复杂度非对称） | §5、命题 4.9 |
| C-P10-06 | NP-完全 / NP-hard / 可判定但下界求值 NP-hard | 已证（短归约） | 命题 4.10 |
| C-P10-07 | 多项式长度完备证书 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$ | 条件已证 | 定理 4.11、推论 4.11.1 |
| C-P10-08 | 长度—强度权衡 + 整数间隙例 | 已证（4.12/4.13）+ 读数 | 命题 4.12、4.13；E2/E2b/E3 |
| C-P10-09 | 原型复现 E4 并加负对照 | 已证（可复现） | `experiments/p10_proto/` |
| C-P10-10 | 新颖性自我收窄 + 单原子族退化 | 论证 | §2.3、§6.4、§8.6 |
| C-P10-11 | 开放项（修订：翻译已关闭） | 部分关闭（②已关闭；①③④开放） | §4.9、§8 |
| C-P10-13 | B&B 树 → cert 的翻译（定义 3.8–3.9、命题 4.14、定理 4.15、推论 4.16、命题 4.18） | 已证 + 读数 | §3.4、§4.6；E3 |
| C-P10-14 | 多项式可验树族 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$ | 条件已证 | 定理 4.17、推论 4.17.1 |
| C-P10-15 | 加性族 $\Theta(\log)$ 间隙族 + 树形/DP 长度分离 | 已证 + 读数 | 命题 4.19、4.20；E3 |
| C-P10-16 | 负代价失效（无界/切割越界/LP 不可行/DP-J1 不可满足） | 已证（反例）+ 读数 | 命题 4.21、4.22；E4 |
| C-P10-17 | 删除规则：四族仍有效、长度 $\le n$ 失效、翻译仍成立 | 已证 + 读数 | 命题 4.23；E4 |
| C-P10-18 | 剩余缺口（无条件长度下界、树规模下界、负代价/删除的完备族、CUT 重算） | **部分关闭**（删除的完备族 = GRA；CUT 重算已关闭并撤回；余：无条件长度下界、树规模超多项式下界、负代价+无负环的完整量化） | §4.9、§4.10、§8 |
| C-P10-19 | **CUT 族的可算化**：层级切割闭式 $\operatorname{cut}(X_k)=\min\{c_r:\lvert A_r\cap G\rvert\le k,\ (B_r\cap G)\not\subseteq(A_r\cap G)\}$（$O(\lvert\mathcal R\rvert n)$）；一般 sup 版 $L_{\mathrm{cut}}=$ 瓶颈值 $\beta=\min_\pi\max_t c_{r_t}$（$O(|\mathcal R|^2+|\mathcal R|n)$，$O(1)$ 字段证书）；两族均**结构性不完备**（相对间隙 $\to1$）；**并据此撤回**第二轮“$L_{\mathrm{cut}}$ 求值需枚举 $2^n$”的注记 | 已证 + 读数 | §4.10（命题 4.24、4.25、4.27）；E6 段：闭式=枚举 0/400 不一致、ops 457 vs 6908、$\beta\le\operatorname{opt}$ 违反 0、$\beta=\operatorname{opt}$ 0 次、三族节点界均 `Certified`=opt | 命题 4.10(b) 的 NP-hard 性仍成立但只针对 $L_{\mathrm{cover}}$；不变式的 $\operatorname{cost}_{J1}$ 对四族现已全知 |
| C-P10-20 | **删除系统的完备可验证证书族 GRA**：状态图势函数 $h:D\to\mathbb Q$ 配 (G0) 域与目标、(G1) **反向闭性**、(G2) 局部不等式 $h(S)\le c_r+h(S')$；命题 4.26：sound（telescoping）、**完备**（取 $h=h^*$）、长度 $2^{\lvert J\rvert }$、验证 $O(2^{\lvert J\rvert }\lvert\mathcal R\rvert )$；严格强于删除松弛的 COVER-DP；推论 4.26.1：多项式长度的完备版 $\Rightarrow\mathrm{NP}=\mathrm{coNP}$ | 已证 + 读数 | §3.5（定义 3.10–3.11）、§4.10.3；E6 段：N4 上 `Certified(4)`（COVER-DP/LP = 2）；随机删除族 $n=6$：GRA 200/200、COVER-DP 35/200、LP 31/200；负对照 2/2（`lb_constraint_violated`、`lb_domain_not_closed`） | 完备性仅限 $c\ge0$；负代价 + 无负环的完整量化未做；指数长度不可压（推论 4.26.1 为**条件**结论） |
| C-P10-21 | **单元增益求和版在单元增益下也不完备**：反例 $G=\{a,b\}$、$r_1:\varnothing\to\{a\}(k)$、$r_2:\{a\}\to\{b\}(k)$、$r_3:\{x\}\to\{b\}(1)$（$x$ 不可得）：$\operatorname{price}=2k$ 而 $L^{\Sigma}_{\mathrm{cut}}=2$、$\beta=k$、$L^{\mathrm{hier}}_{\mathrm{cut}}=1$（相对间隙 $\to1$） | 已证（反例 + 读数） | §4.10.4（命题 4.27(b)）；E6f 段：$k=3$ 时单元增益成立、$\operatorname{opt}=6$、$L_{\mathrm{hier}}=1$、$L^{\Sigma}=2$、$L_{\mathrm{bot}}=3$ | 这是对命题 4.2 重要性的**下修**（它只是有效的下界，不是有区分度的下界）；一般 $k$ 只给解析论证 |
| C-P10-12 | 对 COMMON 的接口建议 | 论证 | 附录 C |

## 附录 C 对 COMMON 的建议（本篇不修改共享文件）

1. `COMMON/claims-ledger.md`：追加 C-P10-01..C-P10-12 及其状态（含"条件已证"这一新标签）。
2. `COMMON/axioms.md`：§0.4 记号表可增 $L^{\mathrm{LP}}_{\mathrm{cover}}$、$L^{\Sigma}_{\mathrm{cut}}$、$h[\cdot]$（势函数）、$\mathfrak P$（下界证明对象）；A4 注记处可把"三问"的 P10 形式化并列在 $\mathcal L_0$ 条目下（J1–J4 与 R1–R8 的对应）。
3. `SERIES.md` 实验矩阵：P4 最小反射测试（§7 边界侧）与 P6-E4（夹逼侧）之后，可补第三侧"P10 验证器负对照"（`experiments/p10-e1-verifier-controls.md`）作为同一最小夹具的第三面。
4. 状态语义建议：新增"条件已证"标签以区分"证明完整但结论依赖未证复杂性假设"（本篇 C-P10-07）——现有 `已证/论证/假设` 标签无法表达这一层，容易导致虚升或虚降。
