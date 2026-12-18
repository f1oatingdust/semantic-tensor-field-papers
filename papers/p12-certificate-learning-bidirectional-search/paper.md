# 可验证的证书学习与双向知识搜索

# Certificate-Carrying Lemma Learning and Bidirectional Knowledge Search

系列论文 P12。本篇把可行性检查稿中两条已经"定理先行"闭合的方向合并为一篇论文：方向 3（证书导向 nogood：定量证书引理、引理增强搜索、证书组装、支配）与方向 5（单调逆规则 $\operatorname{reg}_r(Q)=A_r\cup(Q\setminus B_r)$、对偶 Bellman 值 $\widehat V$、meet 定理与穷尽最优性）。定位是**定理 + 开放问题**：核心定理在常数代价模型 M0 下闭合，早停（G4）与 $Q$-空间规模（G5）等七条缺口逐条如实登记（G4 第三轮**部分闭合**：两条判据已证、渐近速度未证；**Rev.15**：定理 5.2 的“四条等价”已撤回，改为 (i)$\Rightarrow$(ii)$\Leftrightarrow$(iii)$\Leftrightarrow$(iv)），不称首创、不写"新范式"。实验读数见 `experiments/p12-e1-certificate-lemmas.md`、`experiments/p12-e2-dual-bidirectional.md`、`experiments/p12-e3-early-stop.md` 与 `experiments/p12_proto/results-实验数据/p12_proto_output.txt`（零依赖 Rust 原型实跑；J1–J9 与 E1b/E1c 与 G4 读数已回填 §5.5）。声称编号 C-P12-01..21（`claims.md`）；文献核实见 `refs.md`；记号见附录 A。

**作者**：deepseek-v4.1-flash-1214、标星指月

## 摘要

搜索爆炸与"可验证"这两个约束同时压在一个求解器上时，会出现两个自然的动作：把已经付过代价的失败记下来（nogood／引理学习），以及从目标往回推（回归／双向搜索）。本文在 P6/P10 的单调知识状态模型 M0（有限原子集 $J$、规则 $r=(A_r,B_r,c_r)$、只增状态 $S\mapsto S\cup B_r$、常数非负代价）下，把这两个动作写成同一个可验证对象的两面。第一，**定量证书引理** $\lambda=(S_\lambda,L_\lambda,\mathfrak P_\lambda)$：$\mathfrak P_\lambda$ 是 P10 的下界证明对象，在残差实例 $T_{S_\lambda}$ 上通过 J1 检查给出下界 $L_\lambda$；由值函数的反单调性（引理 A）免费得到"对一切 $S\subseteq S_\lambda$，$V_G(S)\ge L_\lambda$"（定理 B），故一条引理一次性剪掉整个下闭集 $\downarrow S_\lambda$；$L_\lambda=+\infty$ 时退化为经典 nogood（推论 C）。我们给出"以引理引用为节点界"的验证规则 JL1–JL3 与组装定理（定理 D），检查一次、复用多次；支配的正确形式是 (覆盖, 下界) 乘积序上的 Pareto 前沿而非单一定序（命题 E），并给出前沿规模的 Sperner 型上界。第二，**逆规则对偶**：定义 $\operatorname{reg}_r(Q)=A_r\cup(Q\setminus B_r)$，证明弱前置等价（命题 G）与对偶 Bellman 等式 $V_G(S)=\min_{Q\subseteq S}\widehat V(Q)$（定理 H），进而证明穷尽 meet 的最优性（定理 J）、最优路径上存在紧 meet 链、以及 $L_{\mathrm{cover}}$ 恰是"忽略前置的松弛回归图"上的对偶值（命题 4.17）。第三，两条方向在"下闭集"这一共同货币上**单向**相接：一条合法引理蕴含对偶空间上的一个下闭集下界 $\forall Q\subseteq S_\lambda,\ \widehat V(Q)\ge L_\lambda$（定理 5.2 的 (i)$\Rightarrow$(iii)），meet 判定就是成员关系 $Q\in\downarrow S$。**（Rev.15）** 反向（下闭集下界 $\Rightarrow$ 存在合法引理）不成立——P10 四族下界不完备（用 P10 命题 4.27(b) 的 $k=2$ 实例取 $S_\lambda=\varnothing,L=4$ 即反例）；原“四条等价”的 C-P12-14 已撤回（原已证）。合并后的算法 CG-BS 的正确性完全来自两侧各自（定理 D 与定理 J），而两侧合并带来的加速仍**没有渐近定理**：标准双向 Dijkstra 的割论证在这里三处失效，"相容前沿对"型早停判据被一个小实例与其反例族否证（命题 5.9、5.13）。早停（G4）本轮**部分闭合**：给出两条 sound 判据（两前沿 min-sum 判据 $C_{\mathrm{cut}}$（定理 5.14）与 $Q$-空间覆盖判据 $C_{\mathrm{cov}}$（定理 5.15，Rev.15 将假设改为 $\ell^\ast(S)\le V_G(S)$；取 $\ell=\widehat V^{-}$ 满足，混合 $\ell$ 口径待补），后者取 $\ell=\widehat V^{-}$ 时就是"每个已闭状态都被覆盖下界封口"）、一条 gap 引理（命题 5.13）与一条退化命题（覆盖口径在可行实例上做不到"两侧各半"，命题 5.16），并如实报告"敢停"与"停得早"是两件事：前者已证，后者仍属 G5。七条缺口 G1–G7 逐条精确陈述；文献部分如实交代相邻领域已有大量工作，本文增量只算"可验证的定量引理 + 单调知识状态下的逆规则对偶 + 二者在下闭集上的合并"这三条，且不声称首创。

**关键词**：可验证证书；定量 nogood；引理学习；对偶 Bellman 方程；弱前置条件；双向搜索；meet 定理；Pareto 前沿

**Keywords**: verifiable certificates; quantitative nogoods; lemma learning; dual Bellman equation; weakest precondition; bidirectional search; meet theorem; Pareto frontier

---

## 1. 问题、定位与贡献

### 1.1 搜索爆炸与证书：两个自然动作

固定 P10 定义 3.1 的规则系统：有限原子集 $J$（$|J|=n$）、规则 $r=(A_r,B_r,c_r)$（$A_r$ 前置、$B_r$ 新增、$c_r\ge0$ 常数代价）、初始知识状态 $S_0$、目标 $G$。执行是"知识只增"的：$A_r\subseteq S$ 时可执行，结果是 $S\cup B_r$。全部状态是 $2^J$，$|2^J|=2^n$；于是任何精确求解器都要面对组合爆炸，而 P6 §10 已经指出"离散性不解决效率"：爆炸来自联合前置条件（高阶约束）而非来自表示介质。

面对这张 $2^n$ 的状态图，两个动作几乎是自动出现的。

**动作一（记住失败）**：既然某个状态 $S$ 处的剩余代价已被证明很贵（或不可达），就把这个结论记下来；下次在别的搜索上下文里再次遇到 $S$（或遇到 $S$ 的子集）时直接改判。这就是 CSP/SAT 里的 nogood（冲突子句）、规划里的死端检测与死端学习。

**动作二（从目标往回推）**：正向从 $S_0$ 往上长，每次只加几个原子；反向从 $G$ 往下"扣"，问"还需要什么才够"。两边在中间会合时，一条完整方案就被钉住了。这就是双向搜索。

相邻领域对这两个动作都做了大量工作：CSP 的 nogood 记录 [15][16]、SAT 的子句学习 [17][18][19]、ASP 的 nogood [20]、规划里的死端检测与 nogood 学习 [21][22][23]、概率规划里的死端识别 [24]；双向搜索自 1966 年就有 [11]，启发式双向搜索的经典讨论见 [12][13]。**因此本文不主张任何一个动作是新的。** 我们主张的是三条更窄的事：

1. 在 P10 的证书语义里，nogood 与下界证明对象是**同一个东西的两端**：一个（定量）证书引理既是"状态不可行"的布尔断言，又是"状态至少还要付 $L$"的定量断言，其有效性由 P10 的 J1 检查器判定，其传播由反单调性免费给出。
2. 在 P6 的单调知识状态语义里，逆规则有精确的弱前置条件形式，与正向 Bellman 方程严格**对偶**（双向等式，不是两个方向各一个估计）。
3. 引理与 meet 是同一个格上的对象：引理覆盖的是 $Q$ 空间的下闭集 $\downarrow S_\lambda$，meet 判定是 $Q\in\downarrow S$。于是"证书引导的双向搜索"不是两个模块的拼接，而是一个对象在两侧的读法。**（Rev.15：这里只是单向蕴含——合法引理给出下闭集下界；逆方向需证书族完备，本文所用 P10 四族不完备，故不成立，见定理 5.2 修订。）**

### 1.2 诚实定位：增量到这里为止

四种常见的过度声称先排掉：

- **不称首创**。nogood 学习、回归算子、双向搜索、证书验证，四件都是成熟技术。本文没有提出新的搜索架构，也没有新的启发式公式。
- **不写"新范式"**。本文给出的全部是具体定理与具体缺口的登记；凡是未证的地方一律标 `[缺口]`，并写成研究票而不是"展望"。
- **不声称多项式时间**。引理的检查成本可以低到多项式（COVER-LP 族，$O(|\mathcal R|n)$），但"找出哪些引理值得学"在一般实例上是 NP-困难的（P10 命题 4.10(b)：$L_{\mathrm{cover}}$ 的精确求值 NP-hard），所以整条流程没有多项式时间保证。
- **不声称"双向使指数减半"**。$Q$ 空间与状态空间同为 $2^J$，反向搜索可能缩小、也可能不缩小（G5）；我们不给渐近主张。唯一能说的是一句诚实的算法话：若最优序列长 $m$ 且两侧各展开一半，则任一侧的搜索深度减半，这只影响"深度指数"而不影响"宽度指数"。

反过来，本文的增量可以准确地写成三条，逐条对应定理：

- **(I1) 可验证的定量引理作为证书积木**：定理 B（soundness 由引理 A 免费传播）、定义 3.7 的剪枝规则、定理 3.8(iii) 的组装定理——关键是"检查位置"的移动：P10 的节点界 $\beta_v$ 要求在**残差实例** $T_{S_v}$ 上逐节点检查（P10 命题 4.18(b) 明确指出节点界不可跨节点复用），而引理允许把检查挪到 $T_{S_\lambda}$ 做**一次**，节点处只留下 $O(n)$ 的子集检查（定理 3.8 的 JL2）。这是本文技术上最实的一点。
- **(I2) 支配的正确形式与前沿规模**：命题 3.11 给出"覆盖更大且下界更大才支配"的正确判据，并指出其余情形是 Pareto 不可比；命题 3.12 用 Sperner 定理给前沿规模上界 $q\binom{n}{\lfloor n/2\rfloor}$（$q$ 为不同下界值的个数）。
- **(I3) 单调知识状态下的逆规则对偶**：命题 4.2（弱前置等价，完全一般的 $S,Q,r$）、定理 4.5（双向等式）、命题 4.7（最优路径上的紧 meet 链）、定理 4.11（穷尽 meet 最优）、命题 4.16–4.17（把 P10 的 CUT 族与 COVER 族分别归到"势函数"与"松弛对偶"两个位置）。

第三条中的命题 4.17 顺带把 feasibility-check 的 G7 收窄成一个明确的中间结论：**此前猜的是"$L_{\mathrm{cut}}$ 能否解释成回归图上的忽略前置的一步路径"，实际答案是反的**——能在松弛回归图上被解释的是 $L_{\mathrm{cover}}$（命题 4.17，已证），而 $L_{\mathrm{cut}}$ 属于另一族（二值势函数，命题 4.16，已证）。两族在同一个更强框架下的强度比较仍未做，故 G7 保留但重新表述。

### 1.3 贡献清单与缺口映射

| 编号 | 内容 | 状态 | 位置 |
| --- | --- | --- | --- |
| A | 值函数反单调（引理 A） | 已证（M0） | 引理 2.4 |
| B | 定量证书引理的 soundness 与下闭集传播 | 已证（M0） | 定理 3.3 |
| C | 经典 nogood = $L_\lambda=+\infty$ 的特例 | 已证 | 推论 3.4 |
| D | 引理增强搜索：剪枝不丢最优解、终止即最优、证书组装（JL1–JL3） | 已证（组装依赖 P10 定理 4.15 的归纳，须改一条节点界检查；Rev.15 继承 P10 的 JB0：内部节点 $G\not\subseteq S_v$） | 定理 3.8 |
| E | 支配 = (覆盖, 下界) 乘积序的 Pareto 前沿；前沿规模上界 | 已证 | 命题 3.11、3.12 |
| F | 复用因子 $2^{|S_\lambda|}$（上界，最坏仍需指数条） | 论证 | 命题 3.14 |
| G | 弱前置等价 | 已证（一般 $S,Q,r$） | 命题 4.2 |
| H | 对偶 Bellman 等式 | 已证（M0） | 定理 4.5 |
| I | meet 的 soundness | 已证 | 命题 4.10 |
| J | 穷尽 meet 的最优性 | 已证（M0） | 定理 4.11 |
| K | 正向／回归／meet 支配 | 已证（M0） | 命题 4.12 |
| L | $L_{\mathrm{cover}}$ = 松弛回归图的对偶值；$L_{\mathrm{cut}}$ = 二值势 | 已证 | 命题 4.16、4.17 |
| M | 引理 $\Rightarrow$ 对偶空间的下闭集下界 | 已证（单向；逆不成立，Rev.15 撤回“四条等价”） | 定理 5.2 |
| N | CG-BS 的正确性（来自两侧各自）；早停：两条 sound 判据 + 反例族 + 退化命题 | 已证（条件化，见 (H)；Rev.15：$C_{\mathrm{cov}}$ 假设 $\ell^\ast\le V_G$，混合 $\ell$ 待补）/ 渐近速度仍 `[缺口]` | 定理 5.7；定理 5.14、5.15；命题 5.13、5.16 |
| O | 七条缺口 G1–G7 | 逐条登记 | §6 |
| P | $L=+\infty$ 引理在 M0 的适用范围：可行实例无死端（故 (R2) 不触发）；不可行时闭包 $\mathrm{cl}(S_0)$ 即便宜证书 | 已证（M0） | 备注 3.4′ |

---

## 2. 设定：单调知识状态、常数代价与反单调性

### 2.1 模型 M0

**定义 2.1（模型 M0，即 P10 定义 3.1）** 一个规则系统是 $T=(J,\mathcal R,c,S_0,G)$：$J$ 为有限原子集，$|J|=n$；$\mathcal R$ 为有限规则集，每条 $r=(A_r,B_r,c_r)$ 满足 $A_r,B_r\subseteq J$、$B_r\not\subseteq A_r$、$c_r\in\mathbb R_{\ge0}$ 为**常数**（与状态无关）；$S_0\subseteq J$ 为初始知识状态，$G\subseteq J$ 为目标。可执行谓词 $\mathrm{ex}(r,S)\iff A_r\subseteq S$；状态更新 $S\mapsto S\cup B_r$（单调：只加不删）。记
$$\mathcal A(S)=\{r\in\mathcal R:\ A_r\subseteq S\},\qquad \mathcal A^+(S)=\{r\in\mathcal R:\ A_r\subseteq S,\ S\cup B_r\ne S\}$$
其中 $\mathcal A^+$ 是 P10 定义 3.8 的"有效可执行规则集"（去掉加了也不变的那些）。

**定义 2.2（合法序列与 price）** 合法序列 $\pi=(r_1,\dots,r_m)$（$m\ge0$）满足 $S_t=S_{t-1}\cup B_{r_t}$、$S_t\ne S_{t-1}$（Rev.15 补：合法步必须改变状态）、$A_{r_t}\subseteq S_{t-1}$；若 $G\subseteq S_m$ 称它覆盖 $G$。代价 $C(\pi)=\sum_t c_{r_t}$，并记
$$\operatorname{price}(T_{S},G)\ :=\ \inf\{C(\pi):\ \pi\ \text{在}\ T\ \text{下自}\ S\ \text{合法且覆盖}\ G\},$$
约定空下确界为 $+\infty$。相应地定义状态值函数 $V_G(S):=\operatorname{price}(T_S,G)$（以 $S$ 为初始状态的残差实例）。在 M0 下：由合法步条件状态沿序列严格增长（$S\cup B_r\ne S$ 且 $A_r\subseteq S$ 推出 $|S\cup B_r|>|S|$），故合法序列长度 $\le n$，$\operatorname{price}\in[0,\,n\max_r c_r]\cup\{+\infty\}$，下确界被某条最优序列达到，且（P10 命题 4.14）
$$G\subseteq S\Rightarrow V_G(S)=0;\qquad G\not\subseteq S,\ \mathcal A^+(S)=\varnothing\Rightarrow V_G(S)=+\infty;\qquad G\not\subseteq S,\ \mathcal A^+(S)\ne\varnothing\Rightarrow V_G(S)=\min_{r\in\mathcal A^+(S)}\big[c_r+V_G(S\cup B_r)\big].$$
为避免歧义，本篇用 $V_G(S)$ 表示"以 $S$ 为初始状态"的残差最优值，用 $\operatorname{price}(T,G)$ 特指 $V_G(S_0)$；在 M0 下二者是同一个函数在两个点的取值，不引入新的量。

**备注 2.3（本篇的所有单调性结论都吃 M0）** P6 定义 6.2 允许状态相关代价 $c_r(S)$；本节的引理 2.4、定理 3.3 及其全部推论都**只在** $c_r$ 为常数时成立，§2.3 给出反例与恢复条件。这是缺口 G1 的全部内容，不是措辞问题。

### 2.2 引理 A：值函数反单调

**引理 2.4（引理 A：值函数反单调）** 在 M0 下，若 $S\subseteq S'\subseteq J$，则 $V_G(S')\le V_G(S)$。

*证明*：若 $V_G(S)=+\infty$ 结论平凡。设 $\pi=(r_1,\dots,r_m)$ 是自 $S$ 出发的合法覆盖序列，轨迹 $S_0=S,\ S_t=S_{t-1}\cup B_{r_t}$，代价 $b=\sum_t c_{r_t}$。断言 $S_t\subseteq S'_t$ 其中 $S'_0=S'$、$S'_t=S'_{t-1}\cup B_{r_t}$：$t=0$ 由假设；若 $S_{t-1}\subseteq S'_{t-1}$ 则 $A_{r_t}\subseteq S_{t-1}\subseteq S'_{t-1}$ 给出 $\pi$ 自 $S'$ 仍合法，且 $S_t=S_{t-1}\cup B_{r_t}\subseteq S'_{t-1}\cup B_{r_t}=S'_t$。终点 $G\subseteq S_m\subseteq S'_m$，故 $\pi$ 自 $S'$ 也覆盖 $G$；又因 $c_r$ 与状态无关，两条运行的代价都是 $b$。于是 $V_G(S')\le b$；对 $b$ 取下确界得 $V_G(S')\le V_G(S)$。∎

**备注 2.5（与 P9 命题 3.2 的区别）** P9 命题 3.2 的"选项单调性"是 $M\subseteq M'\Rightarrow V(M')\le V(M)$，单调性在**规则集的包含**上；引理 A 的单调性在**状态（原子集的包含）**上。两者不可互推：加规则与加知识是不同方向的操作。引理 A 需要常数代价；P9 的选项单调性不需要任何代价假设（只要原规则不被重计费），这一点在 P9 命题 3.2 的注里已经写清，此处只是把它与本文的分工对齐。

### 2.3 [缺口 G1] 状态相关代价：显式反例与恢复条件

**定义 2.6（模型 M1：状态相关代价）** 除代价改为函数 $c_r:\mathcal S\to\mathbb R_{\ge0}$、$c_r(S)$ 与 $S$ 有关外，其余同定义 2.1。

**命题 2.7（G1 反例：引理 A 与定理 3.3 的传播都不成立）** 存在 M1 系统使引理 2.4 失效，且存在在 M1 下$\mathfrak P_\lambda$ 检查通过的下界 $L_\lambda$ 使"$S\subseteq S_\lambda\Rightarrow V_G(S)\ge L_\lambda$"失效。

*构造与计算*：取 $J=\{a,b,c,x\}$、$G=\{c\}$、$S_0=\varnothing$，规则三条：
$$r_1:(\varnothing,\{a\},1),\qquad r_2:(\{a\},\{b\},1),\qquad r_3:(\{b\},\{c\},c_{r_3}),$$
其中 $c_{r_3}(S)=1$ 若 $x\notin S$，$c_{r_3}(S)=10$ 若 $x\in S$；$r_1,r_2$ 为常数代价 1。

- $V_G(\{a\})=2$：从 $\{a\}$ 只能先走 $r_2$（得 $\{a,b\}$，代价 1），此时 $x\notin\{a,b\}$ 故 $c_{r_3}=1$，再走 $r_3$ 得 $\{a,b,c\}\supseteq G$；总代价 2，且无更便宜序列（$r_3$ 的前置 $\{b\}$ 只能由 $r_2$ 提供）。
- $V_G(\{a,x\})=11$：同理先走 $r_2$（代价 1），此后 $x\in\{a,b,x\}$ 故 $c_{r_3}=10$；总代价 11。
- 取 $S_\lambda=\{a,x\}$。在此残差实例上 $N=G\setminus S_\lambda=\{c\}$，唯一覆盖 $c$ 的规则是 $r_3$，按 P10 定义 3.4 的 COVER 族得 $L_\lambda=L_{\mathrm{cover}}=c_{r_3}(S_\lambda)=10$；因 $V_G(S_\lambda)=11\ge10$，$\mathfrak P_\lambda$ 的 J1 检查通过：取 COVER-LP 族，对偶约束只有 $y_c\le c_{r_3}(S_\lambda)$，取 $y_c=10$ 达到上界 $\sum_{a\in N}y_a=10$；或取 COVER-DP 族，势函数 $h[\{c\}]=10$ 满足 $h[m]\le c_{r_3}+h[m\setminus\{c\}]$。
- 但 $S=\{a\}\subseteq S_\lambda$ 且 $V_G(\{a\})=2<10$：**传播失效**。

*说明*：失败点不在证明的技术细节，而在引理 2.4 的"两条运行代价都是 $b$"这一步：$\pi$ 自 $S$ 与自 $S'$ 的轨迹不同（$S_t\subseteq S'_t$），而 $c_r$ 可能随轨迹变化；本例中 $r_3$ 正是因 $x$ 的出现而涨价。∎

**命题 2.8（恢复条件）** 引理 2.4 与定理 3.3 在下列任一条件下恢复：
(R1) $c_r$ 为常数（即 M0）；
(R2) $c_r$ 在包含序下**反单调**：$S\subseteq S'\Rightarrow c_r(S')\le c_r(S)$。

*证明*：(R1) 即引理 2.4。(R2)：沿用引理 2.4 的记号，$\pi$ 自 $S'$ 合法且轨迹 $S'_t\supseteq S_t$，故代价 $\sum_t c_{r_t}(S'_{t-1})\le\sum_t c_{r_t}(S_{t-1})=b$，于是 $V_G(S')\le b$，取下确界得 $V_G(S')\le V_G(S)$；定理 3.3 的证明随后逐字成立。∎

**备注 2.9（(R2) 的反直觉性与实际策略）** (R2) 要求"知识越多，执行越便宜"，这在"已知越多则越容易"的任务里自然，在"知识越多则应做越多的校验"的任务里不自然。工程上的诚实做法是：如果实现里出现状态相关代价，就必须先判定 (R1) 或 (R2) 是否成立，不成立则**禁用引理传播**（只允许单状态使用下界），而不是静默地照抄定理 B。本条写进 `claims.md` 的验收判据（C-P12-17）。

**本节 [缺口]**：G1（状态相关代价，已给反例与恢复条件，但恢复条件 (R2) 下 P10 的四族 J1 检查如何改判未做）。

---

## 3. 证书引理：定义、soundness、组装与支配

### 3.1 定义

**定义 3.1（定量证书引理）** 一个（定量）证书引理是三元组 $\lambda=(S_\lambda,L_\lambda,\mathfrak P_\lambda)$，其中 $S_\lambda\subseteq J$ 称为它的**作用域**（scope），$L_\lambda\in\mathbb R_{\ge0}\cup\{+\infty\}$，$\mathfrak P_\lambda$ 是 P10 定义 3.6 的四族下界证明对象（CUT、CUT$\Sigma$、COVER-LP、COVER-DP）之一。称 $\lambda$ **合法**，若把 $S_0$ 替换为 $S_\lambda$ 后的残差实例 $T_{S_\lambda}=(J,\mathcal R,c,S_\lambda,G)$ 上，$\mathfrak P_\lambda$ 按 P10 定义 3.7 的 J1 逐条通过，且其声明的下界为 $L_\lambda$（即该检查给出 $\operatorname{price}(T_{S_\lambda},G)\ge L_\lambda$）。称 $\lambda$ **覆盖**状态 $S$，若 $S\subseteq S_\lambda$。记 $\downarrow S_\lambda=\{S: S\subseteq S_\lambda\}$。

**备注 3.2（合法性是可判定的、且有各自的代价）** CUT/CUT$\Sigma$ 族由 P10 命题 4.24 的闭式，核验是 $O(|\mathcal R|n)$ 的**多项式重算**（一般 sup 版 $L_{\mathrm{cut}}$ 等于瓶颈值（P10 命题 4.25，$O(|\mathcal R|^2+|\mathcal R|n)$）），不再需要枚举 $2^n$ 状态（Rev.15 更正：原写“要枚举 $2^n$ 状态”与 P10 第三轮闭式冲突）；COVER-LP 族是多项目标线性约束，检查 $O(|\mathcal R|n)$；COVER-DP 族要核 $2^{|N|}$ 条不等式。这与 P10 定理 4.8 的诚实注记一致，本篇不重复辩护，只在长度计数（命题 3.10）里分族写出。

### 3.2 定理 B 与推论 C

**定理 3.3（定理 B：证书引理的 soundness）** 若 $\lambda=(S_\lambda,L_\lambda,\mathfrak P_\lambda)$ 在 $(T,G)$ 上合法，则对一切 $S\subseteq S_\lambda$ 有 $V_G(S)\ge L_\lambda$。特别地，若 $L_\lambda=+\infty$，则 $\forall S\subseteq S_\lambda,\ V_G(S)=+\infty$（$S_\lambda$ 是死端上界）。

*证明*：合法性给出 $V_G(S_\lambda)\ge L_\lambda$；引理 2.4（取 $S\subseteq S_\lambda$）给出 $V_G(S_\lambda)\le V_G(S)$；传递得 $V_G(S)\ge L_\lambda$。$L_\lambda=+\infty$ 时同上得 $V_G(S)\ge+\infty$。∎

**推论 3.4（推论 C：经典 nogood 是特例）** 若 $L_\lambda=+\infty$，令 $C_\lambda=J\setminus S_\lambda$。则"任何含于 $S_\lambda$ 的状态都不可行"这一布尔断言成立，等价于子句/冲突集 $C_\lambda$ 的 nogood：若 $S\cap C_\lambda=\varnothing$（即 $S\subseteq S_\lambda$）则 $V_G(S)=+\infty$。故 $\downarrow S_\lambda$ 全部被剪。∎

**备注 3.4′（M0 下 $L_\lambda=+\infty$ 的引理只在不可行实例上触发）** 记 $\mathrm{cl}(S)$ 为自 $S$ 起反复执行可执行规则直至不动点所得的状态（M0 下每步严格增大 $|S|$，至多 $n$ 步终止）。则：(a) $\mathrm{cl}$ 在包含序下单调，$S\subseteq S'\Rightarrow\mathrm{cl}(S)\subseteq\mathrm{cl}(S')$；(b) 实例可行（$\operatorname{price}(T,G)<+\infty$）当且仅当 $G\subseteq\mathrm{cl}(S_0)$；(c) 故实例可行时，每个自 $S_0$ 可达的 $S$ 都不是 (R2) 叶，即 $\mathcal A^+(S)=\varnothing\Rightarrow G\subseteq S$。

*证明*：(a) 可执行规则集随状态单调增，故自 $S$ 的执行序列自 $S'$ 仍合法且轨迹被支配（引理 2.4 的轨迹论证逐字适用），取极限得 $\mathrm{cl}(S)\subseteq\mathrm{cl}(S')$。“$\Leftarrow$”：反复执行任一有效可执行规则即得一条合法序列，终态为 $\mathrm{cl}(S_0)$，代价有限；“$\Rightarrow$”：任一合法序列的终态都含于 $\mathrm{cl}(S_0)$（对步数归纳：每步的 $B_{r_t}$ 来自一条在 $S_{t-1}\subseteq\mathrm{cl}(S_0)$ 上可执行的规则），故 $G\subseteq$ 终态 $\subseteq\mathrm{cl}(S_0)$。(c) $\mathcal A^+(S)=\varnothing$ 即 $\mathrm{cl}(S)=S$；$S$ 可达蕴含 $S\supseteq S_0$，于是由 (a)(b) 得 $G\subseteq\mathrm{cl}(S_0)\subseteq\mathrm{cl}(S)=S$。∎

**读法（对推论 3.4 的边界收紧）** 在 M0 下，$L_\lambda=+\infty$ 的 nogood（推论 3.4）**只在不可行实例上**起作用：可行实例的可达状态上没有死端，所以 (R2) 不触发，也不可能在搜索中被学到。这不是缺陷而是语义事实——布尔 nogood 陈述的是不可行性，而 M0 的不可行性有一个便宜的全局证书（枚举闭包 $\mathrm{cl}(S_0)$，$O(n|\mathcal R|)$）。因此：$L=+\infty$ 的引理在 M0 的**单次**搜索里没有加速空间，其价值只在**跨运行复用**（把“该作用域不可行”记下来）与**不可行实例**上（§5.5 的 E1b 读数正是这样：可行族 0 条，不可行族 530→244→20 个节点）；定量引理（$L<+\infty$）不受此限。该结论只在 M0 成立，删除规则（非单调）下闭包不再是状态的上界。


**备注 3.5（"定量"比"布尔"多出的那一倍信息）** 布尔 nogood 只说"到不了"，定量引理说"至少还要付 $L_\lambda$"。在剪枝规则 (R1)（下一条定义）里，前者只能用 $L=+\infty$ 触发"彻底剪"，后者还能在"$g+L_\lambda\ge U$"时剪掉本来可能可行但不会更优的子树。这就是"证书导向 nogood"与经典 nogood 的全部差别：多的不是机制，是**同一份 $\mathfrak P_\lambda$ 里已经算出来的那个数**。

### 3.3 引理的强度天花板

**命题 3.6（引理强度的上界由对偶值给出）** 对任意合法引理 $\lambda$，
$$L_\lambda\ \le\ V_G(S_\lambda)\ =\ \min_{Q\subseteq S_\lambda}\widehat V(Q)\quad(\text{后一个等号见定理 4.5}),$$
且等号可达当且仅当 $S_\lambda$ 处存在 P10 推论 4.7 意义下闭合的证书（即 $L_\lambda=\operatorname{price}=U$）。

*证明*：第一个不等号是合法性的定义。等号可达的"当"：若 $S_\lambda$ 处有闭合证书，其下界对象 $\mathfrak P^\ast$ 在 $T_{S_\lambda}$ 上给出 $L^\ast=\operatorname{price}(T_{S_\lambda},G)=V_G(S_\lambda)$，取 $\lambda^\ast=(S_\lambda,L^\ast,\mathfrak P^\ast)$ 即合法且取等。"仅当"：若取等，则 $\mathfrak P_\lambda$ 在 $T_{S_\lambda}$ 上给出等于 $V_G(S_\lambda)$ 的下界，配上到达 $G$ 的最优路径即构成闭合证书。∎

**读法**：命题 3.6 把"引理的强度"钉死为一个与引理无关的量 $V_G(S_\lambda)$。所以提高引理库质量只有两条路：**换作用域**（选更有利的 $S_\lambda$，也就是把 $\downarrow S_\lambda$ 选在 $V_G$ 下降的位置）或**换证明对象族**（让 $L_\lambda$ 更贴近 $V_G(S_\lambda)$，即 P10 的族强度问题）。前者是搜索要解决的，后者是证明系统要解决的，二者不该混在一个"启发式调参"里谈。

### 3.4 引理增强的搜索与组装

**定义 3.7（引理增强的搜索）** 搜索维护：可行上界 $U$、引理库 $\Lambda$（每条形如定义 3.1）、待展开节点表（节点 $(S,g)$，$g$ 为到达 $S$ 的已花代价）、搜索树。节点 $(S,g)$ 在下列情形被**剪枝**并记录理由（**Rev.15 判定次序：先 (R3)，再 (R2)，最后 (R1)**；并把 $G\not\subseteq S$ 直接写入 (R1)，以免可行节点被记为引理剪枝而与 JL2 冲突）：
- **(R1) 引理剪枝**：存在 $\lambda\in\Lambda$ 使 $S\subseteq S_\lambda$ 且 $g+L_\lambda\ge U$，且 $G\not\subseteq S$；理由记为 $\lambda$ 的引用。
- **(R2) 规则封闭剪枝**：$G\not\subseteq S$ 且 $\mathcal A^+(S)=\varnothing$；此时 $V_G(S)=+\infty$（P10 命题 4.14(iii)），记为本地理由（等价于 $L=+\infty$ 的一次性引理）。
- **(R3) 叶**：$G\subseteq S$；更新 $U\leftarrow\min(U,g)$，记为可行叶。
内部节点按 $\mathcal A^+(S)$ 展开全部子节点（分支完备，即 P10 定义 3.8 的 (T1)）。

**定理 3.8（定理 D：引理增强搜索的 soundness、最优性与证书组装）**

(i) 每一条 (R1) 剪枝都不丢失更优解：若存在 $S$ 的后继解代价为 $b$（即自 $S$ 合法覆盖 $G$ 且代价 $b$），则 $b\ge V_G(S)\ge L_\lambda$，故 $g+b\ge g+L_\lambda\ge U$。

(ii) 若搜索在有限步内终止（状态空间有限、节点不重复展开，或重复状态以更小 $g$ 支配剪枝），且用到的每条引理都合法，则输出 $U=\operatorname{price}(T,G)=V_G(S_0)$。

(iii)（证书组装）把每个 (R1) 节点的理由替换为对 $\mathfrak P_\lambda$ 的引用、(R2) 节点给出"无有效规则"检查、(R3) 节点给出可行路径，则所得对象通过下列检查（记作 JL1–JL3）后构成 P10 树形证书族的一个扩张，检查只需"每条被引用引理一次 + 每节点 $O(n)$ 子集检查"：

| 检查 | 内容 | 失败码 |
| --- | --- | --- |
| JL1（引理检查） | 对证书中出现的每个 $\lambda$：在 $T_{S_\lambda}$ 上跑 P10 的 J1，通过则认定 $V_G(S_\lambda)\ge L_\lambda$（每个 $\lambda$ 只查一次） | `lemma_invalid` |
| JL2（覆盖检查） | 对每个引理剪枝叶 $v$：$S_v\subseteq S_\lambda$、$G\not\subseteq S_v$、$g_v+L_\lambda\ge U$ | `lemma_scope_violated`、`node_bound_insufficient` |
| JL3（其余沿用 P10） | JB0（内部节点 $G\not\subseteq S_v$ 且 $\mathcal A^+(S_v)\ne\varnothing$，Rev.15 继承 P10）、JB1（结构/分支完备）、JB2（可行叶 $g_v\ge U$）、JB3（不可行叶）、JB5（见证路径重放与 $U=C(\pi)$） | `feasible_internal_node`、`branch_incomplete` 等 |

*证明*：(i) 由定理 3.3。(ii) (i) 保证不剪掉任何代价 $<U$ 的解；有限终止时所有未被剪枝的节点都已展开或成叶，若最优解代价 $<U$ 则其路径节点都在树中且未被 (R1)(R2) 剪掉（否则由 (i) 该解不优），于是某叶会引入更小 $U$，矛盾；故 $U\le\operatorname{price}$，另由 $\pi$ 合法有 $\operatorname{price}\le U$。(iii) 沿 P10 定理 4.15 的归纳（Rev.15：包括 P10 的 JB0 检查），对每个节点证 $(\star)\ g_v+V_G(S_v)\ge U$：可行叶用 $V_G(S_v)=0$ 与 JB2；不可行叶用 $V_G(S_v)=+\infty$；引理剪枝叶用 JL1+引理 2.4（$S_v\subseteq S_\lambda\Rightarrow V_G(S_v)\ge V_G(S_\lambda)\ge L_\lambda$）与 JL2；内部节点用 Bellman 等式 $V_G(S_v)=\min_{r\in\mathcal A^+(S_v)}[c_r+V_G(S_v\cup B_r)]$ 与 $g_{v\cdot r}=g_v+c_r$。取根得 $\operatorname{price}=V_G(S_0)\ge U$，与 $\operatorname{price}\le U$ 夹逼得等号；JL1–JL3 逐条对应上述归纳的每一步，故验证器回 `Certified(U)`。∎

**备注 3.9（与 P10 的关系：检查位置的一次移动）** 定理 3.8(iii) 严格来说不是 P10 现成定理的直接套用：P10 定义 3.9 的节点界证书要求在**残差实例** $T_{S_v}$ 上逐节点做 J1，而 P10 命题 4.18(b) 明确说明这导致"节点界不可跨节点复用"（把根层的 COVER-LP 对偶原封不动搬到子节点会被 `lb_support` 拒绝，因为支撑集按 $N_v=G\setminus S_v$ 检查）。本文的引理把检查挪到 $T_{S_\lambda}$，代价是新增一条 $O(n)$ 的覆盖检查 JL2，收益是同一 $\lambda$ 可被所有满足 $S_v\subseteq S_\lambda$ 的节点共享。**因此这是证书族的一次真实扩张**：它的可靠性由定理 3.8(iii) 的归纳承担，不是重新解释。**（Rev.15 继承）** P10 原 JB1–JB5 漏检“可行内部节点”（P10 Rev.15 的 JB0：内部节点必须 $G\not\subseteq S_v$ 且 $\mathcal A^+(S_v)\ne\varnothing$），本文 JL3 已同步继承该检查；否则引理剪枝侧与可行叶侧会出现同一状态被两种身份处理的漏洞。至于"$L=+\infty$ 时 (R2) 也要写成引理"，那是把本地理由统一到引里，仅为计数方便（推论 3.4）。

**命题 3.10（组装长度与共享）** 设证书引用的引理集合为 $\Lambda_{\rm used}$，搜索树为 $\mathfrak T$，每个被引用引理的证明对象长 $\ell(\lambda)$（字段数）与检查成本 $\kappa(\lambda)$。则证书字段数
$$O\Big(|\mathfrak T|+n\cdot|\{v\in\mathfrak T:\ v\ \text{是引理剪枝叶}\}|+\sum_{\lambda\in\Lambda_{\rm used}}\ell(\lambda)\Big),$$
验证成本
$$O\big(|\mathfrak T|(n+|\mathcal R|)\big)+\sum_{\lambda\in\Lambda_{\rm used}}\kappa(\lambda),$$
其中同一引理只出现一次（共享），故 $\sum_{\lambda\in\Lambda_{\rm used}}$ 按**不同**引理计数，而不是按被引用次数计数。

*证明*：由定义 3.7 的树结构与 JL1–JL3 的检查清单逐项计数；JL1 对每个不同引理一次，JL2 对每个引理剪枝叶一次 $O(n)$，JL3 沿用 P10 对树的逐节点重放。∎

### 3.5 支配：正确形式是 Pareto 前沿

**命题 3.11（命题 E：引理支配与 Pareto 前沿）** 设 $\lambda_1=(S_1,L_1,\mathfrak P_1)$、$\lambda_2=(S_2,L_2,\mathfrak P_2)$ 均合法。对每个 $\lambda$ 定义它**能判剪的三元组集**
$$\mathcal P(\lambda)\ :=\ \{(S,g,U):\ S\subseteq S_\lambda,\ g+L_\lambda\ge U\},$$
即所有满足"$S$ 被 $\lambda$ 覆盖且 $g+L_\lambda$ 不劣于当前上界 $U$"的节点—上界组合。定义乘积序 $\lambda_1\succeq\lambda_2\iff S_1\supseteq S_2\ \text{且}\ L_1\ge L_2$。则：

(a) **完全支配**：$\lambda_1\succeq\lambda_2\Rightarrow\mathcal P(\lambda_2)\subseteq\mathcal P(\lambda_1)$。故 $\lambda_2$ 可从库中删除而不改变任何节点上的剪枝判定。

(b) **不可比（覆盖大但界小）**：若 $S_1\supsetneq S_2$ 且 $L_1<L_2$，则 $\mathcal P(\lambda_1),\mathcal P(\lambda_2)$ 互不包含。

(c) **不可比（覆盖小但界强）**：若 $S_1\subsetneq S_2$ 且 $L_1>L_2$，同样互不包含（(b) 的对偶情形）。

(d) **同界严格覆盖**：若 $L_1=L_2$ 且 $S_1\supsetneq S_2$，则 $\mathcal P(\lambda_2)\subsetneq\mathcal P(\lambda_1)$，$\lambda_2$ 删除安全（(a) 的特例）。

故引理库的化简不是"取最大者"，而是按乘积序 $\succeq$ 取 Pareto 前沿：被支配者删，其余全部保留。

*证明*：(a) 若 $(S,g,U)\in\mathcal P(\lambda_2)$，则 $S\subseteq S_2\subseteq S_1$ 且 $g+L_1\ge g+L_2\ge U$，故属于 $\mathcal P(\lambda_1)$。(d) 是 (a) 加严格性：取 $S\subseteq S_1$ 但 $S\not\subseteq S_2$（存在，因 $S_2\subsetneq S_1$，取 $x\in S_1\setminus S_2$、$S=\{x\}$）得 $\mathcal P(\lambda_1)\setminus\mathcal P(\lambda_2)\ne\varnothing$。

(b) 取 $L_1=0$、$L_2\ge1$（两者都合法：$L=0$ 由 COVER-LP 取 $y\equiv0$ 恒合法；$L_2$ 合法只要存在合法的 $\mathfrak P_2$ 在 $T_{S_2}$ 上给出 $L_2$，例如取 $S_2$ 处的 COVER-DP 值）。方向一：取 $S\subseteq S_2$（$S_2$ 内任取，如 $S=S_2$）、$g=9$、$U=10$；则 $g+L_2\ge10$ 故 $(S,g,U)\in\mathcal P(\lambda_2)$，而 $g+L_1=9<10$ 故不在 $\mathcal P(\lambda_1)$。方向二：取 $S\subseteq S_1$ 但 $S\not\subseteq S_2$（如 $S=\{x\}$，$x\in S_1\setminus S_2$）、$g=0$、$U=0$；则 $(S,0,0)\in\mathcal P(\lambda_1)$ 而 $S\not\subseteq S_2$ 使其不在 $\mathcal P(\lambda_2)$。两个方向合得互不包含。(c) 是 (b) 交换下标。∎

**备注 3.11′（为什么"覆盖更大且下界更大"才算支配）** (b) 的两组三元组说明：$\lambda_1$ 的作用域大，但它在需要"靠下界把 $g+L$ 顶到 $U$ 以上"的时刻顶不住；$\lambda_2$ 的作用域小，但在那些节点上顶得住。这正是 Pareto 前沿的常识，但要强调它在本文里**有可验证的后果**：若实现里按单一定序（例如"只保留下界最大的引理"）清理引理库，就会丢掉 (b) 情形里 $\lambda_1$ 覆盖的那批节点，从而剪枝变弱——这不是性能问题，而是**判定结果变化**（某些节点不再被剪），因此支配维护必须是乘积序的，不能简化。

**命题 3.12（前沿规模的 Sperner 型上界）** 设引理库中不同下界值的个数为 $q=|\{L_\lambda\}|$。则库中按 $\succeq$ 不被支配的引理至多 $q\binom{n}{\lfloor n/2\rfloor}$ 条。

*证明*：固定一个下界值 $L$，考察库中下界为 $L$ 的引理的作用域族 $\mathcal F_L=\{S_\lambda:\ L_\lambda=L\}$。若 $S_1\supsetneq S_2$ 都在 $\mathcal F_L$ 中，则 $(S_1,L)\succeq(S_2,L)$，故 $\lambda_2$ 被支配；于是不被支配者的作用域在 $2^J$ 上互不包含，构成反链（antichain）。由 Sperner 定理，反链大小 $\le\binom{n}{\lfloor n/2\rfloor}$。对 $q$ 个下界值求和。∎

**备注 3.13（界是紧的，但紧的例子无用）** 取全部 $\lfloor n/2\rfloor$-子集作作用域、全部取 $L=0$（恒合法），得到一个大小恰为 $\binom{n}{\lfloor n/2\rfloor}$ 的反链，故上界紧。但 $L=0$ 的引理永不触发 (R1)（要求 $g+0\ge U$ 即 $g\ge U$，此时该节点本身已可剪）；所以"紧"出现在退化情形，这提示前沿的实际规模问题不该只看组合上界，而要看 $L$ 的分布（与 G5 同源）。

**命题 3.14（命题 F：复用因子）** 一条引理 $\lambda$ 的覆盖集 $\downarrow S_\lambda$ 含 $2^{|S_\lambda|}$ 个状态；若没有引理，这些状态各自的剪枝理由要一次检查一次（或至少一次求值）。故引理把"逐状态剪枝"压成"每条引理一次检查 + 每节点一次 $O(n)$ 子集测试"。

*证明*：$|\downarrow S_\lambda|=2^{|S_\lambda|}$ 是子集计数；成本比较由 JL1–JL2 的清单给出。∎

**备注 3.15（"上界"二字的读法）** 命题 3.14 说的是**单条**引理的覆盖规模，不是"库的总覆盖效率"。最坏情形仍需指数条引理才覆盖整个 $2^J$（与 P8 定理 6.3 的饱和一致：$k=3n$ 个随机目标使值剖面饱和为 $2^n$ 类）。因此本文不把"引理省了多少"写成渐近断言，而写成可测的比值（§5.5 的 J3/J4）。

**备注 3.16（[缺口 G2] 求和族的跨树相容性）** 定理 3.8(iii) 的归纳只用 **min 型**组合：内部节点取 $\min_{r}[\cdot]$，引理只提供"$\ge L_\lambda$"的单点陈述。这条路径对求和型下界（P10 命题 4.2 的 $L^\Sigma_{\mathrm{cut}}$，须单元增益假设）不安全：若同一引理在一条根—叶路径上被引用两次，按层级割求和的组合会把同一段成本重复计入。可用的充分条件是

(N1) 每条根—叶路径上被引用的引理集合中，同一 $\lambda$ 至多出现一次，且它们对应的层级割 $X_k$ 互不相同。

在 (N1) 下按 P10 命题 4.2 的求和论证逐层计数即可；但 **(N1) 是否可在线维护、以及违背 (N1) 时是否仍能闭合，本文未证**，记为 G2。工程上的临时策略是：求和族只允许单层使用（整棵树只用一个求和族节点界），其余节点用 min 型。

**本节 [缺口]**：G2（求和族跨树相容）、G3（novelty 边界，见 §6）。

---

## 4. 单调逆规则：回归算子、对偶 Bellman 与 meet

### 4.1 回归算子与弱前置条件

**定义 4.1（回归算子）** 对 $Q\subseteq J$ 与规则 $r$，定义
$$\operatorname{reg}_r(Q)\ :=\ A_r\ \cup\ (Q\setminus B_r).$$

**命题 4.2（命题 G：弱前置等价）** 对任意 $S,Q\subseteq J$ 与任意规则 $r$：
$$\big(A_r\subseteq S\ \text{且}\ Q\subseteq S\cup B_r\big)\iff \operatorname{reg}_r(Q)\subseteq S.$$

*证明*：（$\Rightarrow$）$A_r\subseteq S$；若 $x\in Q\setminus B_r$，则 $x\in Q\subseteq S\cup B_r$ 且 $x\notin B_r$，故 $x\in S$；两部分合得 $\operatorname{reg}_r(Q)\subseteq S$。（$\Leftarrow$）$A_r\subseteq S$ 直接；任取 $x\in Q$：若 $x\in B_r$ 则 $x\in S\cup B_r$；否则 $x\in Q\setminus B_r\subseteq\operatorname{reg}_r(Q)\subseteq S\subseteq S\cup B_r$。∎

**备注 4.3（与经典 STRIPS 回归的同型与差别）** 经典 STRIPS 的回归把 add 集从目标里扣掉、把前置加上（$\mathrm{reg}_r(goal)=(goal\setminus\mathrm{add}_r)\cup\mathrm{pre}_r$）[1]，与本定义同型。差别在语义而不在公式：经典回归的 $Q$ 是"必须为真的文字集"，而这里 $Q$ 是**单调知识状态空间**上的充分知识条件，判据是"$S$ 蕴含 $Q$"（$Q\subseteq S$）；没有删除效应、没有负文字、没有不一致状态，于是"蕴含"退化为集合包含，命题 4.2 成为一个纯集合论等式。这就是为什么在本框架里对偶能做成等式（定理 4.5）而不是不等式：单调性把"可达性"变成了一个格上的闭包性质。

### 4.2 回归图与对偶值

**定义 4.4（回归图与对偶值）** 有限有向图 $\mathcal G^{\rm reg}$：节点为全部 $Q\subseteq J$；对每个 $Q$ 与每条 $r\in\mathcal R$，有一条从 $Q$ 指向 $\operatorname{reg}_r(Q)$ 的边，权 $c_r$。定义
$$\widehat V(Q)\ :=\ \text{从}\ G\ \text{沿边走到}\ Q\ \text{的最短路径代价}\quad(\text{不可达取}\ +\infty),$$
即 $\widehat V(G)=0$，$\widehat V(Q)=\min\{c_r+\widehat V(Q'):\ \operatorname{reg}_r(Q')=Q\}$ 的最小不动点；这是同一形状的 Bellman 方程 [9]，因 $c_r\ge0$ 且边数有限，可用 Dijkstra 算法自 $G$ 一次算出 [10]。

### 4.3 对偶 Bellman 等式

**定理 4.5（定理 H：对偶性）** 在 M0 下，对一切 $S\subseteq J$：
$$V_G(S)\ =\ \min_{Q\subseteq S}\ \widehat V(Q).$$

*证明*：

（$\ge$，soundness）设 $\widehat V(Q)=b<+\infty$，取实现它的回归路径 $G=Q_m\to Q_{m-1}\to\dots\to Q_0=Q$，即 $Q_{i-1}=\operatorname{reg}_{r_i}(Q_i)$，代价 $\sum_i c_{r_i}=b$。对任意 $S\supseteq Q=Q_0$，按 $r_1,r_2,\dots,r_m$ 的顺序执行：由命题 4.2 的（$\Leftarrow$）方向，$Q_0\subseteq S$ 与 $Q_0=\operatorname{reg}_{r_1}(Q_1)$ 给出 $A_{r_1}\subseteq S$ 且 $Q_1\subseteq S\cup B_{r_1}=:S_1$；归纳地 $Q_{i-1}\subseteq S_{i-1}$ 给出 $A_{r_i}\subseteq S_{i-1}$ 与 $Q_i\subseteq S_i=S_{i-1}\cup B_{r_i}$；最后 $G=Q_m\subseteq S_m$。于是自 $S$ 有一条合法覆盖序列，代价 $b$（常数代价，$c_r$ 与状态无关），故 $V_G(S)\le b$。对 $Q\subseteq S$ 取 $\min$ 得 $V_G(S)\le\min_{Q\subseteq S}\widehat V(Q)$。

（$\le$，completeness）设 $r_1,\dots,r_m$ 是自 $S$ 到 $G$ 的合法序列，$S_0=S$、$S_i=S_{i-1}\cup B_{r_i}$、$G\subseteq S_m$，总代价 $b=\sum_i c_{r_i}$。定义 $Q_m:=G$、$Q_{i-1}:=\operatorname{reg}_{r_i}(Q_i)$。断言 $Q_i\subseteq S_i$ 对一切 $i$ 成立：$i=m$ 由 $G\subseteq S_m$；若 $Q_i\subseteq S_i=S_{i-1}\cup B_{r_i}$ 且 $A_{r_i}\subseteq S_{i-1}$（合法性），则命题 4.2 的（$\Rightarrow$）方向给出 $Q_{i-1}=\operatorname{reg}_{r_i}(Q_i)\subseteq S_{i-1}$。归纳完成。于是 $Q_0\subseteq S_0=S$，且 $\mathcal G^{\rm reg}$ 中有一条从 $G$ 到 $Q_0$ 的路径（依次 $r_m,\dots,r_1$），代价 $b$，故 $\widehat V(Q_0)\le b$，从而 $\min_{Q\subseteq S}\widehat V(Q)\le b$；对最优的 $b$ 取下确界得 $\le V_G(S)$。（若最优序列不存在，则 $V_G(S)=+\infty$，此时无合法覆盖序列，$\widehat V$ 侧的不等式平凡。）∎

**备注 4.6（读法：三个等号的来源）** 双向等式的两个方向对应两种"读":（$\ge$）方向说"一个充分条件 $Q$ 只要能塞进 $S$，它就是一条方案"；（$\le$）方向说"任何方案都自带一条被 $S$ 蕴含的充分条件链"。前者是 soundness（不要小看"充分条件也值这么多钱"），后者是 completeness（不会漏掉更便宜的充分条件）。两个方向都只用命题 4.2（纯集合论）与常数代价；**没有**用到 P10 的四族下界，也没有用到任何启发式。

**命题 4.7（最优路径上的紧 meet 链）** 设 $\pi^\ast=(r_1,\dots,r_m)$ 是自 $S$ 的最优序列（$m$ 最小者），轨迹 $S_i$，回归链 $Q_i$ 如定理 4.5 证明中所定义。则对每个 $i\in\{0,\dots,m\}$：
$$Q_i\subseteq S_i,\qquad g(S_i)+\widehat V(Q_i)=V_G(S),\qquad g(S_i)=C(r_1,\dots,r_i),$$
其中 $g(S_i)$ 为到 $S_i$ 的最短代价。

*证明*：第一条是定理 4.5 的断言。第二条：由上界侧 $\widehat V(Q_i)\le\sum_{j>i}c_{r_j}$；由下界侧（定理 4.5 的 $\ge$ 方向）$\widehat V(Q_i)\ge\min_{Q\subseteq S_i}\widehat V(Q)=V_G(S_i)$。而最优序列的前缀最优（否则替换前缀可得更便宜的覆盖序列，且后继仍合法——因为后继只依赖状态），故 $g(S_i)=\sum_{j\le i}c_{r_j}$ 且 $V_G(S_i)=\sum_{j>i}c_{r_j}$。两式夹逼得 $\widehat V(Q_i)=V_G(S_i)$ 与 $g(S_i)+\widehat V(Q_i)=V_G(S)$。∎

**命题 4.8（引理的直接对偶读法）** 合法引理 $\lambda=(S_\lambda,L_\lambda,\mathfrak P_\lambda)$ 等价于下列对偶空间的断言：
$$\forall Q\subseteq S_\lambda:\quad \widehat V(Q)\ \ge\ L_\lambda .$$
*证明*：由定理 3.3，$\forall S\subseteq S_\lambda: V_G(S)\ge L_\lambda$；由定理 4.5，$V_G(S)=\min_{Q\subseteq S}\widehat V(Q)$。取 $S=S_\lambda$ 得 $\min_{Q\subseteq S_\lambda}\widehat V(Q)\ge L_\lambda$，即所证。反之若对偶断言成立，则由定理 4.5 对任意 $S\subseteq S_\lambda$ 有 $V_G(S)=\min_{Q\subseteq S}\widehat V(Q)\ge\min_{Q\subseteq S_\lambda}\widehat V(Q)\ge L_\lambda$。∎

**读法**：命题 4.8 是本文的"合并点"。一条引理在状态侧是"$\downarrow S_\lambda$ 全都贵"，在对偶侧是"$\downarrow S_\lambda$ 里的每个 $Q$ 都贵"——**同一个下闭集，两个空间**。这为 §5 的 CG-BS 提供了统一的簿记对象。

### 4.4 meet：soundness 与穷尽最优性

**定义 4.9（meet）** 设 $g(S)$ 为自 $S_0$ 到 $S$ 的最短代价（不可达 $+\infty$），$\widehat V$ 如定义 4.4。称 $(S,Q)$ 为一个 **meet**，若 $Q\subseteq S$ 且 $g(S)<+\infty$、$\widehat V(Q)<+\infty$。meet 的**候选代价**为 $g(S)+\widehat V(Q)$。（这里 $g$ 只用前向可达性；不要求每步都"有效"，因为 $g$ 的定义允许跳过加不动状态的规则，而 $c\ge0$ 使这无害。）

**命题 4.10（命题 I：meet 的 soundness）** 若 $(S,Q)$ 为 meet，则存在自 $S_0$ 到含 $G$ 状态的合法序列，代价 $\le g(S)+\widehat V(Q)$。

*证明*：取自 $S_0$ 到 $S$ 的最短序列（存在，状态空间有限、$c\ge0$）与定理 4.5 证明中"$\ge$ 方向"使用的回归路径；把回归路径反向执行即得自 $S$ 到 $G$ 的合法序列，代价 $\widehat V(Q)$（命题 4.2 保证拼接合法：前一段终态 $S\supseteq Q$ 正是后一段的"充分条件"）。两段拼接，代价相加。∎

**定理 4.11（定理 J：穷尽 meet 的最优性）** 令 $\mathrm{Meet}$ 为全部 meet。则
$$\min_{(S,Q)\in\mathrm{Meet}}\big[g(S)+\widehat V(Q)\big]\ =\ \operatorname{price}(T,G)=V_G(S_0).$$

*证明*：（$\ge$）每个 meet 由命题 4.10 给出一条合法覆盖序列，其代价 $\ge\operatorname{price}$，故候选代价 $\ge\operatorname{price}$。（$\le$）取最优序列与命题 4.7 的回归链；对每个 $i$，$Q_i\subseteq S_i$ 且 $\widehat V(Q_i)<+\infty$（由 $G\subseteq S_m$ 递推），故 $(S_i,Q_i)\in\mathrm{Meet}$；由命题 4.7，$g(S_i)+\widehat V(Q_i)=V_G(S_0)=\operatorname{price}$。于是 $\min\le\operatorname{price}$。∎

**命题 4.12（命题 K：支配）** 在 M0 下：
(a) **正向支配**：若 $S_1\supseteq S_2$ 且 $g(S_1)\le g(S_2)$，则 $V_G(S_1)\le V_G(S_2)$（引理 2.4），即 $S_2$ 处的剩余问题不优于 $S_1$ 处；配上前缀代价不更高，自 $S_2$ 展开的子树可弃（它的每个解都被 $S_1$ 处的对应解支配）。
(b) **回归支配**：若 $Q_1\subseteq Q_2$ 且 $\widehat V(Q_1)\le\widehat V(Q_2)$，则 $Q_2$ 可弃（任何满足 $Q_2$ 的状态也满足 $Q_1$，且 $Q_1$ 保证更便宜）。
(c) **meet 支配**：若 $S_1\supseteq S_2$、$Q_1\subseteq Q_2$、$g(S_1)\le g(S_2)$、$\widehat V(Q_1)\le\widehat V(Q_2)$，则 $(S_1,Q_1)$ 的候选代价不高于 $(S_2,Q_2)$ 且其保证覆盖更强。

*证明*：(a) 引理 2.4 给出 $V_G(S_1)\le V_G(S_2)$，与 $g(S_1)\le g(S_2)$ 合并即得支配。(b) 覆盖定义 $S\supseteq Q_2\Rightarrow S\supseteq Q_1$ 加 $\widehat V$ 比较。(c) 合并四项不等式。∎

**备注 4.13（命题 K 的边界与 "对偶支配" 的格含义）** (a)(b)(c) 都是乘积序上的支配，因此它们维护的"前沿"是两个格（$2^J$ 的状态侧与 $2^J$ 的对偶侧）上的反链。工程上这就是把 $\widehat V$ 的 Dijkstra 前沿按包含序裁剪、把 $g$ 的前沿按包含序裁剪；裁剪的正确性由命题 4.12 逐条给出。反链表示的最坏规模同样是指数级（Sperner 界 $\binom{n}{\lfloor n/2\rfloor}$），这与反链算法文献里的情形一致 [30]——那边的动机是语言包含的判定，这里是 $Q$ 空间前沿的表示，数学内核相同，**问题不同**。

### 4.5 与 P10 下界族的接口：势函数 vs 对偶（G7 的收窄）

**定义 4.14（一致势函数）** 称 $h:2^J\to\mathbb R_{\ge0}\cup\{+\infty\}$ 为**一致势函数**（consistent potential），若
(P1) $G\subseteq S\Rightarrow h(S)=0$；(P2) $\forall S,\ \forall r\in\mathcal A^+(S):\ h(S)\le c_r+h(S\cup B_r)$。

**命题 4.15（势函数族的最大元是 $V_G$）** (a) 在 M0 下 $V_G$ 是一致势函数。(b) 若 $h$ 是一致势函数则 $h(S)\le V_G(S)$ 对一切 $S$。(c) 故 $\sup\{h\}=V_G$（逐点最大，且被达到）。

*证明*：(a) (P1) 由 $G\subseteq S\Rightarrow V_G(S)=0$；(P2) 由 P10 命题 4.14(iv)（$G\not\subseteq S$ 时的 Bellman 等式）与 $G\subseteq S$ 时左端为 0。(b) 按 $|S|$ 从 $n$ 递减到 0 归纳（因 $S\mapsto S\cup B_r$ 严格增大 $|S|$，故 $h(S\cup B_r)$ 已在当前步之前确定）：若 $G\subseteq S$，$h(S)=0\le V_G(S)$；否则若 $\mathcal A^+(S)=\varnothing$ 则 $V_G(S)=+\infty$，平凡；否则 $V_G(S)=\min_{r}[c_r+V_G(S\cup B_r)]\ge\min_r[c_r+h(S\cup B_r)]\ge h(S)$（第一个不等号用归纳假设，第二个用 (P2)）。(c) 由 (a)(b)。∎

**命题 4.16（P10 的 CUT 族 = 二值势函数，已证）** 设 $X\subseteq 2^J$ 是 $S_0$-$G$ 割（$S_0\in X$，且 $\forall S\supseteq G:\ S\notin X$），定义
$$h_X(S)=\begin{cases}\operatorname{cut}(X),&S\in X,\\0,&S\notin X,\end{cases}\qquad \operatorname{cut}(X)=\inf\{c_r:\exists S\in X,\ r\in\mathcal A(S),\ S\cup B_r\notin X\}.$$
则 $h_X$ 是一致势函数，且 $h_X(S_0)=\operatorname{cut}(X)$；因此 $\operatorname{cut}(X)\le V_G(S_0)$，取 $X=X_k=\{|S\cap G|\le k\}$ 并对 $k$ 取 $\max$ 即得 P10 命题 4.1。

*证明*：(P1)：$S\supseteq G\Rightarrow S\notin X\Rightarrow h_X(S)=0$。(P2)：若 $S\notin X$ 则 $h_X(S)=0\le c_r+h_X(\cdot)$（各项 $\ge0$）；若 $S\in X$ 且 $r\in\mathcal A^+(S)$：当 $S\cup B_r\notin X$ 时 $c_r\ge\operatorname{cut}(X)$（跨割步的定义），故 $h_X(S)=\operatorname{cut}(X)\le c_r+0$；当 $S\cup B_r\in X$ 时 $h_X(S)=\operatorname{cut}(X)\le c_r+\operatorname{cut}(X)$。故 $h_X$ 一致，由命题 4.15(b) 得 $h_X(S_0)\le V_G(S_0)$；而 $S_0\in X$ 故 $h_X(S_0)=\operatorname{cut}(X)$。∎

**命题 4.17（P10 的 COVER 族 = 忽略前置的松弛回归图的对偶值，已证）** 在 $\mathcal G^{\rm reg}$ 中把所有边换成"忽略前置"的松弛边 $Q\to Q\setminus B_r$（权 $c_r$），得松弛图 $\mathcal G^{\rm reg,-}$，其对偶值记为 $\widehat V^{-}$。则在 M0 下对一切 $S$：
$$\min_{Q\subseteq S}\widehat V^{-}(Q)\ =\ L_{\mathrm{cover}}(G\setminus S):=\min\Big\{\sum_{r\in R'}c_r:\ R'\subseteq\mathcal R,\ \bigcup_{r\in R'}B_r\supseteq G\setminus S\Big\}.$$
因此 $\min_{Q\subseteq S}\widehat V^{-}(Q)\le\min_{Q\subseteq S}\widehat V(Q)=V_G(S)$，即 P10 命题 4.3 的 $\operatorname{price}\ge L_{\mathrm{cover}}$ 由定理 4.5 导出。

*证明*：（$\le$）取覆盖 $N:=G\setminus S$ 的最小规则集 $R'$（有限族，最小值可达），沿 $\mathcal G^{\rm reg,-}$ 依次用 $R'$ 中的规则，自 $G$ 到达 $Q:=G\setminus\bigcup_{r\in R'}B_r$；由 $N\subseteq\bigcup B_r$ 得 $Q\subseteq G\setminus N=G\cap S\subseteq S$，故 $\min_{Q'\subseteq S}\widehat V^-(Q')\le\widehat V^-(Q)\le\sum_{r\in R'}c_r=L_{\mathrm{cover}}(N)$。

（$\ge$）设 $\mathcal G^{\rm reg,-}$ 中一条自 $G$ 到 $Q\subseteq S$ 的路径用规则 $r_1,\dots,r_m$（按使用次序）。松弛边是集合差，故 $Q=G\setminus\bigcup_i B_{r_i}$（集合差与并的次序无关）；$Q\subseteq S$ 给出 $N=G\setminus S\subseteq\bigcup_i B_{r_i}$，即 $\{r_i\}$ 是 $N$ 的覆盖，于是 $\sum_i c_{r_i}\ge L_{\mathrm{cover}}(N)$。同一规则重复使用时并集不变而代价按重数累加，因 $c_r\ge0$ 重数不降低总代价，故按重数去重仍不破坏该下界。对 $Q\subseteq S$ 与全部合格路径取 $\min$ 得 $\min_{Q\subseteq S}\widehat V^-(Q)\ge L_{\mathrm{cover}}(N)$。

（与 $V_G$ 的比较）任一 $\mathcal G^{\rm reg}$ 中的路径 $G\to\dots\to Q$ 松弛后得到同代价的松弛路径 $G\to\dots\to Q'$，且由 $Q\setminus B_r\subseteq A_r\cup(Q\setminus B_r)$ 逐边归纳得 $Q'\subseteq Q$；故对每个 $Q$ 存在 $Q'\subseteq Q$ 使 $\widehat V^-(Q')\le\widehat V(Q)$，从而 $\min_{Q'\subseteq S}\widehat V^-(Q')\le\min_{Q\subseteq S}\widehat V(Q)=V_G(S)$（后一等号是定理 4.5）。合得 $L_{\mathrm{cover}}(G\setminus S)\le V_G(S)$，对 $S=S_0$ 即 P10 命题 4.3。∎

**备注 4.18（G7 的状态：从"猜"到两个已证位置）** feasibility-check 原本猜的是"$L_{\mathrm{cut}}$ 能否解释成回归图上忽略前置的一步路径"。命题 4.16–4.17 给出的答案把这条猜法拆成两半：能在松弛回归图上被解释的是 **COVER 族**（命题 4.17，等式成立，已证），而 **CUT 族属于势函数族**（命题 4.16，等式成立，已证）。两族因此在两个不同的框架里各有出处，但仍有三个未做：(i) 同一框架下两族的强度比较（哪个族在什么实例上严格强？P10 命题 4.19 的那族 $I_k$ 上 COVER-LP 给 2 而 $L_{\mathrm{cut}}$ 给 1，但这不是一般定理）；(ii) $L^{\mathrm{LP}}_{\mathrm{cover}}$ 是否恰是松弛图上某个 LP/对偶势的值（结构上像，未形式化）；(iii) 求和族 $L^{\Sigma}_{\mathrm{cut}}$ 不落在上述任何一族（它是"和"不是"max"，也已在备注 3.16 的 G2 里绑上跨树相容问题）。故 G7 保留，但内容已从"能否解释"变成"两框架的关系"。

**本节 [缺口]**：G5（$Q$ 空间规模无界定理）、G6（命题 4.10–4.12 依赖常数代价）、G7（上条的剩余三项）。

---

## 5. 合并：证书引导的双向搜索（CG-BS）

### 5.1 为什么要合并：两件簿记是同一个对象

把 §3 与 §4 的簿记并排放：

| 对象 | 状态侧读法 | 对偶侧读法 |
| --- | --- | --- |
| 引理 $\lambda$ 的覆盖 | $S\subseteq S_\lambda$（下闭集 $\downarrow S_\lambda$） | $Q\subseteq S_\lambda$（同一个下闭集） |
| 引理的下界 | $\forall S\subseteq S_\lambda:V_G(S)\ge L_\lambda$ | $\forall Q\subseteq S_\lambda:\widehat V(Q)\ge L_\lambda$ |
| meet 判定 | $Q\subseteq S$ | $Q\in\downarrow S$ |
| 上界来源 | 合法路径（$S_m\supseteq G$） | 合法路径（由 $\widehat V$ 反向执行） |
| 下界来源 | 引理库 $\Lambda$ | 对偶值 $\widehat V$（或对偶引理） |

表中各行的左右两列用的是**同一个关系** $\subseteq$（或者更准确地说：同一个下闭算子 $\downarrow$）。这不是巧合：定理 3.3 与定理 4.5 都是"为了把 $\downarrow$ 上的结论搬来搬去"而存在的。于是"证书引导的双向搜索"的正确表述不是两个模块的拼接，而是"在下闭集这一共同货币上做的两种记账"：前向每剪一棵子树，就向库里存一个下闭集下界；后向每算出一个 $Q$，就向 meet 表里存一个下闭集成员；两者在 $Q\in\downarrow S$ 这一条判定上会合。**（Rev.15 边界）** 表中下界两行彼此等价（定理 4.5）；但“合法引理 $\Rightarrow$ 下闭集下界”是单向，逆方向需 P10 四族完备，而四族不完备（P10 命题 4.27），故不能把“共同货币”读成四条等价。

**定理 5.2（共同货币定理，Rev.15 修订）** 在 M0 下，固定 $S_\lambda\subseteq J$ 与 $L\in\mathbb R_{\ge0}\cup\{+\infty\}$。下列**蕴含与等价**成立：
(i) 存在合法引理 $\lambda=(S_\lambda,L,\mathfrak P_\lambda)$；
(ii) 对一切 $S\subseteq S_\lambda$ 有 $V_G(S)\ge L$；
(iii) 对一切 $Q\subseteq S_\lambda$ 有 $\widehat V(Q)\ge L$；
(iv) $\min_{Q\subseteq S_\lambda}\widehat V(Q)\ge L$（等价地 $\min_{S\subseteq S_\lambda}V_G(S)\ge L$）。
则 **(i)$\Rightarrow$(ii)$\Leftrightarrow$(iii)$\Leftrightarrow$(iv)**。反向 (iv)$\Rightarrow$(i) **不成立**：P10 的四族下界不完备（反例见下）。原“四条等价”的声称（C-P12-14）**已撤回（原已证）**。

*证明*：(i)$\Rightarrow$(ii)：定理 3.3。(ii)$\Rightarrow$(iii)：由定理 4.5 取 $S=S_\lambda$ 得 $\min_{Q\subseteq S_\lambda}\widehat V(Q)=V_G(S_\lambda)\ge L$，故对每个 $Q\subseteq S_\lambda$ 都有 $\widehat V(Q)\ge L$。(iii)$\Rightarrow$(ii)：任给 $S\subseteq S_\lambda$，由定理 4.5 与 (iii)，$V_G(S)=\min_{Q\subseteq S}\widehat V(Q)\ge\min_{Q\subseteq S_\lambda}\widehat V(Q)\ge L$。(ii)$\Leftrightarrow$(iv) 由定理 4.5（取 $S=S_\lambda$ 与逐点取 $\min$）。

*反例（(iv)$\not\Rightarrow$(i)）*：取 P10 命题 4.27(b) 的 $k=2$ 实例：$J=\{a,b,x\}$、$G=\{a,b\}$、$S_0=\varnothing$，$r_1:\varnothing\to\{a\}(2)$、$r_2:\{a\}\to\{b\}(2)$、$r_3:\{x\}\to\{b\}(1)$。则 $V_G(\varnothing)=4$，而 $L_{\mathrm{hier}}=1$、$L^{\Sigma}=2$、$L_{\mathrm{cover}}=L^{\mathrm{LP}}=3$、$\beta=2$。取 $S_\lambda=\varnothing$、$L=4$：$\widehat V(\varnothing)=V_G(\varnothing)=4$，故 (ii)(iii)(iv) 成立（$\min_{Q\subseteq\varnothing}\widehat V(Q)=4$）；但没有任何 P10 合法下界证书在 $T_{S_\lambda}$ 上给出 $L=4$（四族最大只到 $\beta=2$），且 $L_\lambda=4$ 没有对应的证明对象，故 (i) 假。∎

**推论 5.3（三处用法）** (a) 引理剪枝 (R1) 与"对偶侧的下闭集下界"是同一件事；(b) 一条引理被 (R1) 拒绝（$S\not\subseteq S_\lambda$）时，逻辑上没有信息损失：它只对 $\downarrow S_\lambda$ 有效，而 meet 侧同样只关心 $Q\in\downarrow S$；(c) 若对偶侧存在 $Q^\ast\subseteq S_\lambda$ 使 $\widehat V(Q^\ast)<L$，则 $\lambda$ 必不合法（这是 JL1 的一个**独立于检查器的**证伪手段，可作为调试/测试用的交叉验证）。

### 5.2 CG-BS 的定义

**定义 5.4（CG-BS：证书引导的双向搜索）** 输入：M0 实例 $T$、初始引理库 $\Lambda_0$（每条合法，可为空）、前向/后向预算。维护以下状态：
- **前向**：优先队列 $F$（按 $g$ 或其上界 $g+h$ 排序）、闭集 $C_f$、上界 $U$（初始为任一可行路径的代价；若无可达路径则 $U=+\infty$）、搜索树 $\mathfrak T$。
- **后向**：优先队列 $B$（按 $\widehat V$，即自 $G$ 的 Dijkstra）、闭集 $C_b$、meet 表 $\mathsf M$（记录 $(S,Q)$ 与候选代价）。
- **引理库**：$\Lambda\supseteq\Lambda_0$，可在线增长。

循环（交错执行，次序任意）：
1. 从 $F$ 取节点 $(S,g)$。若 $G\subseteq S$ 则 $U\leftarrow\min(U,g)$ 并记为可行叶；否则若 $\mathcal A^+(S)=\varnothing$ 则记 (R2) 并可选地把 $(S,+\infty)$ 作为一条引理入库（推论 3.4）；否则若存在 $\lambda\in\Lambda$ 使 $S\subseteq S_\lambda$ 且 $g+L_\lambda\ge U$，则记 (R1) 并剪枝；否则把 $\mathcal A^+(S)$ 的每个子节点 $(S\cup B_r,\,g+c_r)$ 入 $F$ 并挂到 $\mathfrak T$。
2. 从 $B$ 取节点 $Q$。对每条 $r$ 算 $Q'=\operatorname{reg}_r(Q)$，若 $c_r+\widehat V(Q)<\widehat V(Q')$ 则更新并入队（Dijkstra 松弛）。
3. **meet 检测**：每当 $F$ 侧生成状态 $S$ 或 $B$ 侧生成条件 $Q$、或某节点被闭集接收时，对相应的已知对象做 $Q\subseteq S$ 的检查并按 $g(S)+\widehat V(Q)$ 记录候选；候选可用来更新 $U$（因为命题 4.10 保证它是一条合法路径的代价）。
4. 终止：$F$ 空或 $B$ 空（**穷尽终止**，见定理 5.7），或触发某个早停判据。**默认算法不用早停**：§5.4 的两条已证判据（定理 5.14、5.15）带明确适用条件（M0、Dijkstra 序、完整 meet 检测），条件不满足时一律回到穷尽终止；原型里它们也只在测试段出现。

**骨架（列表形式，与上面四步同构）**：(P1) 初始化 $U$ 为任一可行路径的代价（无则 $+\infty$）、$F=\{(S_0,0)\}$、$B=\{(G,0)\}$、$\Lambda=\Lambda_0$、$\mathsf M=\varnothing$；(P2) 当 $F\ne\varnothing$ 且 $B\ne\varnothing$ 时循环：从 $F$ 取节点并按 (R1)(R2)(R3) 展开或剪枝（可选地把学到的引理入 $\Lambda$），从 $B$ 取节点并按 $\widehat V$ 松弛 $\operatorname{reg}_r(Q)$；(P3) 每生成新对象（状态或条件）就与对侧的相容对象比对，更新 $\mathsf M$ 与 $U$；(P4) 返回 $(U,\Lambda_{\rm used},\mathsf M,\mathfrak T)$。终止判据见上一条第 4 点。

**备注 5.5（meet 检测的成本没有被定理管住）** 第 3 步的朴素实现是"每生成一个新对象就与对侧已生成的全部对象比一次"，成本 $O(n\cdot|F_{\rm gen}|\cdot|B_{\rm gen}|)$；更好的是按位集建前缀索引（trie/Superset 查询）。这一项的复杂度**没有**在本文里被任何定理约束，它与 $|Q\text{-空间前沿}|$ 同属缺口 G5。工程上可行的做法是先做"按 $|Q|$ 分桶 + 按 $S$ 做向上闭包的懒检查"，但这已是实现话题，本文不写进定理。

### 5.3 正确性

**命题 5.6（任意时刻的输出都是合法上界）** CG-BS 的 $U$ 在任何时刻都 $\ge\operatorname{price}(T,G)$：来自可行叶的 $U$ 是合法路径代价（P10 命题 4.5），来自 meet 的候选由命题 4.10 也是合法路径代价，取 $\min$ 仍 $\ge\operatorname{price}$。

*证明*：两条来源各由 P10 命题 4.5 与命题 4.10 保证；$\min$ 不改变下界性。∎

**定理 5.7（CG-BS 的正确性完全来自两侧各自）** (a) 若前向侧在有限步内穷尽（每个入 $F$ 的节点或被 (R1)(R2) 剪、或成叶、或展开）且库中所有引理合法，则 $U=\operatorname{price}(T,G)$，且按定理 3.8(iii) 组装的对象通过 JL1–JL3。(b) 若后向侧求得全部可达 $Q$ 的 $\widehat V$ 且前向侧求得全部可达 $S$ 的 $g$，则 $\mathsf M$ 上的 $\min$ 等于 $\operatorname{price}$（定理 4.11）；此时即使前向侧曾用引理剪过枝，只要剪掉的每个节点满足 (R1)，被剪子树里不含 $<\operatorname{price}$ 的解（定理 3.8(i)），故结论不变。

*证明*：(a) 即定理 3.8(ii)(iii)（CG-BS 的前向侧就是引理增强搜索）。(b) 定理 4.11 给出穷尽 meet 的 $\min=\operatorname{price}$；(i) 保证剪枝不改 $\operatorname{price}$。∎

**读法（本文最诚实的一句话）** 定理 5.7 说：合并后的算法**没有**自己的正确性定理，它的正确性是两侧各自正确性定理的和。因此合并的收益只能是**速度**，而速度在本文里没有任何定理（G5 未证、G7 未证；G4 本轮起有两条 sound 判据（定理 5.14、5.15），但那只是"敢停"的条件，不是"停在浅处"的速度定理）。这不是谦辞，而是这篇论文的实际形状：我们给出的是两个可验证机制 + 一个共同货币，而不是一个"更快的算法"的证明。

### 5.4 [缺口 G4] 早停：两个已证判据、一条反例族与一条退化命题

**备注 5.8（为什么标准割论证不能照搬）** 标准双向 Dijkstra 的早停证明有三块砖：(B1) 两侧在同一张图上；(B2) meet 是同一点（或同一条边）的相等判定；(B3) 一致性（consistent）使前沿值单调。这里三块都不在：
1. **两张图**：前向图的节点是 $S$、边 $S\to S\cup B_r$；后向图的节点是 $Q$、边 $Q\to\operatorname{reg}_r(Q)$。二者之间没有"同一条边"，只有命题 4.2 给出的局部等价（前提满足 ⟺ 回归后蕴含）。所以要用的不是"路径必跨割"，而是"同一序列的双向链"（定理 4.5 的 completeness 证明确实构造了这条链）。
2. **meet 是包含不是相等**：$Q\subseteq S$ 把 $2^J\times 2^J$ 里的一个**上升闭**区域连成"meet 区"，它不是图的边集上的分割；"边界"变成两个下闭簇的差，不再是一个点或一条边。
3. **前沿值不可配对**：前向侧的最小 $g$ 与后向侧的最小 $\widehat V$ 可能由两个**不相容**的对象取得（命题 5.9 的反例正是这样），因此"两最小值之和 $\ge U$"不能推出"无不优路径"。

**命题 5.9（朴素早停判据不 sound：一个可手算的反例）** 考虑判据：*若所有相容的前沿对 $(S,Q)$（$S$ 为前向未闭节点、$Q$ 为后向未闭节点，且 $Q\subseteq S$）都满足 $g(S)+\widehat V(Q)\ge U$，则停止并输出 $U$。* 此判据不 sound。

*反例*（详见附录 C.1）：$J=\{a,b,c\}$、$G=\{c\}$、$S_0=\varnothing$，规则
$$r_1:(\varnothing,\{a\},1),\quad r_2:(\{a\},\{b\},1),\quad r_3:(\{b\},\{c\},1),\quad r_4:(\varnothing,\{c\},4).$$
最优序列是 $r_1r_2r_3$，$\operatorname{price}=3$。取某一时刻：前向闭集 $\{\varnothing,\{a\}\}$、前向前沿 $\{\{a,b\}:2,\ \{c\}:4,\ \{a,c\}:5\}$（冒号后为 $g$）；后向闭集 $\{\{c\},\{a,c\},\{b\}\}$、后向前沿 $\{\{a\}:2,\ \{a,b\}:2,\ \varnothing:3\}$（冒号后为 $\widehat V$）。此时 $U=4$（由 $r_4$ 得到）。相容前沿对只有 $(\{a,b\},\{a\})$、$(\{a,b\},\{a,b\})$、$(\{a,b\},\varnothing)$、$(\{c\},\varnothing)$、$(\{a,c\},\{a\})$、$(\{a,c\},\varnothing)$ 等，逐一计算：$\min$ 为 $2+2=4\ge U$，判据触发并输出 $4$——但 $\operatorname{price}=3$。原因：紧 meet $(\{a\},\{a\})$ 满足 $g+\widehat V=1+2=3$，但 $\{a\}$ 在前向侧已闭、在后向侧未闭，落在"相容前沿对"的口径之外。（若实现在展开叶节点时才更新 $U$，则取前向闭集 $\{\varnothing,\{a\},\{c\}\}$（$U=4$ 已由可行叶 $\{c\}$ 给出）、前向前沿 $\{\{a,b\}:2,\ \{a,c\}:5\}$，后向侧同上；此时相容前沿对的最小值仍为 $2+2=4$，判据仍触发，结论不变。）∎

**备注 5.10（G4 的靶子：由命题 4.7 得到的验收条件）** 命题 4.7 说明：任何最优序列的每个位置 $i$ 都给出紧 meet $(S_i,Q_i)$，且 $g(S_i)+\widehat V(Q_i)=\operatorname{price}$。因此任何声称 sound 的早停判据 $C$（只依赖两侧已展开/已生成集合与 $U$）必须满足：若 $C$ 成立且 $U>\operatorname{price}$，则存在 $i$ 使"$(S_i,Q_i)$ 未被检出且 $C$ 仍成立"——而 $S_i\in C_f\cup F$、$Q_i\in C_b\cup B$ 总成立（沿最优路径）。于是**判据的设计目标是**：对每条最优路径与每个位置 $i$，判据在"两侧都还没到 $i$"时必须失败。这就是 G4 的一句可操作陈述（但仍不是证明）。研究票：把判据写成"两侧闭集的互不相容性"——即对 $S\in C_f$ 与 $Q\in C_b$ 的全部配对检查是否还存在 $Q\subseteq S$ 且 $g(S)+\widehat V(Q)<U$ 的对象，并给出该检查成立的充分条件。

**（本轮修订：G4 的现状）** G4 从"只有反例的开放问题"变成**部分闭合**：本节给出两条 sound 的早停判据（定理 5.14 的两前沿 min-sum 判据 $C_{\mathrm{cut}}$、定理 5.15 的 $Q$-空间覆盖判据 $C_{\mathrm{cov}}$）、一条 gap 引理（命题 5.13）与一条链+捷径反例族，并证明覆盖口径的判据在可行实例上**做不到**"两侧各半"（命题 5.16）。**但本文仍然不把任何早停放进默认算法**：定义 5.4 第 4 步的穷尽终止照旧，判据只在明确的适用条件下成立（M0、Dijkstra 序、**完整 meet 检测**），并且**仍然没有任何渐近速度定理**（G5）。

**命题 5.9 的口径修正（本轮）** 命题 5.9 的反例里 $U=4$，这个 $U$ 只在"meet 检测只比较前沿对"的口径下出现；若按定义 5.4 第 3 步的**完整**检测（闭集×前沿也算），附录 C.1 的那个数据点上 $(\{a\},\{a\})$ 是相容可见对且 $1+2=3$，故 $U$ 已是 3，判据不再误停。所以：命题 5.9 的结论（**"相容前沿对"判据不 sound**）成立且不可救（同实例上弹出 2 次时 $K_2$ 仍误停，$U=4$、$\operatorname{price}=3$，见 §5.5 的 G4sim 段），但它只是**一个判据**的反例，不是"任何自然判据都不 sound"的证据：定理 5.14 就是被这个反例逼出来的正面结论。

**定义 5.11（停机数据）** 一次 CG-BS 运行在某时刻的*停机数据*为
$$D=\big(C_f,\ F,\ \tilde g;\ C_b,\ B,\ \tilde{\widehat V};\ U\big),$$
其中 $C_f\subseteq 2^J$ 为前向闭集（值精确，等于 $g$），$F$ 为前向开表（已生成未弹出，暂定值 $\tilde g\ge g$），$C_b,B$ 同理（$\tilde{\widehat V}\ge\widehat V$）。记
$$G_f:=\min_{S\in F}\tilde g(S),\qquad B_b:=\min_{Q\in B}\tilde{\widehat V}(Q)$$
（空表取 $+\infty$）。**早停判据**就是 $D$ 上的可判定谓词 $C$；这正是"只依赖两侧已展开/已生成集合与 $U$"的形式化。

**定义 5.12（可接受判据）** 称 $C$ **可接受**，若
(E1) *soundness*：对每个 M0 实例 $T$ 与每个可达的停机数据 $D$，$C(D)\Rightarrow U_D=\operatorname{price}(T,G)$；
(E2) *非平凡性*：存在实例、可达数据 $D$ 与最短长度的最优序列 $\pi^\ast=(r_1,\dots,r_m)$，使 $C(D)$ 成立而 $S_{\lfloor m/2\rfloor}\notin C_f$、$Q_{\lceil m/2\rceil}\notin C_b$（两侧都没到最优链的中点）。
（E1）是硬要求；（E2）是"两侧各展开一半时可能成立"的精确化，它才是"早停有用"的意思。

**(H) 本节全部结论的共同假设**：(H1) M0（常数非负整数代价，值函数反单调）；(H2) 两侧按 $g$ / $\widehat V$ 的 Dijkstra 序弹出，故**闭集上的值精确**，且弹出即松弛其全部后继/回归（(I1)、(I2)）；(H3) **完整 meet 检测**，即定义 5.4 第 3 步：任何"已生成或已闭"的相容对 $(S,Q)$（$Q\subseteq S$）都记入 meet 表并按 $\tilde g(S)+\tilde{\widehat V}(Q)$ 更新 $U$（缺此条，见命题 5.13 之后的修正与备注 5.17）；(H4) 判据只在 $C_f\ne\varnothing$ 且 $G\in C_b$ 时检查（即已过初始化；由 Dijkstra 序此时必有 $S_0\in C_f$）。**(H4) 不是形式主义**：在初值数据（$C_f=\varnothing$、$U=+\infty$）上 (C1) 空真、$G_f=U=+\infty$ 也满足 $G_f\ge U$，两条判据都会"停"——这正是原型把阈值取 $\ge1$ 的原因。

**命题 5.13（gap 引理）** 在 (H) 下，设 $\pi^\ast=(r_1,\dots,r_m)$ 是最短长度的最优序列，轨迹 $S_i$ 与回归链 $Q_i$ 如命题 4.7，记 $\mathrm{prefix}(i)=\sum_{j\le i}c_{r_j}$、$\mathrm{suffix}(i)=\sum_{j>i}c_{r_j}$。若 $S_0\in C_f$ 且 $Q_m=G\in C_b$，令
$$x:=\min\{i:S_i\notin C_f\},\qquad y:=\max\{i:Q_i\notin C_b\}.$$
则：
(a) $x\ge y+2\;\Rightarrow\;U=\operatorname{price}$（$S_{y+1}\in C_f$ 且 $Q_{y+1}\in C_b$，紧 meet 被检出）；
(b) $x=y+1\;\Rightarrow\;S_y\in C_f$、$Q_y\in B$ 且 $\tilde{\widehat V}(Q_y)=\widehat V(Q_y)$，于是 $(S_y,Q_y)$ 是相容可见对、其和恰为 $\operatorname{price}$，故仍 $U=\operatorname{price}$；并且若 $x<m$ 则还有 $G_f+B_b\le \operatorname{price}+c_{r_x}$（$x=m$ 时 $S_m$ 是目标、不在 $F$ 里，此式不必成立，但 $U=\operatorname{price}$ 已由上一条给出）；
(c) $x\le y\;\Rightarrow\;G_f+B_b\le\operatorname{price}$。

*证明*：$U\ge\operatorname{price}$ 由命题 5.6 恒成立，故只需证上界。
(a) $y+1\le x-1$ 给出 $S_{y+1}\in C_f$；$y+1>y$ 给出 $Q_{y+1}\in C_b$。两者是被检出的一对，候选 $g(S_{y+1})+\widehat V(Q_{y+1})=\mathrm{prefix}(y+1)+\mathrm{suffix}(y+1)=\operatorname{price}$（命题 4.7），故 $U\le\operatorname{price}$。
(b) $x\ge1$ 故 $S_{x-1}=S_y\in C_f$；$Q_y\notin C_b$ 而 $Q_{y+1}\in C_b$（$y$ 的定义），由 (I2) 弹出 $Q_{y+1}$ 时松弛了 $Q_y=\operatorname{reg}_{r_{y+1}}(Q_{y+1})$，得 $\tilde{\widehat V}(Q_y)\le\widehat V(Q_{y+1})+c_{r_{y+1}}=\widehat V(Q_y)$；又恒有 $\tilde{\widehat V}\ge\widehat V$，故相等，且 $Q_y\in B$。于是 $(S_y,Q_y)$ 相容可见，和为 $\mathrm{prefix}(y)+\mathrm{suffix}(y)=\operatorname{price}$，由 (H3) 得 $U\le\operatorname{price}$。上界部分（设 $x<m$）：则 $S_x$ 非目标——若 $G\subseteq S_x$ 则 $\mathrm{suffix}(x)=\widehat V(Q_x)=0$，前缀 $(r_1,\dots,r_x)$ 就是同价而更短的解，与 $\pi^\ast$ 最短矛盾——且 $S_x\notin C_f$，故 $S_x\in F$；由 (I1) 从 $S_{x-1}\in C_f$ 松弛 $r_x$ 得 $\tilde g(S_x)\le g(S_{x-1})+c_{r_x}=g(S_x)$，又 $\tilde g\ge g$，故 $\tilde g(S_x)=g(S_x)=\mathrm{prefix}(x)$，即 $G_f\le\mathrm{prefix}(x)$。同理（用 $y$ 的定义与 (I2)）$B_b\le\widehat V(Q_y)=\mathrm{suffix}(y)$。两式相加得 $G_f+B_b\le\mathrm{prefix}(x)+\mathrm{suffix}(y)=\operatorname{price}+(\mathrm{prefix}(x)-\mathrm{prefix}(y))=\operatorname{price}+c_{r_x}$。
(c) $x\le y\le m-1$ 给出 $x<m$，故同样 $S_x\in F$、$G_f\le\mathrm{prefix}(x)$、$B_b\le\mathrm{suffix}(y)$，相加得 $G_f+B_b\le\operatorname{price}-(\mathrm{prefix}(y)-\mathrm{prefix}(x))\le\operatorname{price}$。∎

**读法**：命题 5.13 是 G4 的**结构答案**。(a)(b) 是"两侧覆盖到相邻或重叠位置"，此时紧 meet 就摆在可见集合里，$U$ 已经是 $\operatorname{price}$，判据不但安全、而且"停不停"只是记账问题；(c) 才是真正危险的情形，而在 (c) 里两前沿的**和**已经被压到 $\operatorname{price}$ 以下。定理 5.14 就是把这一句变成判据。

**定理 5.14（$C_{\mathrm{cut}}$：两前沿 min-sum 判据 sound）** 在 (H) 下（含 (H4)），判据
$$C_{\mathrm{cut}}(D)\ :\iff\ G_f+B_b\ \ge\ U$$
满足 (E1)。

*证明*（反证）：设 $C_{\mathrm{cut}}$ 成立而 $U>\operatorname{price}$。由命题 5.13，(a)(b) 两种情形都给出 $U=\operatorname{price}$，故只能是 (c)，那时 $G_f+B_b\le\operatorname{price}<U$，与 $C_{\mathrm{cut}}$ 矛盾。∎

**注（为什么反例还在）** 这个证明与标准双向 Dijkstra 的割论证无关：它没有"路径必跨割"这一步，而是对**同一条最优序列的两个下标** $x,y$ 做三分。命题 5.9 之所以能反证"相容前沿对"判据，是因为那个判据的左边被不相容的小和整除了一部分：$\mathcal A$ 只取前沿×前沿，丢掉了 $(S_y,Q_y)$ 这种"闭集×前沿"的紧对，于是 $G_f+B_b$ 与 $\min_{\mathcal A}$ 可以一个高于 $U$、一个低于 $U$。

**命题 5.13 的推论（链+捷径反例族）** 对 $m\ge2$ 取实例 $F_m$：原子 $a_1,\dots,a_m$，$G=\{a_m\}$，$S_0=\varnothing$，链规则 $(\varnothing,\{a_1\},1)$ 与 $(\{a_{i-1}\},\{a_i\},1)$，捷径 $(\varnothing,\{a_m\},m+1)$；$\operatorname{price}=m$。则：(i) 对 $m\ge3$，判据 $K_2$（只查相容前沿对）在该族的每个 $m$ 上至少误停一次（平衡交替弹出 2 次时 $U=m+1$）；(ii) $C_{\mathrm{cut}}$、$C_{\mathrm{cov}}$ 与纯前向判据 $G_f\ge U$ 在该族上误停 0 次（读数，见 §5.5 的 G4 段；$F_3$ 就是附录 C.1 的 $I_1$）。这族说明命题 5.9 不是孤例，而是"缺一类 meet 对"的一般后果。

**定理 5.15（$C_{\mathrm{cov}}$：$Q$-空间覆盖判据 sound；Rev.15 修订假设）** 在 (H) 下（含 (H4)），设 $\ell:2^J\to\overline{\mathbb R}_{\ge0}$ 可计算，且其子集最小满足
$$\ell^\ast(S):=\min_{Q\subseteq S}\ell(Q)\ \le\ V_G(S)\qquad(\forall S\subseteq J).$$
（已证实例：$\ell=\widehat V^{-}$ 时由命题 4.17 得 $\ell^\ast(S)=L_{\mathrm{cover}}(G\setminus S)\le V_G(S)$。混合口径“$\ell$ 在 $C_b$ 上取精确 $\widehat V$、其余取 $\widehat V^{-}$”的 $\ell^\ast\le V_G$ 还需 Dijkstra 序论证，本文未给，**待补**；原假设“逐点 $\ell\le\widehat V$”既非证明所用，也被 $\widehat V^{-}$ 反例否定：取 $J=\{a,b,x\},G=\{a,b\}$、$r:\{x\}\to\{a\}(1)$，则 $\widehat V(\{x,b\})=1$ 而 $\widehat V^{-}(\{x,b\})=+\infty$。）则判据
$$C_{\mathrm{cov}}(D)\ :\iff\ \forall S\in C_f:\quad g(S)+\ell^\ast(S)\ \ge\ U$$
满足 (E1)。

*证明*（反证）：设 $C_{\mathrm{cov}}$ 成立而 $U>\operatorname{price}$。此时 $\operatorname{price}>0$，故 $S_0$ 非目标（若 $G\subseteq S_0$ 则 $\operatorname{price}=0$），又 $g(S_0)=0$，由 (H4) 与 Dijkstra 序得 $S_0\in C_f$，于是 $x\ge1$、$S_{x-1}\in C_f$。由命题 4.7，$V_G(S_{x-1})=\widehat V(Q_{x-1})=\operatorname{price}-\mathrm{prefix}(x-1)=\mathrm{suffix}(x-1)$，又由假设 $\ell^\ast\le V_G$。把 $C_{\mathrm{cov}}$ 用在 $S=S_{x-1}$ 上：
$$\operatorname{price}=\mathrm{prefix}(x-1)+V_G(S_{x-1})\ \ge\ g(S_{x-1})+\ell^\ast(S_{x-1})\ \ge\ U,$$
矛盾。∎

**注（与 P10 的关系：判据就是"用下界族给未闭的 $Q$ 当替身"）** 取 $\ell=\widehat V^{-}$ 时，由命题 4.17 得 $\ell^\ast(S)=L_{\mathrm{cover}}(G\setminus S)$，于是 $C_{\mathrm{cov}}$ 读成
$$\forall S\in C_f:\quad g(S)+L_{\mathrm{cover}}(G\setminus S)\ \ge\ U,$$
即"**每个已闭状态 $S$ 都被 P10 的覆盖下界封口**"。把 $C_b$ 上的精确 $\widehat V$ 代入 $\ell$（混合口径）在逐点上未必满足 $\ell^\ast\le V_G$，需要 Dijkstra 序论证，**待补**；因此这里只把 $\ell=\widehat V^{-}$ 作为定理 5.15 的已证实例，混合 $\ell$ 只作 §5.5 J9 的自检读数。这与引理库是同一种簿记（定理 5.2 的已证方向）：判据需要的是"$\downarrow S$ 里每个 $Q$ 都被某个下界量覆盖"，$C_b$ 给精确值，其余由松弛族给。这条判据**不需要**任何 meet 检测口径，也不需要前沿值；代价是每次检查要做一次子集最小变换（$O(n2^n)$）。

**命题 5.16（$C_{\mathrm{cov}}$ 的退化：覆盖口径下"两侧各半"不可得）** 若想把定理 5.15 的检查从闭集推到"未闭状态"，可用的前向下界只有 $G_f$（暂定值 $\tilde g$ 是 $g$ 的**上界**，不能当下界；本文又没有前向启发式 $h$，见 G5、G7）。把覆盖判据写成
$$(C_1)\ \forall S\in C_f:\ g(S)+\ell^\ast(S)\ge U,\qquad (C_2)\ G_f+\min\{\ell^\ast(S):S\subseteq\mathrm{cl}(S_0),\ S\notin C_f\}\ge U$$
后，(C2) 仍然是 sound 的（同样用 $\ell^\ast\le V_G$ 与"未闭 $S$ 有 $g(S)\ge G_f$"）。但 $\ell(G)\le\widehat V(G)=0$ 给出 $\ell^\ast(S)=0$ 对一切 $S\supseteq G$ 成立，于是：**若实例可行且 $\mathrm{cl}(S_0)$ 内有目标超集尚未闭，则 (C2) 退化为 $G_f\ge U$**。也就是说，覆盖口径把"目标区域"的证明责任全部推回前向侧，停机点与纯前向判据同深。读数支持：$n=8$ 随机族上 $K_7$（即 (C1)）与 $K_4$（(C1)+(C2)）的平均弹出数 42.94，$\ge$ 纯前向判据 $K_0$ 的 27.42（§5.5）。**要打破这个退化，必须给前向侧一个新的下界（启发式或更强的 $\ell$），那是 G5/G7 的票。**

**备注 5.17（成对型判据恒真，因此没有信息）** 设判据取成 "$\min_{(S,Q)\in\mathcal A}[\tilde g(S)+\tilde{\widehat V}(Q)]\ge U$"，$\mathcal A$ 是可见相容对的任意子族。在 (H3) 下每个相容可见对的和都 $\ge U$（$U$ 正是这些和与叶值的最小值），故这类判据**恒真**，等价于"$U<+\infty$ 就停"。这就是 $K_2,K_3$ 不 sound 的结构原因：不是"漏查了某一对"，而是"对已知对取 min 再与 $U$ 比较"这件事本身不含信息。要有信息，必须引入**对未生成对象的界**：要么 $G_f,B_b$ 这种前沿界（定理 5.14），要么松弛 $\ell$（定理 5.15）。

**备注 5.18（哪些没有证，因此不采用）** 本轮还测了两条"看起来自然"的判据：$K_5$（把 $\ell$ 在 $B$ 上取**暂定值**）与 $K_6$（(C2) 只查前沿、用 $\tilde g$ 当下界）。两者在 6 组族、88,338 个对齐停机数据与 5 组平衡交替仿真上**误停 0 次**，但都能构造出误停机制（暂定值是上界被当下界用；未生成的目标超集不被检查）。**未证即不用**：它们不进 §5.5 的判据表，也不进任何结论。同理，$C_{\mathrm{cut}}$ 与 $C_{\mathrm{cov}}$ 的 soundness 都只保证"停对了"，**不保证"停得早"**：那需要渐近/结构性速度定理，仍属 G5。

### 5.5 实验判据与读数

**读数已落盘**：`experiments/p12-e1-certificate-lemmas.md`（E1）、`experiments/p12-e2-dual-bidirectional.md`（E2）、`experiments/p12-e3-early-stop.md`（G4，第三轮新增）、`experiments/p12_proto/results-实验数据/p12_proto_output.txt`（原始输出；零依赖 Rust，$n\le14$，全部分段单次运行约 0.3–0.45 s —— 第二轮新增的 E1b/E1c 会在 $n=8$ 上枚举 $2^m$ 规则子集与 $2^n$ 状态，故比上一轮的纯 E1/E2 慢一个量级）。下面这张表是判据清单：J1–J7、J8–J9（第三轮新增，对应定理 5.14、5.15）每条都对应上文一个定理或命题，故"判据失败"会直接指向定理的前提而不是参数；**E1b/E1c 两行没有定理对应，只登记读数**（分别对应在线学习与四族核对器）。**读数一律为判据级，不是性能基准；所有数字以落盘输出为准。**（J6 的组装校核本轮降为**记录一致性**；"独立验证"仅指 E1c 的四族核对器不读精确值表 $V$，它们与生成器同原型、同用 P10 定义 3.3/3.4/3.7，**不是独立第二实现**。Rev.15 限定。）

| 判据 | 检验对象 | 通过条件 | 失败意味着什么 |
| --- | --- | --- | --- |
| J1 | 定理 4.5（对偶等式） | 小规模（$n\le12$）全实例、全状态 $S$、全 $Q$ 上 $\min_{Q\subseteq S}\widehat V(Q)=V_G(S)$ 逐状态失配 0 | 实现里代价或回归算子与定义不一致；或状态相关代价未排除（G1） |
| J2 | 定理 4.11（穷尽 meet） | 穷尽 meet 的 $\min$ 与精确最优失配 0 | $g$ 或 $\widehat V$ 的松弛/闭集处理有错 |
| J3 | 定理 3.8（引理增强搜索） | $U$ 与无引理 B&B 的 $U$ 一致、且与精确最优一致；失配 0 | (R1) 判据的多算/少算；或引理库里有不合法的 $\lambda$ |
| J4 | 命题 3.14（复用） | 至少一例中同一引理被 $\ge2$ 个节点引用，且 JL1 只被调用一次/引理 | 检查位置仍在逐节点做（未得到复用收益） |
| J5 | 命题 3.11（支配） | 按乘积序删除被支配引理后，剪枝集合与节点数不变 | 用了单一定序清理库（会丢 (b) 情形的节点） |
| J6 | 定理 3.8(iii)（组装） | 剪枝记录满足 $S_v\subseteq S_\lambda$ 与 $g_v+L_\lambda\ge U_{\mathrm{final}}$（**记录一致性/自检读数**：其条件与 (R1) 同形，不构成独立 soundness 证据）；被引用引理的族检查由 E1c 同原型核对器重算通过；把任一 $L_\lambda$ 人为 $+1$（或 $+\infty$ 改大有限值）被 E1c 核对器拒绝（`exact` 型只算算术一致性，不作独立证据）。soundness 的依据是 P10 定理 4.15 与 E1c 对四族检查规则的逐条核对，不是本行的组装记录 | 组装规则与验证器的判据不对齐；或引理库里混入了不合法的 $\lambda$ |
| J7 | 命题 5.9（早停） | 附录 C.1 的小实例必须**复现**误停；任何"实验性早停"必须打标并与穷尽基线分别报告 | 若该实例不误停，说明实现的判据已被改成"另加检查"，须写清是什么检查（可能是 G4 的线索） |
| J8 | 定理 5.14（$C_{\mathrm{cut}}$：$G_f+B_b\ge U$） | 对齐停机数据扫描 6 组族共 88,338 个数据点上 `false_stops=0`；平衡交替仿真 0 误停且严格早于纯前向判据 $G_f\ge U$ | 若出现误停，说明 (H1)–(H3) 有一条不成立（最可能是 meet 检测口径被裁成"只比前沿对"） |
| J9 | 定理 5.15（$C_{\mathrm{cov}}$：$\forall S\in C_f,\ g(S)+\ell^\ast(S)\ge U$） | 同上，`false_stops=0`；$\ell=\widehat V^{-}$（定理 5.15 的已证实例）与“$C_b$ 上精确 $+$ 其余松弛”的混合口径（**自检读数**；$\ell^\ast\le V_G$ 待补）两种 | 若误停，说明 $\ell^\ast\le V_G$（松弛实现错了）或 $C_f$ 上有值不精确的成员 |
| E1b | 定义 3.7 的在线增长、命题 3.11 的前沿维护（**无定理对应，只登记读数**） | $U$ 与精确最优 0 失配；节点数/复用/库规模/支配删除/生成成本逐项落盘，且如实报告"有提升/持平/变差" | 库中含不合法 $\lambda$、或 (R1) 误剪、或把生成成本藏起来不提 |
| E1c | 四族**同原型核对器**（`cover`/`cut`/`lp`/`dead`），**不读 $V$ 表**、仍用同一 P10 定义与同一原型（**无定理对应，只登记读数**；不是独立第二实现） | 每族在全状态上接受自身引理、拒绝"更强声明"变异、且重算下界从不超过 $V_G$ | 验证器与 P10 定义 3.3/3.4/3.7 的检查不对齐（则该族读数不能用作 soundness 证据） |

**预期（不写读数，只写方向）**：(E1) J1–J3 应在 $n\le12$ 上 0 失配——这三条是纯算术/组合恒等式，若失配多半是实现的 bug 而非定理问题。(E2) J4 的复用数应随 $U$ 越紧（上界越好）而变大，因为 $(R1)$ 需要 $g+L_\lambda\ge U$ 容易满足；若观察不到复用，说明引理的 $L_\lambda$ 太弱（证明对象族问题，对应 P10 的族强度）。(E3) 引理库规模应随搜索推进而增长并出现支配清理；若前沿长时间保持单条，多半是下界值集合太稀疏。(E4) **不预期**"双向使指数减半"；即使小规模上节点数下降，也不得写成渐近主张（G5）。

**读数（2026-12-16 实跑（第二轮修订），逐字来自 `results-实验数据/p12_proto_output.txt`）**
- **J1（定理 4.5）**：4 个 $n=10$ 随机实例（seed 101–104）共 4096 个状态全枚举，`theoremH_total_mismatch=0`；$n=12,14$ 计时实例 `duality_ok=true`（全状态一致）。
- **J2（定理 4.11）**：穷尽 meet 最小值与精确最优逐实例一致，`theoremJ_mismatch_instances=0/4`；meet 对共 10,880 个。
- **J3（定理 3.8）**：20 个 $n=8,m=10$ 实例（seed 1–20）上引理搜索与基线搜索的 $U$ 均等于精确 $V_G(S_0)$，`U_mismatches=0`；`theoremB_violations=0`（587 条引理的全部子状态枚举无违例）。**注意：引理库是事后从基线访问状态构造的，节点数 408→281 只检验剪枝正确性，不是“在线学习加速”的性能读数。**（在线学习读数见本节的 E1b。）
- **J4（命题 3.14）**：事后库 `reuse_cases=2/20`、`max_reuse=2`。**在线库（E1b）**：`reuse_cases=6/20`（`lp`/`cover`）、`3/20`（`cut`），`max_reuse=13`/`15`；不可行族 17/20、`max_reuse=11`。判据“至少一例”通过；但“复用普遍”仍不成立。
- **J5（命题 3.11）**：删除被支配引理后节点数不变 `dominance_nodes_equal=20/20`；被删除引理数逐例 0–56。在线库的 Pareto 维护同样活跃：可行族上 `removed_dominated=123`（`lp`/`cover`）、`105`（`cut`），`rejected_dominated=111`/`174`，去重 `duplicates=2`。
- **J6（定理 3.8(iii)）**：剪枝记录覆盖与 $g+L_\lambda\ge U_{\mathrm{final}}$ 检查 `assembly_ok=20/20`（E1 事后段）与 `assembly_ok=20/20`（E1b 四个模式 × 两族，共 160 次搜索全过）——**降格为记录一致性/自检读数**（条件与 (R1) 同形，不作 soundness 证据）。变异检查分两类：`exact` 型的 `exact_mutation_rejected=15/20` 只是**算术一致性**（同义反复），不作独立 soundness 证据；E1c 的**同原型**四族核对器（`cover`/`cut`/`lp`/`dead`，不读 $V$ 表但同用 P10 定义，不是独立第二实现）在两族各 5120 个 (seed, 状态) 上逐族**接受 5120/5120、$L+1$（或 $+\infty$ 改大有限值）变异拒绝 5120/5120**，`dead` 族在不可行族的 20 个死端上 20/20 接受、20/20 拒绝；重算下界从未超过 $V_G(S)$（`bound_gt_V_crosscheck=0`）；E1b 中被实际引用的 128 条在线引理同样 128/128 接受、128/128 拒绝加强变异。
- **J7（命题 5.9）**：附录 C.1 实例 `price=3 U=4 min_compatible_frontier_sum=4 naive_early_stop=true => false stop reproduced=true`。
- **E1b（在线引理学习，新增读数；无定理对应）**：库从空起步、搜索中生成、按命题 3.11 乘积序维护、并跨运行重跑。**可行族（20 seed）**：基线 408 节点 → 在线 387（`lp`/`cover`，−5.1%）、407（`cut`，−0.2%）；逐例 `improved=4/20`/`same=16/20`/`worse=0/20`（`cut` 仅 `improved=1/20`）；重跑 372（−8.8%），`rerun_improved=7/20`、`rerun_same=12/20`、`rerun_worse=1/20`（seed 11：23→24）。**不可行族（20 seed，目标原子被删出所有 $B_r$）**：基线 530 → 在线 244（`improved=19/20`、`same=1/20`）→ 重跑 20（每 seed 1 个节点，根被 $L=+\infty$ 引理一次剪掉）。**结论按读数如实写：有提升但不普遍（可行族以持平为主），重跑可略变差；唯一的大幅下降出现在不可行实例上。**
- **E1b 的成本读数（必须与节点数一起读）**：累计 `gen_ops`（枚举操作量级）在可行族为 `dead` 0、`lp` 4,000、`cover` 3,020,800、`cut` 1,154,560，而基线搜索本身约 $408\times10\approx4{,}080$ 次规则检查 —— 故 `lp` 的生成成本与搜索同量级、`cover` 约 740 倍、`cut` 约 280 倍；**节点数下降不得读成时间下降**（`dead` 模式在不可行族上是例外：`gen_ops=200` 而省下 286 个节点）。
- **备注 3.4′ 的读数支持**：可行族的 20 个实例、全部 $2^8=256$ 个状态上没有死端（`dead_states=0`）；不可行族恰为每 seed 1 个（闭包状态），与“可行实例的可达状态上无 (R2) 叶”的证明一致。
- **族强度（读数，非定理）**：可行族 5120 个状态上 `lp_eq_cover=5120/5120`（LP 对偶与 COVER 完全同值）、`cut_gt_cover=0`、`cover_gt_cut=1024`、`equal=4096`；与 P10 的 C-P10-10(c)（单原子新增族上覆盖松弛退化）一致，但**不能外推**（G7 剩余项仍开放）。
- **G1 边界**：状态相关代价反例 $V_G(\varnothing)=1<V_G(\{b\})=5$（反单调失效），与命题 2.7 一致。
- **G5 的初步读数（非定理）**：$n=10$ 实例中有限 $Q$ 数 96–256 vs 有限状态数 1024（比值 4–10.7×），仅特定链式随机族的观察，不可外推。
- **G4 的读数（第三轮新增，非定理；判据只在这一段被测试，默认算法不用）**：见 `experiments/p12-e3-early-stop.md` 与 `results-实验数据/p12_proto_output.txt` 的 G4/G4sim 两段。做法：把"两侧闭集/前沿对齐"的停机状态**穷举**成阈值对 $(t_f,t_b)$（$C_f=\{S:g<t_f,\ S$ 非目标$\}$、$C_b=\{Q:\widehat V<t_b\}$，前沿由闭集松弛得到，$U$ 由叶值与全部相容可见对给出），逐条判据统计误停。
  - **对齐停机数据扫描**：穷举 $n=3,4,5$（规则池前置 $\in\{\varnothing\}\cup$ 单原子、增量单原子、代价 $\in\{1,2\}$；规则数 $\le3,3,2$）共 7,753 个实例（可行 1,881）、43,052 个数据点（可行 19,361）；随机族 $n=6$（150 实例）23,834 点、$n=8$（60 实例）20,976 点；链+捷径族 $m=2..8$ 476 点。合计 88,338 个数据点，`U_lt_price_violations=0`（命题 5.6 的一致性）。
  - **误停计数**（$U>\operatorname{price}$ 却判据成立）：$K_0$（$G_f\ge U$）0 / $C_{\mathrm{cut}}$（$K_1$）0 / $C_{\mathrm{cov}}$（$K_7,K_8$ 两种 $\ell$）0；$K_2$（相容前沿对）80（穷举族）$+1{,}513$（$n=6$）$+1{,}194$（$n=8$）；$K_3$（相容可见对，恒真）30（$n=6$）$+64$（$n=8$）$+0$（穷举族）；$K_5,K_6$ 0 但未证（备注 5.18）。
  - **平衡交替仿真（一前向弹出一后向弹出，完整检测）的节点读数**：$n=8$ 随机族穷尽终止平均弹出 65.10（前向 32.55 $+$ 后向 32.55），$K_0$ 27.42，$C_{\mathrm{cut}}$ 15.57（比 $K_0$ 少 43%），$C_{\mathrm{cov}}$ 42.94（$K_7$ 只 17/60 例先于穷尽触发），$K_2$ 2.13（51/60 例误停），$K_8$ 0/60（覆盖松弛在该族太弱）；$n=6$：穷尽 30.09、$K_0$ 16.56、$C_{\mathrm{cut}}$ 10.24、$K_2$ 2.51（114/150 误停）。**这一列是"弹出数"，不是时间；判据也不含任何渐近主张。**
  - **链+捷径族（命题 5.13 推论）**：$m=2..8$ 上 $K_2$ 各误停一次（$m=3$：弹出 2 次、$U=4$、$\operatorname{price}=3$），$K_3$ 同样；$K_1,K_0,K_7$ 0 误停；$m=8$ 时穷尽 32 次弹出、$K_0$ 16、$C_{\mathrm{cut}}$ 14。$U>\operatorname{price}$ 的数据上 `gap_max`（$G_f+B_b-\operatorname{price}$ 的最大值）为 **0**，与命题 5.13(c) 一致。

**本节 [缺口]**：G4（早停：本轮给出两条已证判据（定理 5.14、5.15）、反例族与退化命题，但**非平凡性的渐近部分仍无定理**）、G5（$Q$ 空间与 meet 检测成本）。

---

## 6. 缺口与开放问题（G1–G7）

七条缺口全部来自可行性检查稿，本文对每一条都做三件事：**给精确陈述**（可被证伪的形式）、**报告现状**（已证到哪一步）、**指出它使哪些定理失效**。凡本文新证的部分（命题 2.7、2.8、5.9、备注 4.18）都写进对应条目，不再单列。

| 编号 | 一句话 | 现状 | 读作 |
| --- | --- | --- | --- |
| G1 | 状态相关代价下引理 A 与定理 B 失效 | 反例已证；恢复条件 (R2) 已证；M1 下的 J1 改判未做 | 实现前置检查 |
| G2 | 求和族（$L^\Sigma_{\mathrm{cut}}$）跨树共享的相容性 | 充分条件 (N1) 已给，可维护性未证 | 工程约束 + 研究票 |
| G3 | novelty 边界 | 论证；取决于审稿人对定理 B/H 的"显然度"判断 | 写作纪律 |
| G4 | 交错早停条件 | **部分闭合**：两条判据已证（定理 5.14、5.15；Rev.15：5.15 假设改为 $\ell^\ast\le V_G$，取 $\ell=\widehat V^{-}$ 满足，混合 $\ell$ 待补）$+$ 反例族与退化命题（命题 5.13、5.16）；非平凡性的**渐近**部分未证 | 研究票（速度） |
| G5 | $Q$ 空间规模、前沿与 meet 检测成本 | 未证；与 P8 的 Q6 分支同源 | 研究票 |
| G6 | 命题 4.10–4.12 依赖常数代价 | 与 G1 同源 | 实现前置检查 |
| G7 | 与 P10 下界族的接口 | 部分闭合（命题 4.16、4.17）；剩余三项 | 部分研究票 |

**G1（状态相关代价）**
- *精确陈述*：设 $c_r:\mathcal S\to\mathbb R_{\ge0}$ 状态相关（M1）。问：是否存在可判定谓词 $(P)$ 使 $(P)$ 下 (i) 引理 2.4（$S\subseteq S'\Rightarrow V_G(S')\le V_G(S)$）成立，(ii) P10 四族的 J1 检查在 M1 下仍 sound（即给出 $T_{S_\lambda}$ 上 $\operatorname{price}$ 的有效下界）？
- *现状*：(i) 的答案部分已知：$P$ 可以是"$c_r$ 常数"（M0）或"$c_r$ 在包含序下反单调"（命题 2.8）；反例证明 $(P)$ 不可省（命题 2.7：$V_G(\{a\})=2$ 而 $V_G(\{a,x\})=11$，合法下界 $L_\lambda=10$ 从 $S_\lambda=\{a,x\}$ 传播到 $\{a\}$ 即得假命题）。(ii) 未做：P10 的 CUT/COVER/LP 论证在证明中用到"同一条序列在两处的代价相同"（P10 命题 4.1 的 $C(\pi)\ge c_{r_{t^\ast}}$），在 M1 下需重写成 $\ge\min$ 形式，其紧性未知。
- *影响*：定理 3.3 在不加条件时不再成立（命题 2.7 给出 $L_\lambda=10$ 而 $V_G(\{a\})=2$ 的直接反例）；推论 3.4 的 $L=+\infty$ 情形不受影响（只用到不可达性，不涉及代价比较）；定理 3.8(i) 的推导用引理 2.4，故同受影响。
- *研究票*：给出 (R2) 下四族的 M1 版检查器，并测其上界与 M0 版的比值。

**G2（求和族跨树相容）**
- *精确陈述*：设节点界用 P10 命题 4.2 的求和族 $L^{\Sigma}_{\mathrm{cut}}$。问：存在什么可在线检查的条件 $(N)$，使"引理被多个节点共享"与"共用求和组接"同时安全？
- *现状*：本文给出充分条件 (N1)（每条根—叶路径上同一 $\lambda$ 至多出现一次，且其层级割互异），并说明其证明（备注 3.16）；(N1) 的可在线维护性、以及违背 (N1) 时是否仍有其它求和顺序可闭合，**未证**。
- *影响*：只影响求和族；min 型组接（定理 3.8(iii)）不受影响，故主要结论不必设限。
- *研究票*：把 (N1) 改写成"引理库的层级割标签 + 树上的互异检查"，并在原型里仅对单层求和族开启。

**G3（novelty 的严格边界）**
- *精确陈述*：本文的哪一条增量是"已有技术的直接组合"，哪一条不是？可被证伪的形式：若审稿人能给出文献中已有的"由反单调性把单状态下界传播到下闭集 + 以引理引用为节点界的证书检查"的完整构造，则 (I1) 退化为重述；若已有"对 $V_G(S)=\min_{Q\subseteq S}\widehat V(Q)$ 的双向等式"，则 (I3) 退化为重述。
- *现状*：据我们检索（§7、`refs.md`），未找到上述两条的组合；但"未找到"不是"不存在"。可行性检查稿已把 G3 列为"必须用定理撑"的条目：按本文，撑住的是定理 3.8(iii)（检查位置移动）与定理 5.2（共同货币的已证方向），不是原型的剪枝比值。
- *影响*：无技术影响；影响论文的定位与措辞（§1.2）。
- *研究票*：若审稿人击穿，就按可行性检查稿的建议**降级为"工程实现 + 正确性说明"**，不硬撑。

**G4（交错早停）**
- *精确陈述*：求判据 $C$（只依赖 $U$、两侧的闭集与已生成集合）使：(i) $C$ 成立 $\Rightarrow U=\operatorname{price}$；(ii) 存在 $C$ 在"两侧各展开最优路径一半"时成立。等价地：给出 $C_f,C_b$ 上的一个可判定条件，使"未检出的紧 meet 必已在 $C_f$ 或 $C_b$ 中被覆盖"。
- *现状*：**部分闭合（第三轮）**。已证：割论证的三处失效（备注 5.8）；判据 $C_{\mathrm{cut}}$（$G_f+B_b\ge U$）的 soundness（定理 5.14）与判据 $C_{\mathrm{cov}}$（$\forall S\in C_f:g(S)+\ell^\ast(S)\ge U$，$\ell^\ast\le V_G$ 可计算；取 $\ell=\widehat V^{-}$ 满足，混合 $\ell$ 待补）的 soundness（定理 5.15）；支撑两者的 gap 引理与三情形分类（命题 5.13）；链+捷径反例族（命题 5.13 推论，$K_2$ 在每个 $m\ge3$ 上误停）；覆盖口径下"两侧各半"不可得的退化命题（命题 5.16）。**仍未证**：(i) 任何**非平凡性的渐近**陈述（以及 $C_{\mathrm{cov}}$ 混合 $\ell$ 口径的 $\ell^\ast\le V_G$，Rev.15 标待补）（"停得早"的比特/节点/时间定理）；(ii) 缺 (H3) 完整检测时的 sound 判据；(iii) 有前向启发式 $h$ 时 $C_{\mathrm{cov}}$ 的退化能否被打破。**默认算法仍用穷尽终止**；判据只在 §5.5 的 G4 段被测试。
- *影响*：只影响速度，不影响定理 5.7 的正确性。第三轮之后，适用性不再被压到"穷尽才敢说对"：在 (H1)–(H3) 下 $C_{\mathrm{cut}}$ 或 $C_{\mathrm{cov}}$ 成立即可停，且停机点严格浅于穷尽；但"浅多少"没有定理。J7 仍是一条必须复现的负对照（它的口径修正见 §5.4）。
- *研究票*：(a) 把 $C_{\mathrm{cov}}$ 的 $\ell$ 换成更强的下界族（P10 的 LP 对偶、求和族），看非平凡性能否在可行实例上出现（这是命题 5.16 指出的唯一出路）；(b) 在**不给完整检测**的簿记下找 sound 判据（例如把 meet 表做成"上闭集索引"而非逐对比较，成本问题见 G5）；(c) 与 Kaindl–Kainz 的 front-to-front 估计 [12] 对照，看是否需要一个跨图量 $h(S,Q)$。

**G5（$Q$ 空间规模与前沿成本）**
- *精确陈述*：是否存在结构参数 $\pi(T)$（如规则的前提规模、目标大小、树宽 $w$、$(\kappa,w)$ 等 P7/P8 参数）使 (i) $|Q\text{-前沿}|$ 或 $|\{Q:\widehat V(Q)<\infty\}|$ 有 $f(\pi(T))$ 的上界；(ii) meet 检测的总成本有多项式上界；(iii) 双向展开的节点数比单向少（在某个可证的比值意义下）？
- *现状*：三条都未证。本文只知道：$|\mathcal Q|\le2^n$（与前向相同）；前沿是反链，其最坏规模可达 $\binom{n}{\lfloor n/2\rfloor}$（命题 3.12 与反链文献 [30] 的同类界）；回归"可能大幅缩小"（多个前提合并成一个 $Q$）也可能不缩小——但没有定理。另有一条**效率读数（非定理，§5.5 E1b）**：在线引理学习在 20 个可行实例上把节点数从 408 降到 387（`lp`/`cover`，−5.1%）/407（`cut`），逐例 4/20 有提升、16/20 持平；不可行实例上 530→244（在线）→20（重跑）。前者说明"小规模上测量到的加速很有限"，后者来自 $L=+\infty$ 引理（备注 3.4′），两者都**不是** $Q$ 空间规模定理。
- *影响*：只影响效率主张；**不影响正确性**。
- *研究票*：先做小规模的"$Q$ 空间可达数 vs 状态空间可达数"对照（J2 的副产品），再考虑证明受限类（例如 $|A_r|\le2$、$|B_r|\le1$ 的链式族）上的上界。

**G6（常数代价）**
- *精确陈述*：命题 4.10（meet soundness）、4.11（J）、4.12（K）的证明用在哪一处常数代价？答：用在"前缀最优"与"同一序列在两处的代价相同"，从而 $g(S_i)+\widehat V(Q_i)=V_G(S)$ 的等式成立。
- *现状*：在 (R2)（反单调）下，命题 4.2 与定理 4.5 的证明需逐处核对：定理 4.5 的（$\ge$）方向执行同一序列、代价由状态决定，自 $S\supseteq Q$ 出发的轨迹各步状态更大，故按 (R2) 代价不增，得 $V_G(S)\le$ 路径代价、取 min 后仍成立；但（$\le$）方向得到的是 $\widehat V(Q_0)\le b$ 的**弱化**形式（因同一序列成本可能不同），所以等式可能退化为不等式。未写完。
- *影响*：同 G1。
- *研究票*：与 G1 合并成一条"从 M0 到 M1 的迁移清单"。

**G7（与 P10 下界族的接口）**
- *精确陈述*：三项待做：(i) 在同一框架下比较 CUT 族与 COVER 族（势函数族 vs 对偶族）的强度，给出一族严格强于另一族的实例族或反例；(ii) $L^{\mathrm{LP}}_{\mathrm{cover}}$ 是否恰为某个"松弛回归图上的 LP 对偶势"，若是则给方程；(iii) 求和族 $L^{\Sigma}_{\mathrm{cut}}$ 的位置（它既不是势的 max 也不是对偶的 min，是"和"）。
- *现状*：本文已把"谁是谁"钉住：CUT 族 = 二值势函数（命题 4.16），COVER 族 = 松弛回归图上的对偶值（命题 4.17），两者都从 $V_G$ 的上界侧导出（势族用命题 4.15(b)，对偶族用定理 4.5 的 min 形式）。比较与 (ii)(iii) 未做。
- *读数（非定理，§5.5 E1c）*：在 20 个 $n=8$ 可行实例的全部 5120 个状态上，层级 CUT 下界**从未严格强于** COVER 下界（`cut_gt_cover=0`、`cover_gt_cut=1024`、相等 4096），LP 对偶与 COVER 完全同值（`lp_eq_cover=5120/5120`）。这与 P10 的 C-P10-10(c)（单原子新增族上覆盖松弛退化）同向，但只是一族实例的读数，**不构成一般强度比较**；(i) 仍开放。
- *影响*：不影响任何定理的正确性；影响"引理库该优先用哪一族"的工程建议。
- *研究票*：(i) 用 P10 命题 4.19 的 $I_k$ 族做候选（该族上 $L_{\mathrm{cover}}$ 紧而 $L_{\mathrm{cut}}$ 弱），检查是否能推广成族；(ii) 猜 $\sum_a y_a$ 的形式与 Bellman 不等式族的关系，若成立即得一个"对偶势"概念。

---

## 7. 相关工作（真实文献，逐条说明与本文差异）

本节按五条线组织。每条引用的末尾都写"与本文差异"；文献号与 `refs.md` 一致，凡未核实的条目标 `[待核实]` 且不作论证支柱。

### 7.1 规划与概率规划里的死端检测、nogood 学习

- **[21] Steinmetz & Hoffmann (2017, AIJ)**：在状态空间搜索中在线精化"关键路径死端检测器"，产出 sound nogood 供后续搜索使用。*与本文差异*：他们学的是**布尔死端**（dead-end，$V=+\infty$），并以"检测器"（一组约束）的形式在线强化；我们学的是**定量引理** $(S_\lambda,L_\lambda,\mathfrak P_\lambda)$，$L_\lambda$ 可以是有限数，其有效性由 P10 的 J1 独立验证（不依赖学习器的正确性），并且能被多个节点共享（定理 3.8(iii) 的 JL1）、能在两次搜索之间复用（跨树）。反面：我们没有他们那样成熟的"检测器精化"实验循环，也没有关键路径启发式的工程细节。
- **[22] Steinmetz & Hoffmann (2017, ICAPS)**：比较"关键路径死端检测"与"nogood"两种方法，给出离线等价与在线学习。*与本文差异*：他们问"两种技术是否等价"，我们不做等价性比较；我们的用法是把 nogood 当作 $L=+\infty$ 的引理（推论 3.4），从而放进同一个检查器，不讨论其与检测器的等价性。
- **[23] Steinmetz & Hoffmann (2018, IJCAI)**：在**合取**上构造 LP 启发式（LP heuristics over conjunctions / 编译、收敛、nogood 学习）。*与本文差异*：他们的 LP 用来做**启发式求值**（求一个可采纳的数值估计），我们把同一族对偶当作**可验证证明对象**（$\mathfrak P_\lambda$），并证明它与松弛回归图的对偶值等式（命题 4.17）；换言之，在他们的语境里 LP 是"估价器"，在本文的语境里 LP 是"证书积木"——同族对象，不同角色。另外我们关心"检查一次、复用多次"的簿记，他们关心"合取如何摊薄 LP 成本"。
- **[24] Kolobov, Mausam & Weld (2010, AAAI)**：SixthSense，在 MDP 里以启发式识别死端。*与本文差异*：概率设定 + 启发式识别；本文是确定性单调设定，死端由 $L=\infty$ 的**证书**给出，从而"识别正确性"由检查器保证而非由启发式可靠性保证。
- **[15] Schiex & Verfaillie (1994)**、**[16] Razgon & Meisels (2007)**：CSP 中的 nogood 记录（前者静态/动态 CSP，后者用 responsibility sets 与 kernels 做搜索）。*与本文差异*：CSP 的 nogood 是"禁止某个赋值元组"，其语义是约束满足；本文的 nogood 是"某个知识状态的下闭集不可行/必贵"，语义是最优值下界。结构上的差别是显著的：我们把 nogood 组织成**下闭集** $\downarrow S_\lambda$ 而不是单个子句，于是一条引理覆盖 $2^{|S_\lambda|}$ 个状态（命题 3.14），代价是下界在 $\downarrow S_\lambda$ 上是常数（命题 3.6 的"天花板"）。
- **[25] Razgon 关于规划中 nogood 学习的工作**：可行性检查稿把它列为"重复风险提示"，但我们在 Crossref/OpenAlex/DBLP 上**未能核实**一篇"Razgon 在规划中做 nogood 学习"的条目（Razgon 的可核实 nogood 工作是 CSP 方向的 [16]）。按纪律记为 `[待核实: 检索词 "Razgon nogood learning planning"]`，本文不引它作任何论证支柱。

### 7.2 双向启发式搜索

- **[11] Nicholson (1966)**：双向最短路。**[12] Kaindl & Kainz (1997)**：双向启发式搜索的重新考察（含 front-to-front 估计与"何时值得双向"的讨论）。**[13] Holte, Felner, Sharon & Sturtevant (2017)**：MM 算法，保证在中点相遇的双向搜索。*与本文差异*：这三项都在**同一张图**上做双向，判据形如"前沿值之和 $\ge U$"并有 cut 论证（一致性 + 同一图为前提）；本文的两侧是两张不同的图（状态图与回归图），meet 是包含关系，命题 5.9 说明那套判据不能直接搬。我们的产出是"不能搬"的证据 + 一个正确的穷尽基线（定理 4.11），不是更快的双向算法。*与 [12] 的进一步差异*：Kaindl–Kainz 的 front-to-front 估计需要 $h(S,Q)$ 这种跨图量；本文的"中间段"完全由 $Q\subseteq S$ 与 $\widehat V(Q)$ 决定，不存在跨图估计量——而这正是 G7（跨框架比较）缺失的表现。
- **[14] Pohl (1971) 的双向搜索**：经典综述性工作，Crossref 未收录（会议/书章），记为 `[待核实: 检索词 "Pohl bi-directional search Machine Intelligence 6"]`；本文只在"双向搜索的源头"这一句上提及，不承担任何论证。

### 7.3 STRIPS 回归、删除松弛、启发式与 AND/OR 搜索

- **[1] Fikes & Nilsson (1971)**：STRIPS，含回归式目标分解。*与本文差异*：回归公式同型（备注 4.3）；差别在语义（经典 STRIPS 的状态是带负文字的完整赋值，本文是单调知识状态），由此得到两点：(a) 命题 4.2 成为纯集合论等式；(b) 定理 4.5 成为**双向等式**而不是"估计"。这不是说 STRIPS 没有对偶，而是说在单调格上对偶恰好取等。
- **[2] Bylander (1994)**、**[3] Helmert (2003)**：规划的计算复杂性（含 delete-free 的 NP-完全性等）。*与本文差异*：他们刻画"判定可达性/最优值的复杂性"；本文的命题（定理 3.3、4.5、4.11）都是等式/不等式，不涉及复杂性；复杂性只出现在"引理查找"（引 P10 命题 4.10(b) 与 [33]）。
- **[4] Bonet & Geffner (2001)**、**[5] Hoffmann & Nebel (2001)**：启发式规划（$h^{\max}$/$h^{\mathrm{add}}$、FF）。*与本文差异*：他们的启发式是**单状态的**数值估计，且通常不提供"可验证证书"；本文的下界有两种来源：单状态的势函数（命题 4.15 的族）与下闭集的对偶值/引理（命题 4.17、定理 5.2）。引理库与启发式是两个正交机制：前者剪"整片下闭集"，后者排序"单个节点"。
- **[6] Culberson & Schaeffer (1998)**：模式数据库（PDB）。*与本文差异*：PDB 是"预计算小模式的精确代价"作为可采纳启发式，其正确性依赖抽象的同态；本文的引理是"在残差实例上验证过的下界"，其正确性依赖 J1 检查器 + 引理 A 的传播，且允许 $L<+\infty$ 的任意族。PDB 可以看成"取 $S_\lambda$ 为某类投影状态"的特例思路，但本文的定义不预设投影。
- **[8] Dechter & Mateescu (2007)**：AND/OR 搜索空间（图模型的 AND/OR 树 + 缓存）。*与本文差异*：AND/OR 的分支是"变量/子问题分解"，其 AND 节点表示子问题分解的合取；本文后向搜索的节点是**单个充分知识条件** $Q$，边是 $r$ 的回归，没有显式的分解树。因此 AND/OR 的宽度/伪树参数不能直接搬到本文（这正是 G5 提到的"$\kappa,w$ 关系缺"的由来）。
- **[7] Hart, Nilsson & Raphael (1968)**：A*。*与本文差异*：A* 的 $f=g+h$ 是单节点判据；本文前向侧可以按 $g+h$ 排序（定义 5.4），但本文的下界机制（引理库）与排序机制（$h$）分开，且我们不主张任何 $h$。

### 7.4 CDCL/ASP、证明日志与可验证算法

- **[17] Marques-Silva & Sakallah (1999)**（GRASP）、**[18] Moskewicz et al. (2001)**（Chaff）、**[19] Bayardo & Schrag (1996)**：子句学习/回跳/冲突驱动的 SAT 求解。*与本文差异*：布尔层面的学习对象是**子句**，推导机制是归结；本文的学习对象是**带数值的下界断言**，推导机制是引理 A 的传播 + J1 检查。两者不可互推：子句学习不产生下界数值；本文的引理也不是归结的产物。此外，SAT 的子句一旦学到即被永久使用，而本文要处理"同一引理在多个节点、甚至多棵树里被引用"的簿记与支配问题（命题 3.11、3.12）。
- **[20] Niemelä (1999)**：ASP 的稳定模型语义作为约束编程范式，nogood（loop formula 型）是核心。*与本文差异*：ASP 的 nogood 判定是模型论的（稳定性/闭包），本文是"最优值下界"；且 ASP 的 nogood 由规则结构直接导出，本文的引理由任意一个 P10 证明对象给出（四族之一），来源更宽、检查成本更高。
- **[26] McConnell, Mehlhorn, Näher & Schweitzer (2011)**：可验证算法（certifying algorithms）的框架与检查器设计。*与本文差异*：他们给的是"算法 + 独立检查器 + 反例（witness of wrongness）"的通用框架；本文的引理在这个框架里是一种**可复用**的证书积木，其特殊点是"同一证书被多次引用"——经典 proof logging 的每条推导通常只用一次（DAG/树形），所以不需要我们的支配与共享簿记。
- **[27] Cruz-Filipe, Heule, Hunt, Kaufmann & Schneider-Kamp (2017)**、**[28] Heule, Hunt & Wetzler (2013)**：SAT 的证书检查与 clausal proof 修剪（RAT/DRAT 系）。*与本文差异*：它们处理的是"不可满足性证明"的机器检查与压缩；本文处理的是"最优性下界"的检查与复用。相同点只有"检查器必须独立、便宜、可拒绝"这一条纪律。

### 7.5 反链、知识编译与抽象精化

- **[30] De Wulf, Doyen, Henzinger & Raskin (2006)**：用反链表示前沿以判定语言包含/普遍性，避免显式枚举指数集。*与本文差异*：数学内核（包含序下的反链表示、Sperner 型指数界）相同；对象不同（自动机的状态集 vs $Q$ 空间的条件集），用途不同（判定包含 vs 剪枝/meet 前沿的表示）。本文只用它来支撑"前沿的最坏规模可以是指数"（命题 3.12、备注 4.13），不用它做算法。
- **[29] Darwiche & Marquis (2002)**：知识编译的 map（哪类表示支持哪类查询）。*与本文差异*：编译是"离线一次性构造可查询表示"，本文是"搜索中在线学习引理"，且我们**不**主张表示大小的定理（那属 P8 的 Q6 分支）。
- **[31] Clarke, Grumberg, Jha, Lu & Veith (2000)**：CEGAR（反例引导的抽象精化）。*与本文差异*：CEGAR 的精化来自**反例**（一条假路径）并修改抽象；本文的引理来自**下界证明**（不是反例），且不修改抽象、只加入可验证断言。两者共享的只是"用失败信息缩小搜索"这一抽象层。
- **[32] Bryant (1986)**：BDD（符号表示）；**[33] Karp (1972)**：集合覆盖的 NP-完全性（本文用它支撑"引理/下界的精确求值是 NP-hard"，见 P10 命题 4.10）。

### 7.6 差异总结

| 邻近工作 | 共享的部分 | 本文不同处 | 本文没有的 |
| --- | --- | --- | --- |
| 规划中的死端/nogood 学习 [21][22] | "记住失败以剪枝" | 定量引理 + 可验证检查器 + 跨节点共享（JL1） | 检测器的在线精化实验 |
| LP 启发式 [23] | LP 对偶这一族对象 | LP 当证书积木而非估价器；与松弛回归图对偶值取等（命题 4.17） | 大规模 LP 求解工程 |
| CSP 的 nogood [15][16] | nogood 记录 | nogood 组织成**下闭集**，成本常数 | 弧相容/前向检查系优化 |
| 双向启发式搜索 [11][12][13] | 两侧会合的思想 | 两张不同的图、包含式 meet；给出"割论证失效"、反例族与两条 sound 判据（定理 5.14、5.15） | 保证相遇的算法与渐近速度（G5 未证） |
| STRIPS 回归 [1] | 回归公式同型 | 单调知识状态上对偶取**等号**（定理 4.5） | 完整 STRIPS 语义（删除、负文字） |
| AND/OR 搜索 [8] | 自目标往回 | 单个充分条件 $Q$，不分树；无宽度参数 | AND/OR 宽度/伪树分析 |
| CDCL/ASP [17][18][19][20] | 学习与剪枝 | 学的是数值下界而非子句；来源是任意证明对象 | 单位传播、1-UIP 等 |
| 可验证算法/证明日志 [26][27][28] | 独立检查器 | 证书**复用**与支配（同一引理多次引用、跨树共享） | 大规模 UNSAT 证书工程 |
| 反链算法 [30] | 反链表示前沿 | 对象是 $Q$ 空间；用于剪枝/meet | 语言包含算法 |

**本节 [缺口]**：G3（novelty 边界）——文献检索只能证明"我们没找到"，不能证明"不存在"；本节因此把差异写成"可被击穿的具体断言"（每一行都写出"本文不同处"与"本文没有的"），以便审稿人直接反驳。另有 2 条 `[待核实]`（[14] Pohl 1971、[25] Razgon 规划方向 nogood 学习），均不作论证支柱。

---

## 8. 结论

按"能说什么/不能说什么"分列，避免把未证的东西读成结论。

**能说的（已证，M0 下）**：
1. 一条（定量）证书引理把"单状态的下界证明"免费传播到整个下闭集 $\downarrow S_\lambda$（定理 3.3），$L_\lambda=+\infty$ 时即经典 nogood（推论 3.4）；引理的强度有天花板 $V_G(S_\lambda)$（命题 3.6）。另：由闭包单调性（备注 3.4′），$L=+\infty$ 的 nogood 在 M0 只在不可行实例上触发（可行实例的可达状态上没有死端）。
2. "以引理引用为节点界"是一种**可靠**的证书形态：检查位置从 $T_{S_v}$ 移到 $T_{S_\lambda}$，代价是一条 $O(n)$ 覆盖检查，收益是同一引理应可被多个节点共享（定理 3.8(iii)、命题 3.10）。这一点与 P10 命题 4.18(b) 的"节点界不可跨节点复用"构成对照：复用不是免费的，但可以付得起。
3. 支配必须按 (覆盖, 下界) 的乘积序取 Pareto 前沿；被支配者删得掉，其余删不掉（命题 3.11）；前沿规模有 Sperner 型上界（命题 3.12）。
4. 在单调知识状态下，逆规则的弱前置条件与正向 Bellman 方程按定理 4.5 严格对偶；穷尽 meet 时 $\min_{(S,Q)}[g+\widehat V]=\operatorname{price}$（定理 4.11）；最优序列的每个位置都是**紧** meet（命题 4.7），这给了任何早停判据一条验收条件（备注 5.10）。
5. P10 的 CUT 族与 COVER 族各有出处：前者是二值势函数（命题 4.16），后者是松弛回归图的对偶值（命题 4.17）；后者顺带把 $\operatorname{price}\ge L_{\mathrm{cover}}$ 由定理 4.5 导出。
6. 合法引理蕴含下闭集下界，且该下界与对偶值等价（定理 5.2 的已证部分：$(i)\Rightarrow(ii)\Leftrightarrow(iii)\Leftrightarrow(iv)$）；**逆方向不成立**（P10 四族不完备；原“四条等价”已撤回（原已证），Rev.15）。CG-BS 的正确性完全来自两侧各自，合并只提供速度（定理 5.7）。
7. 早停（G4）**部分闭合**：在 (H)（M0、Dijkstra 序、完整 meet 检测）下，两前沿 min-sum 判据 $G_f+B_b\ge U$（定理 5.14）与 $Q$-空间覆盖判据 $\forall S\in C_f:g(S)+\ell^\ast(S)\ge U$（定理 5.15，假设 $\ell^\ast\le V_G$；$\ell=\widehat V^{-}$ 满足，混合 $\ell$ 待补）都是 sound 的；其证明不是割论证，而是对最优链下标 $(x,y)$ 的三情形分类（命题 5.13）。同时给出反例族（命题 5.13 推论：前沿对型判据在每个 $m\ge3$ 上误停）与一条退化命题（覆盖口径下"两侧各半"在可行实例上不可得，命题 5.16）。**"敢停"已证，"停得早多少"未证。**

**不能说的（`[缺口]`，逐条见 §6）**：状态相关代价下的传播（G1）；求和族跨树共享（G2）；novelty 的硬边界（G3）；交错早停的**渐近速度**（G4 的判据部分已证，但非平凡性只有读数）；$Q$ 空间与前沿规模的任何定理（G5）；$M1$ 下的支配（G6）；两族强度的统一比较（G7）。**特别是**：本文不声称“四条等价”（定理 5.2 的逆方向不成立，Rev.15 已撤回（原已证））、不声称多项式时间、不声称双向使指数减半、不声称早停让搜索变快（两条判据只保证"停对了"，§5.5 的 G4 读数只是弹出数、且只在 $n\le8$ 的族上）、**也不声称在线引理学习带来加速**（§5.5 的 E1b 读数：可行族 4/20 例节点数下降、16/20 持平、重跑偶有变差，且生成成本计入后并不划算）。

**这篇论文的形状**：它不是"一个新算法"，而是"两条已经闭合的定理线 + 一个把它们接起来的共同对象（下闭集）+ 一组精确的缺口"。若把可行性检查稿的两个方向分开写，§3 与 §4 是两个独立的技术报告；合起来写时，定理 5.2 是唯一真正只属于“合并”的东西，而它是一条**单向结构观察**（合法引理 $\Rightarrow$ 下闭集下界，加上下界与对偶值的等价；反向不成立，Rev.15 撤回“四条等价”），不是性能定理。我们选择如实写它，而不是把它包装成"框架"。

---

## 附录 A 记号表

| 记号 | 含义 | 出处 |
| --- | --- | --- |
| $J,\ n$ | 有限原子集与其大小 | 定义 2.1 |
| $r=(A_r,B_r,c_r)$ | 规则：前置、新增、代价 | 定义 2.1 |
| $\mathcal A(S),\ \mathcal A^+(S)$ | 可执行规则集、有效可执行规则集 | 定义 2.1 |
| $S_0,\ G,\ \mathcal S\subseteq 2^J$ | 初始状态、目标、状态空间 | 定义 2.1 |
| $V_G(S)$ | 以 $S$ 为初始状态的残差最优值 | 定义 2.2 |
| $\operatorname{price}(T,G)$ | $=V_G(S_0)$ | 定义 2.2 |
| $C(\pi)$ | 合法序列 $\pi$ 的代价 | 定义 2.2 |
| $c_r(S)$ | 状态相关代价（仅 M1） | 定义 2.6 |
| $\lambda=(S_\lambda,L_\lambda,\mathfrak P_\lambda)$ | 证书引理：作用域、下界、证明对象 | 定义 3.1 |
| $\downarrow S_\lambda$ | 下闭集 $\{S:S\subseteq S_\lambda\}$ | 定义 3.1 |
| $\Lambda,\ \Lambda_{\rm used}$ | 引理库、证书中被引用的引理集 | 定义 3.7、命题 3.10 |
| (R1)(R2)(R3) | 三种剪枝判据 | 定义 3.7 |
| JL1–JL3 | 引理证书的三条检查 | 定理 3.8(iii) |
| $\mathcal P(\lambda)$ | 被 $\lambda$ 判剪的 $(S,g,U)$ 三元组集 | 命题 3.11 |
| $\operatorname{reg}_r(Q)$ | 回归算子 $A_r\cup(Q\setminus B_r)$ | 定义 4.1 |
| $\mathcal G^{\rm reg},\ \mathcal G^{\rm reg,-}$ | 回归图、松弛回归图（忽略前置） | 定义 4.4、命题 4.17 |
| $\widehat V,\ \widehat V^{-}$ | 回归图上的对偶值、松弛对偶值 | 定义 4.4、命题 4.17 |
| $g(S)$ | 自 $S_0$ 到 $S$ 的最短代价 | 定义 4.9 |
| $(S,Q)$、meet | $Q\subseteq S$ 的配对、候选代价 $g(S)+\widehat V(Q)$ | 定义 4.9 |
| $\mathrm{Meet}$ | 全部 meet 的集合 | 定理 4.11 |
| $h,\ h_X$ | 一致势函数、由割 $X$ 生成的二值势 | 定义 4.14、命题 4.16 |
| $L_{\mathrm{cover}}$ | 集合覆盖下界 | 命题 4.17 |
| CG-BS | 证书引导的双向搜索 | 定义 5.4 |
| $D$ | 停机数据 $(C_f,F,\tilde g;C_b,B,\tilde{\widehat V};U)$ | 定义 5.11 |
| $G_f,\ B_b$ | 两侧开表的最小暂定值（前向/后向前沿界） | 定义 5.11 |
| $\ell,\ \ell^\ast$ | 对偶空间的可计算下界 $\le\widehat V$ 与其子集最小 | 定理 5.15 |
| $C_{\mathrm{cut}},\ C_{\mathrm{cov}}$ | 两前沿 min-sum 判据、$Q$-空间覆盖判据 | 定理 5.14、5.15 |
| $F,B,C_f,C_b,\mathsf M$ | 两侧队列、闭集、meet 表 | 定义 5.4 |
| G1–G7 | 七条缺口 | §6 |

> 记号冲突提示：本篇 $\mathcal S$ 只在"状态空间"意义上用；P1/P2 的 $\mathcal S(P)$、P6 的 $\mathcal S_{\mathrm{st}}$ 同源但不同物。本篇 $J$ 只作"有限原子集"，不作 P2 的值函数 $J(a,x)$。$V_G$ 与 P8 的 $\widehat V_G$（压缩后的查表表示）不同：本篇 $\widehat V$ 是**对偶值**（定义 4.4），与 P8 的 $\widehat V_G$ 只是同形不同物，凡引用处均随文注明。

## 附录 B 声称—证据对照（摘要）

| 编号 | 声称 | 状态 | 位置 |
| --- | --- | --- | --- |
| C-P12-01 | 引理 A（反单调）与失效条件 | 已证（M0）；M1 反例与恢复条件已证 | 引理 2.4、命题 2.7、2.8 |
| C-P12-02 | 定理 B（引理 soundness 与下闭集传播） | 已证（M0） | 定理 3.3 |
| C-P12-03 | 推论 C（经典 nogood 特例） | 已证 | 推论 3.4、备注 3.4′ |
| C-P12-04 | 引理强度天花板 | 已证 | 命题 3.6 |
| C-P12-05 | 定理 D（引理增强搜索 + 组装 JL1–JL3） | 已证（依赖 P10 定理 4.15 的归纳；Rev.15 继承 P10 的 JB0） | 定理 3.8 |
| C-P12-06 | 支配 = 乘积序 Pareto 前沿（只证 $\Rightarrow$；逆方向不再声称 iff） | 已证（$\Rightarrow$ 方向） | 命题 3.11、备注 3.11′ |
| C-P12-07 | 前沿规模 Sperner 型上界 | 已证 | 命题 3.12、备注 3.13 |
| C-P12-08 | 复用因子 $2^{|S_\lambda|}$ | 论证（上界，非渐近主张） | 命题 3.14、备注 3.15 |
| C-P12-09 | 命题 G（弱前置等价） | 已证（一般 $S,Q,r$） | 命题 4.2 |
| C-P12-10 | 定理 H（对偶 Bellman 等式） | 已证（M0） | 定理 4.5 |
| C-P12-11 | 紧 meet 链（最优序列每位置都紧） | 已证 | 命题 4.7 |
| C-P12-12 | 命题 I（meet soundness）、定理 J（穷尽最优）、命题 K（支配） | 已证（M0） | 命题 4.10、定理 4.11、命题 4.12 |
| C-P12-13 | 势函数族最大元 $V_G$；CUT 族 = 二值势；COVER 族 = 松弛回归图对偶值 | 已证 | 命题 4.15、4.16、4.17、备注 4.18 |
| C-P12-14 | 共同货币定理：原“四条等价”**已撤回（原已证）**；修订后 $(i)\Rightarrow(ii)\Leftrightarrow(iii)\Leftrightarrow(iv)$ 已证，$(iv)\Rightarrow(i)$ 不成立（P10 四族不完备；反例：P10 命题 4.27(b) $k=2$、$S_\lambda=\varnothing,L=4$） | 已撤回（原已证）；保留已证部分 | 定理 5.2、推论 5.3 |
| C-P12-15 | CG-BS 正确性来自两侧各自；合并只给速度 | 已证（正确性）/ 开放（速度） | 定义 5.4、命题 5.6、定理 5.7 |
| C-P12-16 | 早停（G4）：割论证三处失效 + 前沿对型判据的反例（$U=4$ 只在“只比前沿对”口径下出现；完整检测下 $U=3$）+ 两条 sound 判据（$C_{\mathrm{cov}}$ 假设 $\ell^\ast\le V_G$，混合 $\ell$ 待补）+ 退化命题 | 已证（判据与反例，条件化 (H)）/ **开放**（非平凡性的渐近部分） | 备注 5.8、命题 5.9、定义 5.11/5.12、命题 5.13、定理 5.14、5.15、命题 5.16、备注 5.17/5.18、附录 C.4 |
| C-P12-17 | 实现前置检查清单（G1 的 (R1)/(R2)、G2 的 (N1)、乘积序维护、JL1 只调一次） | 定义性观察（定义层可判定）+ 工程约束 | §6 的 G1/G2、命题 3.10、3.11、备注 3.4′ |
| C-P12-18 | 在线引理学习原型读数（**读数，非定理**） | 读数（可复现运行） | §5.5 的 E1b |
| C-P12-19 | $L=+\infty$ 引理在 M0 的适用范围（闭包单调性） | 已证（M0） | 备注 3.4′ |
| C-P12-20 | G4 的数学部分：gap 引理 + $C_{\mathrm{cut}}$/$C_{\mathrm{cov}}$ 的 soundness（$C_{\mathrm{cov}}$ 条件：$\ell^\ast\le V_G$）+ 链+捷径反例族 + 覆盖口径的退化 | 已证（条件化 (H)；$C_{\mathrm{cov}}$ 限 $\ell^\ast\le V_G$） | 命题 5.13、定理 5.14、5.15、命题 5.16 |
| C-P12-21 | G4 的原型读数（**读数，非定理**）：对齐停机数据扫描 6 组族 88,338 点与平衡交替仿真的弹出数 | 读数（可复现运行） | §5.5 的 G4 段；`experiments/p12-e3-early-stop.md` |

> 编号以 `claims.md` 为准（Rev.15 整体同步；此前附录 B 从 C-P12-06 起与 claims 错位，已修）。

## 附录 C 小实例核算（作者自校验，不计为 experiments 读数）

本节的算例用来钉住三处关键断言：命题 5.9（早停反例，C.1）、命题 2.7（G1 反例，C.2）与命题 5.13 的三情形分类（C.4，第三轮新增）。核算由本稿作者在写作时用约 40 行 Python 脚本完成（枚举状态、按 P10 命题 4.14 求 $V_G$、按定义 4.4 求 $\widehat V$、按定义 4.9 穷尽 meet），**不是** `experiments/p12-*.md` 的读数，也不承担任何性能主张；它的作用是"零失配地核一遍恒等式"，凡与 `experiments/p12-*.md` 的读数不同，以落盘读数（`experiments/p12_proto/results-实验数据/p12_proto_output.txt`）为准并要求对齐。

**C.1 实例 $I_1$（早停反例）** $J=\{a,b,c\}$、$G=\{c\}$、$S_0=\varnothing$，规则 $r_1=(\varnothing,\{a\},1)$、$r_2=(\{a\},\{b\},1)$、$r_3=(\{b\},\{c\},1)$、$r_4=(\varnothing,\{c\},4)$。

| $S$ | $\varnothing$ | $\{a\}$ | $\{b\}$ | $\{c\}$ | $\{a,b\}$ | $\{a,c\}$ | $\{b,c\}$ | $\{a,b,c\}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $V_G(S)$ | 3 | 2 | 1 | 0 | 1 | 0 | 0 | 0 |
| $\widehat V(S)$ | 3 | 2 | 1 | 0 | 2 | 1 | $+\infty$ | $+\infty$ |

核对：$\min_{Q\subseteq S}\widehat V(Q)=V_G(S)$ 对 8/8 个状态成立（定理 4.5）；穷尽 meet 的 $\min[g+\widehat V]=3$（定理 4.11）；最优序列 $r_1r_2r_3$ 的四对 $(S_i,Q_i)$ 为 $(\varnothing,\varnothing)$、$(\{a\},\{a\})$、$(\{a,b\},\{b\})$、$(\{a,b,c\},\{c\})$，其 $g+\widehat V$ 依次为 $0+3$、$1+2$、$2+1$、$3+0$，全为 3（命题 4.7 的紧 meet 链）。前向 Dijkstra 的闭集顺序（按 $g$）与后向 Dijkstra 的闭集顺序（按 $\widehat V$）被"展开 2 个/3 个节点"截断后，两侧前沿分别为 $\{\{a,b\}:2,\ \{c\}:4,\ \{a,c\}:5\}$ 与 $\{\{a\}:2,\ \{a,b\}:2,\ \varnothing:3\}$；此时相容前沿对的 $\min$ 为 $2+2=4$，而 $U=4$（$r_4$ 给），判据触发、输出 4，与 $\operatorname{price}=3$ 冲突（命题 5.9）。

**C.2 实例 $I_2$（G1 反例）** $J=\{a,b,c,x\}$、$G=\{c\}$、$S_0=\varnothing$，$r_1=(\varnothing,\{a\},1)$、$r_2=(\{a\},\{b\},1)$、$r_3=(\{b\},\{c\},c_{r_3})$ 且 $c_{r_3}(S)=1$（$x\notin S$）/ $10$（$x\in S$）。

| 量 | $S=\{a\}$ | $S_\lambda=\{a,x\}$ |
| --- | --- | --- |
| $V_G(S)$ | 2 | 11 |
| $L_{\mathrm{cover}}$（在 $T_S$ 上） | 1 | 10 |

核对：$\{a\}\subseteq\{a,x\}$ 但 $V_G(\{a\})=2<V_G(\{a,x\})=11$——引理 2.4 失效；在 $S_\lambda$ 上 $L_{\mathrm{cover}}=10$ 是**合法**下界（$10\le11$），由它传播到 $\{a\}$ 会得 $2\ge10$ 的假命题——定理 3.3 失效（命题 2.7）。

**C.4 实例 $F_m$ 与命题 5.13 的三情形核对（第三轮新增）** 取 $F_3$（即 C.1 的 $I_1$）：$J=\{a_1,a_2,a_3\}$、$G=\{a_3\}$、$S_0=\varnothing$、链规则 $(\varnothing,\{a_1\},1)$、$(\{a_1\},\{a_2\},1)$、$(\{a_2\},\{a_3\},1)$、捷径 $(\varnothing,\{a_3\},4)$。$\operatorname{price}=3$；$\pi^\ast=(r_1,r_2,r_3)$，$S_i=\{a_1,\dots,a_i\}$，$Q_i=\{a_i\}$，$\mathrm{prefix}(i)=i$、$\mathrm{suffix}(i)=3-i$（命题 4.7：四对的和都为 3）。

| 停机数据 | $(t_f,t_b)$ | $(x,y)$ | 命题 5.13 的情形 | $G_f+B_b$ | $U$ | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| B：平衡交替弹出 2 次 | $(1,1)$ | $(1,2)$ | (c) $x\le y$ | $1+1=2$ | 4 | $G_f+B_b\le\operatorname{price}=3$，$C_{\mathrm{cut}}$ 不触发（$K_2$ 在此误停） |
| A：附录 C.1 的数据 | $(2,2)$ | $(2,1)$ | (b) $x=y+1$ | $2+2=4$ | 3 | $G_f+B_b\le\operatorname{price}+c_{r_2}=4$，且 $(S_1,Q_1)=(\{a_1\},\{a_1\})$ 相容可见、和 $=1+2=3$ |

读数逐项：数据 A 的 $C_f=\{S_0,S_1\}$、$C_b=\{\{a_3\},\{a_2\},\{a_1,a_3\}\}$、$G_f=\tilde g(S_2)=2$、$B_b=\tilde{\widehat V}(\{a_1\})=2$，与 C.1 的"前向闭集 $\{\varnothing,\{a\}\}$、后向闭集 $\{\{c\},\{a,c\},\{b\}\}$"一致（注意 C.1 的 $\{b\}$ 就是这里的 $\{a_2\}$：$\widehat V(\{a_2\})=1<2$）；数据 B 的 $C_f=\{S_0\}$、$C_b=\{G\}$、$G_f=B_b=1$。两行的 $U$ 分别由"完整检测下的紧对"与"捷径叶值 4"给出，与 §5.5 的 G4 读数（链+捷径族上 `gap_max_while_U_gt_price=0`）一致。

**C.3 复跑与对齐** 上述核算与定理 3.3、4.5、4.11 以及定理 5.2 的已证方向（(ii)$\Leftrightarrow$(iii)$\Leftrightarrow$(iv)）的恒等式零失配；与 P10 的四族检查器（`p10_proto` 的 J1 实现）在 $I_2$ 上的一致性检查已在 `experiments/p12_proto` 中完成（J3 与 J7；见 `experiments/p12-e1-certificate-lemmas.md`、`p12-e2-dual-bidirectional.md`）。若读数与本附录不同，**以落盘读数为准**，并在 `claims.md` 的备注里记录差异来源。

## 附录 D 与共享文档的接口（本篇不改任何共享文件）

1. **不修改** `COMMON/axioms.md`、`COMMON/writing-guide.md`、`COMMON/corrigenda.md`、`README.md`、`SERIES.md`、其它论文与 `experiments/`。本篇只读它们。
2. **建议（不改）**：`COMMON/axioms.md` 若将来加"可验证证书"的交叉条目，建议把本篇的三个对象并列：引理 $\lambda$（定义 3.1）、对偶值 $\widehat V$（定义 4.4）、势函数 $h$（定义 4.14）；并注明本篇的 $\widehat V$ 与 P8 的 $\widehat V_G$ 同形不同物（附录 A 的冲突提示）。
3. **与 P10 的接口**：本篇依赖 P10 的定义 3.6、3.7、3.8、3.9 与 P10 定理 4.15 的归纳结构；新增一条节点界检查（JL2）与一条引理检查（JL1）。若 P10 后续修订节点界的定义，本篇的定理 3.8(iii) 需同步复核。**Rev.15**：P10 的 BBT 清单补 JB0（内部节点 $G\not\subseteq S_v$ 且 $\mathcal A^+\ne\varnothing$），本文 JL3 已同步继承。
4. **与 `SERIES.md` 的登记**：与 P7–P11 同样，本篇尚未列入 `README.md`/`SERIES.md` 的论文表；建议由仓库维护者统一登记（本篇不改这两个文件）。
5. **声称登记**：见 `claims.md`（C-P12-01..21），状态沿用系列四档并新增“定义性观察”“自检读数”（Rev.15），不虚升；另有一类**读数行**（C-P12-18、C-P12-21，非定理），不计进“已证”。

## 应用目录研究票登记（2026-12-18；不占 Rev 号、不新开 C 编号）

- 本篇**不改**正文。应用目录：`applications/combinatorial-explosion/rev4-gauge-budget.md` §3–§5 提出了一对层谱量（$\beta^-,\beta^+_L$）作为双向早停弹出数的夹逼（`[已证·草稿]`，范围：M0 + (H) + **(H6) 无剪枝** + $C_{\mathrm{cut}}$ 早停），并在 $I_n$ 上给 $2^n-\binom n{\lfloor n/2\rfloor}$ / $2^n+\binom{n+1}{\lfloor(n+1)/2\rfloor}$ 的精确层。
- **为何不写进本篇**：证明不在本篇正文；未经独立复核；自检读数（`experiments/r4_levelset_budget/`）不是独立实现；且红队首轮裁定有 P0（已修，仍属草稿）。若日后要升为 `C-P12-22`，需按本篇的定义—命题—证明体例重写并补 $(H5)_L$ 的适用条件。
- **它只用到本篇的**：$C_{\mathrm{cut}}$ 的 soundness（定理 5.14）、定义 5.4 的 (H)、对偶值 $\widehat V$（定义 4.4）与 Bellman 等式（定理 4.5）；**不用**已撤回的定理 5.2 四等式，也不用 $C_{\mathrm{cov}}$（需 $\ell^\ast\le V_G$）。
- 结尾可引的中性句（若审稿人问）：*“同一实例上的弹出数不是该实例的函数，它只被层谱量 $\beta^-\le\mathrm{pops}\le\beta^+_L$ 夹住；$h\ne0$、穷尽终止、含引理库剪枝的运行均在夹逼范围之外。”*
