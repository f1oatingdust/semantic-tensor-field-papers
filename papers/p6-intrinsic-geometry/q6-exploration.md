# Q6 专项：紧凑内生几何表示的可行性 / 不可能性探索

> 技术报告 / 附录草稿。对应 `COMMON/brief-intrinsic-geometry.md` §8（新开放问题 A）与 §9（Q6），
> 主文 `papers/p6-intrinsic-geometry/paper.md` §10、§12.5；声称编号 C-P6-13..（见 `claims.md`）；
> 实验设计与读数见 `experiments/q6-compression.md` 与 `experiments/q6_proto/`。
>
> 本报告的目标是**防止 Q6 停留在口号**：把"存在紧凑表示 $\mathcal Z$ 与 $\pi:\mathcal S\to\mathcal Z$"
> 拆成可判定、可证伪、可实验的精确命题，并给出**何时可能、何时不可能**的边界与真实读数。

---

## 0. 一句话结论

- **信息论层面 Q6 为定义性观察（Rev.15 更正，非实质已解）**：在固定规则系统与固定目标族 $\mathcal G$ 下，最粗的精确压缩就是"值剖面商" $\pi^*:S\mapsto (V_G(S))_{G\in\mathcal G}$，其类数 $c(\mathcal G)=|\mathrm{Im}\,\Phi_{\mathcal G}|$ 是所有精确压缩的下界，且被 $\pi^*$ 达到（命题 1；这是"只依赖 $\pi(S)$ 且精确"这一定义的直接改写，门槛在定义而非定理）。因此"是否存在"总为是，真正的问题变成**类数多大**与**$\widehat V$ 是否可算**。
- **类数由"答案信息预算"封顶**：$c(\mathcal G)\le\prod_{G\in\mathcal G}|\mathrm{Im}V_G|\le(nC_{\max}+2)^{|\mathcal G|}$（$0..nC_{\max}$ 与 $+\infty$ 单列，全文统一 $(nC_{\max}+2)$）。指数级不可压缩只可能来自两种通道：**指数多目标**（精确子集目标族，$c=2^n$）或**指数大值域**（单目标 + 超递增权重，$c=2^n$）或**两者混合**（$k$ 随机目标在 $k=\Theta(n)$ 时饱和）。
- **结构层面（可递推的压缩）与信息论层面严格分离**：加入"商上必须能写 Bellman 方程"（规则匹配型双模拟/同态）后，商可能几乎不压缩（随机系统 $n=10$：行为商 3–10 类 vs 双模拟商 720–1020 类），且双模拟商 $\ge$ 行为商（命题 3）。这是 Q6 的真正难点：**"最粗"与"可算"不可兼得**。
- **单调性给值函数加了强约束**：$S\subseteq S'\Rightarrow V_G(S')\le V_G(S)$（命题 4）。所以单目标值函数是反单调的，不能任意编码（如 parity 型交替值不可能出现）；能压缩的"回答"是受约束的。
- **可行的压缩来源**（每条附条件与代价）：(a) 规则稀疏/目标导向按需展开；(b) 对称性/双模拟/同构合并；(c) 目标相关原子投影；(d) 低树宽/因果 DAG 分解；(e) 缓存宏规则（只省求值步数，不缩小状态数）。
- **建议 Q6 重述**：拆成三条——信息论版（定义性观察，命题 1/2）、结构可递推版（核心开放：受限规则类上 $|\mathcal Z|=2^{o(n)}$ 且商可算）、算法版（$2^{o(n)}$ 时间精确算法或 ε-近似商；与 ETH/SETH 型下界关联）。

---

## 1. 形式化：任务族、值函数族、压缩映射、等价关系

### 1.1 基本对象（沿用主文 §6 记号）

**定义 1.1（规则系统）** 设 $J=\{x_1,\dots,x_n\}$ 有限原子集，$n=|J|$。规则集 $\mathcal R$ 有限，每条规则
$r=(A_r,B_r,c_r)$，$A_r,B_r\subseteq J$，$B_r\not\subseteq A_r$，$c_r:\mathcal S\to\mathbb R_{\ge0}$
（本文原型取常数整数代价 $c_r\in\mathbb Z_{\ge0}$）。状态为子集 $S\subseteq J$。称 $r$ 在 $S$ **可执行**当
$$r\in\mathcal A(S)\iff A_r\subseteq S\ \text{且}\ B_r\not\subseteq S,$$
执行结果 $S'=S\cup B_r$。状态转移图 $\Gamma$：顶点 $\mathcal S\subseteq 2^J$（从某初始族可达的子集，默认取全幂集 $2^J$），边 $(S,S\cup B_r)$ 标以 $r$。记系统 $\mathcal T=(\mathcal R,J)$。

**定义 1.2（目标族与值函数族）** 目标族是 $\mathcal G\subseteq 2^J$（"研究范围内"的目标集合）。对 $G\in\mathcal G$，值函数 $V_G:\mathcal S\to\mathbb R_{\ge0}\cup\{\infty\}$ 为 Bellman 解
$$V_G(S)=0\ \ (G\subseteq S),\qquad V_G(S)=\min_{r\in\mathcal A(S)}\big[c_r+V_G(S\cup B_r)\big]\ \ (G\not\subseteq S),$$
不可达时为 $+\infty$（主文定义 6.3；有限、确定、单调、非负下唯一且等于最短路径代价，定理 6.2）。
任务集合 $\mathcal Q\subseteq \mathcal S\times\mathcal G$；Q6 的表述"对研究范围内目标"即对 $\mathcal Q$ 中所有 $(S,G)$。

**定义 1.3（精确压缩 / 表示）** 给定 $(\mathcal T,\mathcal G)$，一个**精确压缩**是一对
$$\pi:\mathcal S\twoheadrightarrow\mathcal Z,\qquad \{\widehat V_G:\mathcal Z\to\mathbb R_{\ge0}\cup\{\infty\}\}_{G\in\mathcal G}$$
使对所有 $S\in\mathcal S,\ G\in\mathcal G$：
$$V_G(S)=\widehat V_G(\pi(S)).\tag{Q6-exact}$$
称 $|\mathcal Z|$ 为该表示的规模；若存在另一对使 $|\mathcal Z|\le f(n)$，说"存在 $f(n)$ 规模精确压缩"。
（要求 $\pi$ 满射到其像，否则可把未用状态删掉。）

**定义 1.4（行为等价：逐目标与目标族）**
- **逐目标**：$S\sim_G S' \iff V_G(S)=V_G(S')$。
- **目标族**：$S\sim_{\mathcal G} S'\iff \forall G\in\mathcal G:\ V_G(S)=V_G(S')$，即 $\sim_{\mathcal G}=\bigcap_{G\in\mathcal G}\sim_G$。
- **值剖面**：$\Phi_{\mathcal G}:\mathcal S\to(\mathbb R_{\ge0}\cup\{\infty\})^{\mathcal G}$，
  $\Phi_{\mathcal G}(S)=(V_G(S))_{G\in\mathcal G}$。则 $\sim_{\mathcal G}$ 正是 $\Phi_{\mathcal G}$ 的核（fiber 等价），
  故 $|\mathcal S/{\sim_{\mathcal G}}|=|\mathrm{Im}\,\Phi_{\mathcal G}|$。
- 若 $\mathcal G=\{G\}$ 为单目标，$\sim_G$ 的类数就是 $V_G$ 的**不同取值个数**。

**定义 1.5（结构兼容等价：规则匹配型双模拟 / 同态）** 等价关系 $\approx$ 称**目标兼容**若它满足
1. **目标一致**：$S\approx S'\Rightarrow \forall G\in\mathcal G\ (G\subseteq S\iff G\subseteq S')$；
2. **转移匹配**：$S\approx S'$ 时，对任意在 $S$ 可执行的 $r$，存在在 $S'$ 可执行的 $r'$，使
   $c_{r'}=c_r$（若代价状态相关则 $c_{r'}(S')=c_r(S)$）且 $S\cup B_r\approx S'\cup B_{r'}$；反之亦然。

$\approx_{\mathcal G}$ 记满足上述两条的**最粗**等价关系（最大双模拟；在有限状态上 = 划分精化的不动点，见 §4 算法）。说一个精确压缩是**结构可递推**的，若其核 $\ker\pi$ 目标兼容且 $\widehat V_G$ 满足商系统上的 Bellman 方程
$$\widehat V_G(q)=0\ (q\ \text{目标饱和}),\qquad \widehat V_G(q)=\min_{(c,q')\in\mathrm{Succ}(q)}[c+\widehat V_G(q')].$$

**注（为何要区分 $\sim_{\mathcal G}$ 与 $\approx_{\mathcal G}$）**：$\Phi_{\mathcal G}$ 的定义直接依赖 $V_G$，而 $V_G$ 正是要算的东西；因此"用行为等价类当 $\pi$"是**同义反复**（要判定类就要求出所有值）。$\approx_{\mathcal G}$ 只依赖规则的语法结构（可执行性 + 代价 + 后继相邻性），可由划分精化多项式地在状态图上计算，而不需要先解 Bellman。二者的差别就是 Q6 的要害。

---

### 1.2 命题 1：按行为等价类取商是最粗的精确压缩

**命题 1.1（最粗精确压缩 = 值剖面商）** 对固定 $(\mathcal T,\mathcal G)$：
1. 若 $(\pi,\{\widehat V_G\})$ 是精确压缩（定义 1.3），则其对任意 $S,S'$ 有
   $$\pi(S)=\pi(S')\ \Longrightarrow\ S\sim_{\mathcal G} S'\quad(\text{即}\ \ker\pi\subseteq{\sim_{\mathcal G}}).$$
2. 因此 $\pi$ 通过 $\Phi_{\mathcal G}$ 分解：存在 $h:\mathrm{Im}\,\Phi_{\mathcal G}\to\mathcal Z$ 使 $\pi=h\circ\Phi_{\mathcal G}$，于是
   $$|\mathcal Z|\ \ge\ |\mathrm{Im}\,\Phi_{\mathcal G}|.$$
3. 取 $\mathcal Z^*=\mathrm{Im}\,\Phi_{\mathcal G}$、$\pi^*=\Phi_{\mathcal G}$、$\widehat V_G(z)=z_G$，则是精确压缩且
   $$|\mathcal Z^*|=|\mathrm{Im}\,\Phi_{\mathcal G}|=|\mathcal S/{\sim_{\mathcal G}}|=c(\mathcal G),$$
   即 $\pi^*$ 达到所有精确压缩中的最小规模（**最粗**）。

*证明*。
(1) 若 $\pi(S)=\pi(S')=z$，则对每个 $G\in\mathcal G$，$V_G(S)=\widehat V_G(z)=V_G(S')$，按定义 1.4 得 $S\sim_{\mathcal G}S'$。
(2) 由 (1)，$\pi$ 在 $\Phi_{\mathcal G}$ 的每个纤维上为常值，故 $h(\Phi_{\mathcal G}(S)):=\pi(S)$ 良定义，且 $|\mathrm{Im}\,\pi|=|\mathcal Z|\ge|\mathrm{Im}\,\Phi_{\mathcal G}|$。
(3) 按定义 $z=\Phi_{\mathcal G}(S)$ 的第 $G$ 坐标就是 $V_G(S)$，故 $\widehat V_G(\pi^*(S))=z_G=V_G(S)$；规模 $=|\mathrm{Im}\,\Phi_{\mathcal G}|$。由 (2) 的最小性即得 $c(\mathcal G)=|\mathrm{Im}\,\Phi_{\mathcal G}|$。∎

**推论 1.2（不可辨识即不可压缩）** 若 $S\nsim_{\mathcal G}S'$，则对任何精确压缩必有 $\pi(S)\ne\pi(S')$；等价地
$$c(\mathcal G)=|\mathcal S/{\sim_{\mathcal G}}|=|\{\,(V_G(S))_{G\in\mathcal G}:S\in\mathcal S\,\}|.$$

**必须说清的三点（否则命题 1 会被误读成"Q6 已解"）**：
1. **逐 $G$ 定义 vs 族统一**：逐目标取商 $|\mathcal S/{\sim_G}|=|\mathrm{Im}V_G|$ 可远小于族商；要同时保留所有 $G\in\mathcal G$ 必须用交集 $\sim_{\mathcal G}$。对 $\mathcal G$ 的每个有限子族都有相应商，且 $\mathcal G_1\subseteq\mathcal G_2\Rightarrow{\sim_{\mathcal G_1}}\supseteq{\sim_{\mathcal G_2}}$（目标族越大，商越细）。若任务分布 $\mathcal D$ 只在某子族上赋概率，则"加权/期望"版本另述（§6 建议中提）。
2. **"存在性"是信息论的，不是算法的**：命题 1 只说明*若*允许任意 $\pi$ 与查表 $\widehat V$，则最小规模是确定的。计算 $\pi^*(S)$ 需要先求 $N=|\mathcal G|$ 个值函数——这与原问题同难；$\widehat V_G$ 是大小为 $c(\mathcal G)$ 的任意映射，没有结构保证。所以命题 1 **把 Q6 从"存在性"化归为"类数 + 可计算性 + 可递推性"**，而不是回答了它。
3. **$\pi^*$ 一般不是结构可递推的**：值纤维合并的状态在转移上不必兼容，商上不一定能写 Bellman（§1.4 命题 3）。

---

### 1.3 命题 2：答案信息预算（类数的上下界）

**命题 2.1（预算上界）** 对任意 $(\mathcal T,\mathcal G)$：
$$c(\mathcal G)\ \le\ |\mathrm{Im}\,\Phi_{\mathcal G}|\ \le\ \prod_{G\in\mathcal G}|\mathrm{Im}\,V_G|\ \le\ \min\big(|\mathcal S|,\ \textstyle\prod_{G\in\mathcal G}(nC_{\max}+2)\big),\tag{2.1}$$
其中最后一个不等式在**整数代价**且 $0\le c_r\le C_{\max}$、每条规则严格增原子（故路径长度 $\le n$）时成立，因为此时 $V_G(S)\in\{0,1,\dots,nC_{\max}\}\cup\{\infty\}$，至多 $nC_{\max}+2$ 个取值（$+\infty$ 单列）。
等价地：
$$c(\mathcal G)\le (nC_{\max}+2)^{|\mathcal G|}.$$

*证明*。第一个不等号是值剖面数 ≤ 各坐标值域大小之积（映射 $(V_G(S))_G$ 的像含于 Cartesian 积）。第二：$V_G(S)$ 是长度 $\le n$ 路径的代价和（或 $\infty$），路径长度每步增加 $\ge1$ 个原子故 $\le n$，整数代价和 $\in[0,nC_{\max}]$；若不可达则为 $+\infty$。∎

**推论 2.2（小目标族 ⇒ 必可压缩，信息论意义）**
- $|\mathcal G|=1$：$c\le nC_{\max}+2$（线性！）；
- $|\mathcal G|=k$ 固定：$c\le (nC_{\max}+2)^k$，$k=O(\log n)$ 且 $C_{\max}=\mathrm{poly}(n)$ 时为 $\mathrm{poly}(n)$（亚指数）；
- 要 $c(\mathcal G)=2^{\Omega(n)}$（本质不可压缩），必须满足**至少一条**：
  - (E1) 指数多目标：$|\mathcal G|=2^{\Omega(n)}$（如全体子集目标）；
  - (E2) 指数值域：某 $G$ 的 $|\mathrm{Im}V_G|=2^{\Omega(n)}$（需要权重数值本身带 $n$ 位信息，如 $c_r=2^{i}$，或代价为实数的任意精度）；
  - (E3) 二者折中：$|\mathcal G|=k$ 且 $\prod_G|\mathrm{Im}V_G|\ge 2^{\Omega(n)}$。

*评注*：推论 2.2 是 Q6 最重要的"正面"结构性结论：**在有界整数代价 + 小目标族下，"是否存在紧凑精确表示"自动成立**（信息论上），所以 Q6 的难点完全在"表示是否可算/可递推"。它同时给出不可压缩实例的精确配方（E1/E2/E3），并被 §3 的实验验证。

---

### 1.4 命题 3：值纤维商 vs 结构（双模拟）商

**命题 3.1（双模拟 ⇒ 值一致）** 若 $\approx$ 目标兼容（定义 1.5），则对所有 $G\in\mathcal G$：
$$S\approx S'\ \Rightarrow\ V_G(S)=V_G(S').$$
因此 $\approx_{\mathcal G}\ \subseteq\ \sim_{\mathcal G}$，且 $|\mathcal S/{\sim_{\mathcal G}}|\le|\mathcal S/{\approx_{\mathcal G}}|$。

*证明*。设 $\approx$ 目标兼容，$S\approx S'$，取 $S$ 上的一条最优执行序列 $r_1,\dots,r_m$（到目标饱和状态 $S_m\supseteq G$，或证明两侧同为 $\infty$）。对 $t$ 归纳，用两条性质构造 $S'$ 上的序列 $r'_1,\dots,r'_m$：由转移匹配，$S'_{t-1}\approx S_{t-1}$ 且 $r_t$ 在 $S_{t-1}$ 可执行，存在 $r'_t$ 在 $S'_{t-1}$ 可执行且 $c_{r'_t}=c_{r_t}$、$S'_{t}\approx S_t$。于是 $\sum_t c_{r'_t}=\sum_t c_{r_t}$，终态 $S'_m\approx S_m$。由目标一致（$S_m\supseteq G\Rightarrow S'_m\supseteq G$），$S'_m$ 也目标饱和，故 $V_G(S')\le V_G(S)$。交换 $S,S'$ 得反向不等式；两边都不可达时同为 $\infty$。∎

**命题 3.2（商上 Bellman 良定义）** 设 $\approx=\approx_{\mathcal G}$。则商集 $\mathcal Z=\mathcal S/{\approx}$ 上，每个类 $q$ 的"出边代价-目标类多重集"
$\{(c_r,\,[S\cup B_r]_\approx): r\in\mathcal A(S)\}$ 与代表 $S$ 的选择无关（由转移匹配 + 定义 1.5(2)）。故 $\widehat V_G$ 由商上的 Bellman 方程唯一确定且对每个代表给出 $V_G$；$(\pi_\approx,\widehat V_G)$ 是结构可递推的精确压缩。

*证明*。若 $S\approx S'$，定义 1.5(2) 给出两者可执行规则之间存在保代价、保目标类的配对，故上述多重集相等。商图有限、代价非负，Bellman 最小不动点 = 最短路值；由命题 3.1 及商上每条路径对应原图上等代价路径，值相同。∎

**命题 3.3（严格分离）** 存在规则系统与目标，使 $|\mathcal S/{\sim_{\mathcal G}}|<|\mathcal S/{\approx_{\mathcal G}}|=|\mathcal S|$（行为商极小，双模拟商无压缩）。实验读数（`experiments/q6_proto/results-实验数据/q6_proto_output.txt`，实验 2c）：
- 随机系统 $n=10$（10 条单原子规则 + 6–8 条合取规则，随机代价 $1..3$），单目标：行为商 **3、4、10** 类，双模拟商 **720、956、1020** 类（$|\mathcal S|=1024$）；
- 双群对称系统（群 A 代价 1、群 B 代价 2，各 4 原子）：行为商 13 类、双模拟商 25 类（$=5\times5$），严格大于；
- 单群对称系统（$n$ 个同代价独立原子，$G=J$）：二者相等，均为 $n+1$ 类（7,9,11,13 对 $n=6,8,10,12$），商上 Bellman 精确验证通过。
∎（构造性证据在原型；理论陈述：见 §3.3 例 C 的对称群 + 随机代价反例。）

**结论（Q6 的二难）**：
$$\underbrace{|\mathcal S/{\sim_{\mathcal G}}|}_{\text{最粗，但 }\widehat V\text{ 是查表，}\pi^*\text{ 需求值}}\ \le\ \underbrace{|\mathcal S/{\approx_{\mathcal G}}|}_{\text{可递推 Bellman，但可能几乎不压缩}}$$
精确压缩的**信息论下界**与**结构可实现压缩**之间存在可指数级的鸿沟。Q6 若要成为可证命题，必须选边：要么允许查表（则已由命题 1/2 回答），要么要求可递推（则问题变成：在哪些规则类上 $\approx_{\mathcal G}$ 小，或存在大小 $\le|\mathcal S/{\approx}|$ 的因子化/符号表示）。

---

### 1.5 命题 4：单调系统的反单调性（值函数的结构约束）

**命题 4.1（antitone）** 在单调规则系统（$S'=S\cup B_r$，$B_r\not\subseteq S$，$c_r\ge0$）上，若 $S\subseteq S'$（同属 $\mathcal S$），则
$$V_G(S')\le V_G(S)\qquad(\forall G).$$

*证明*。取 $S$ 上达到 $G$ 的（有限步，因严格增原子故 $\le n$ 步）序列 $r_1,\dots,r_m$，记 $S_0=S,\ S_t=S_{t-1}\cup B_{r_t}$。在 $S'$ 上按同一顺序模拟，维护不变量 $T_t\supseteq S_t$ 且累计代价 $\le\sum_{i\le t} c_{r_i}$：
- 初始 $T_0=S'\supseteq S=S_0$，代价 0；
- 步 $t$：规则 $r_t$ 满足 $A_{r_t}\subseteq S_{t-1}\subseteq T_{t-1}$。
  - 若 $B_{r_t}\subseteq T_{t-1}$：**跳过**该步，令 $T_t=T_{t-1}$；则 $T_t\supseteq T_{t-1}\supseteq S_{t-1}$ 且 $S_t=S_{t-1}\cup B_{r_t}$；由于 $T_{t-1}\supseteq S_{t-1}$ 且 $B_{r_t}\subseteq T_{t-1}$，有 $S_t\subseteq T_{t-1}=T_t$；代价不变（用非负性）。
  - 否则执行 $r_t$（此时 $A_{r_t}\subseteq T_{t-1}$、$B_{r_t}\not\subseteq T_{t-1}$，可执行），$T_t=T_{t-1}\cup B_{r_t}$，累计代价加 $c_{r_t}$，且 $T_t\supseteq S_{t-1}\cup B_{r_t}=S_t$。
- 终态 $T_m\supseteq S_m\supseteq G$，总代价 $\le\sum_t c_{r_t}=V_G(S)$。故 $V_G(S')\le V_G(S)$。∎

**推论 4.2** 
(a) 在"全部子集可达"的单调系统中，$V_G$ 作为集合函数是反单调的；因此**不是任意函数都能充当目标值**。例如"按 $|S|$ 奇偶交替取两不同值"的 parity 型函数不是反单调的，不能等于任何单调系统的 $V_G$（$|S|\ge2$ 时反单调性迫使这一列单调不增，不可能交替）。
(b) 这说明 §5 的 XOR/parity 障碍（Q3）在压缩层不是直接以"parity 值函数"的形式出现——parity 信息不能由单目标的 $V_G$ 携带；它只能以**多目标族**或**大值域**的方式进入（命题 2 的 E1/E2），这正是 §3 下界实例采用的构造。

---

## 2. 什么时候不可能：指数下界实例与边界

以下三个实例（都在原型里实现了，见 §3）分别对应推论 2.2 的三条逃逸通道。

### 2.1 例 A（E1：精确子集目标族，指数多目标）

**构造**。规则 $\mathcal R_0=\{(\varnothing,\{x_i\},1)\}_{i=1}^n$（每个原子独立设定，代价 1）。
目标族取某块 $B\subseteq J$（$|B|=b$）的全体子集：$\mathcal G=2^B$。
则 $V_A(S)=|A\setminus S|=|A\setminus(S\cap B)|$（$A\subseteq B$），故
$$c(\mathcal G)=|\mathcal S/{\sim_{\mathcal G}}|=2^b$$
（单点目标 $\{x\}\in\mathcal G$ 给出 $V_{\{x\}}(S)=0\iff x\in S$，可读出 $S\cap B$ 的每一位；反之所有 $A$ 的值只依赖 $S\cap B$）。当 $b=n$ 时 $c(\mathcal G)=2^n=|\mathcal S|$，**任何精确压缩的压缩比为 1（零压缩）**；当 $b<n$ 时压缩比 $2^{b-n}$，且恰好等于"答案信息"（$2^b$ 个不同剖面）。

**读数**（$n=10$，`q6_impossibility.tsv`）：$b=2,4,6,8,10$ → 类数 $4,16,64,256,1024$（$=2^b$ 逐项相等），占全状态比例 $0.0039,0.0156,0.0625,0.25,1.0$；耗时 $0.18$–$43.1$ ms（$b=10$ 时 $\mathcal G$ 有 1024 个目标，逐一 DP）。

**这精确卡死"答案信息预算"**：$|\mathcal Z|\ge|\mathcal G|=2^b$ 且被达到，是命题 2 的紧性演示。**注意这是精确压缩**；若允许近似（见 2.3），可进一步压缩。

### 2.2 例 B（E2：单目标 + 超递增权重，指数值域）

**构造**。$\mathcal R=\{(\varnothing,\{x_i\},2^{i-1})\}_{i=1}^n$，单目标 $G=J$。则
$$V_J(S)=\sum_{i:\,x_i\notin S} 2^{i-1},$$
即缺失原子的二进制编码。所有 $2^n$ 个状态取值互异（二进制唯一性），故即使 $|\mathcal G|=1$ 也有
$$c(\{J\})=2^n=|\mathcal S|.$$

**读数**：$n=4,6,8,10,12,14,16$ → 不同值个数 $=16,64,256,1024,4096,16384,65536=2^n$，占比恒为 100%，$n=16$ 耗时 3.66 ms。

**解读（诚实说明两个层面）**：
- 信息论层面：这是命题 2 中"指数值域"通道的直接实现；**单目标**不能阻止指数多类，只要值的数值精度足够（输入规模：$n$ 条规则、每条代价的编码长度 $\Theta(n)$ 位，总输入 $\Theta(n^2)$ 位；输出值也有 $n$ 位）。因此"单目标必压缩到多项式"这一直觉**在无界权重下是错的**（命题 2 的界是 $(nC_{\max}+2)$，$C_{\max}=2^n$ 时退化为 $2^n$ 以上）。
- 算法层面：值本身是 $n$ 位整数，读一个值要 $\Theta(n)$ 位输出；所以 $|\mathcal Z|=2^n$ 不是"算法做不到"而是"答案携带 $2^n$ 个不同数字"——**精确表示**被迫区分它们，但**求解单个 $V_J(S)$ 仍是 $O(n)$**（这里规则独立）。所以例 B 也展示了"$|\mathcal Z|$ 大" ≠ "计算难"：Q6 的 $|\mathcal Z|$ 判据必须与"计算时间"分开（§6 重述建议的来源）。

### 2.3 近似版本：ε-商

若把 (Q6-exact) 放松为 $|V_G(S)-\widehat V_G(\pi(S))|\le\varepsilon$ 对所有 $(S,G)$，则按分桶 $\pi_\varepsilon(S)=\prod_G\lfloor V_G(S)/\varepsilon\rfloor$ 有
$$|\mathcal Z_\varepsilon|\le\prod_{G}\big(\lceil nC_{\max}/\varepsilon\rceil+2\big),\qquad \text{每坐标误差}\le\varepsilon.$$
**读数**：例 B、$n=14$、$\varepsilon=2^{10}$ → 类数 16384 降到 **16**（占比 0.098%），实际最大绝对误差 $=1023\le \varepsilon$。即**精确版本的零压缩在 ε-版本下变成 1024× 压缩**。这说明"不可能性"的锋利程度完全依赖于是否允许近似误差与误差如何度量（绝对/相对/平均/最坏）。

### 2.4 例 C（E3：$k$ 随机目标族，饱和曲线）

**构造**。$n=10$ 独立原子（单位代价），随机抽 $k$ 个目标子集，统计剖面类数。**读数**：
$k=1,2,3,4,6,8,10,15,20$ → 类数 $9,39,100,252,728,768,768,1024,1024$（占 1024 状态比例 $0.0088$–$1.0$）。
**解读**：目标族从 1 增长到 ~15 就把值剖面几乎完全区分（$k$ 稍大即饱和到 $|\mathcal S|$）。所以"研究范围内目标族"的大小是压缩能否存在的第一决定因素：**小目标族（$k\le O(1)$ 或 $O(\log n)$）→ 存在亚指数/多项式精确商；$k=\Theta(n)$ 随机目标 → 饱和无压缩。**

### 2.5 下界什么时候不咬（边界）

- $|\mathcal G|=1$ 且整数代价有界 $C_{\max}=\mathrm{poly}(n)$：$c\le nC_{\max}+2$（线性/多项式）——此时**精确压缩必然存在**（信息论）；剩下的问题是 $\widehat V$ 能否比 $2^n$ DP 更快地求值（算法问题，§6）。
- $|\mathcal G|=O(\log n)$：$c\le(nC_{\max}+2)^{O(\log n)}=\mathrm{quasipoly}$。
- **不可压缩的三个来源必须显式出现在 Q6 的陈述里**：目标族指数大 / 权重精度指数高 / 目标族与权重共同编码 $n$ 位信息（实验 2c 的随机 8 目标即已饱和：768–1024 类）。

---

## 3. 什么时候可能：五条压缩来源的形式条件与代价

以下每条给"形式条件 $\to$ 可保证的压缩/缩减 $\to$ 代价与失败模式"，并在原型里有对应读数（实验 1、2、4）。

| 来源 | 形式条件 | 压缩/缩减 | 代价/失败模式 | 原型读数 |
| --- | --- | --- | --- | --- |
| **(a) 规则稀疏 / 局部依赖 → 按需展开** | 从 $S_0$ 出发前向可达闭包 $\mathrm{Reach}(S_0)$ 小；或目标导向搜索（Dijkstra/A*）只展开必要状态 | 访问状态数 $=$ 闭包/展开数，不必枚举 $2^n$；不改写状态表示 | 最坏仍 $2^n$；Dijkstra 无启发时展开所有 $g<opt$ 的状态；A* 需可采纳 $h$ | $n=16,k=6$：闭包 7168/65536 = 10.9%，Dijkstra 1268，A* 6（值=6，与 DP 一致；见下表） |
| **(b) 等价状态合并（对称 / 同构 / 双模拟）** | 存在保持 $\mathcal R$ 的规则置换群 $\Pi$（更一般：规则匹配型双模拟 $\approx_{\mathcal G}$ 的类数小） | $|\mathcal Z|\le$ 双模拟类数；同代价独立原子群：$n+1$ 类，压缩比 $(n+1)/2^n$ | 需对称/结构重复；随机系统几乎无合并；双模拟商≥行为商（命题 3.3） | 单群 $n=12$：13/4096（0.32%）；双群 4+4：25/256（9.8%）；随机 $n=10$：720–1020/1024（几乎不压） |
| **(c) 目标族受限 → 投影到相关原子** | 目标相关原子闭包 $R(G)$：从 $G$ 出发反复吸收"后件与当前集合相交的规则"的前件与后件：$R\leftarrow G$; 若 $B_r\cap R\ne\varnothing$ 则 $R\leftarrow R\cup A_r\cup B_r$。可证 $V_G(S)=V_G(S\cap R)$（见下） | 商大小 $\le 2^{|R|}$，压缩比 $2^{|R|-n}$ | 只对单个 $G$（或 $R(\mathcal G)=\bigcup_G R(G)$）有效；若规则强耦合所有原子则 $R=J$ | $n=16,k=6$：$|R|=6$，全 65536 状态逐一验证 $V_G(S)=V_G(S\cap R)$ 成立（`proj_ok=true`） |
| **(d) 单调累积与因果 DAG 偏序 → 分解/因子化** | 规则-变量交互图树宽 $\le w$（或规则超图有向无环、可分块），代价可加、目标可分解 | 因子化表示大小 $\exp(O(w\log n))$ 或乘积 $\prod 2^{|bag|}$ | 高树宽 / 高阶耦合（XOR 型）破坏分解（Q3）；树宽计算 NP-hard [待核实: "treewidth NP-complete Arnborg Corneil Proskurowski"] | 未直接实测（原型仅覆盖块状结构）；标注 [实验缺失] |
| **(e) 缓存 / 历史路径复用（宏规则）** | P6 §8 的可靠宏（外部前置闭包 + 可靠路径） | 减少路径长度与求值步数（$\Delta d$），**不**缩小状态空间 | 只影响求值时间，不改变 $|\mathcal Z|$；失效条件见 P6 §8.4 | 引用 P6 E3（$\Delta d=11$；$\mathcal J$ 最优 $k^*=1$），本原型未重做 |

**来源 (c) 的形式证明（投影引理）**。设 $R$ 按上述闭包规则由 $G$ 构造。则
1. 若规则 $r$ 满足 $B_r\cap R\ne\varnothing$，则 $A_r\cup B_r\subseteq R$（闭包不动点）；
2. 若 $B_r\cap R=\varnothing$，则 $r$ 永不产生 $R$ 中原子，从而对任何 $S$ 只增 $J\setminus R$ 的原子；
3. 于是对任意 $S$，$(V_G(S)$ 与 $V_G(S\cap R))$ 相同：$\ge$ 由单调性（命题 4：$S\cap R\subseteq S$）；$\le$ 由模拟 $S\cap R$ 的最优序列（该序列只用 (1) 型规则，其可执行性与 $B_r\not\subseteq S$ 的判定只依赖 $S\cap R$ 位，且 $R$-位 结果一致）；$J\setminus R$ 的原子既不使 (1) 型规则失效也不被其需要。∎（实验 1 对全部 $2^{16}$ 状态数值验证 `proj_ok=true`。）

**来源 (a) 的读数表**（实验 1，`results-实验数据/q6_scaling.tsv`；目标块 $k=6$，链 + 竞争捷径 + 无关原子）：

| $n$ | 全状态 $2^n$ | 全 DP 耗时 | DFS+memo 访问 | DFS 耗时 | Dijkstra 展开 | A* 展开 | 值 | 一致 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 256 | 0.058 ms | 28 | 59.5 µs | 20 | 6 | 6 | ✓ |
| 10 | 1024 | 0.094 ms | 112 | 58.5 µs | 64 | 6 | 6 | ✓ |
| 12 | 4096 | 0.343 ms | 448 | 165.8 µs | 192 | 6 | 6 | ✓ |
| 14 | 16384 | 1.257 ms | 1792 | 565.5 µs | 522 | 6 | 6 | ✓ |
| 16 | 65536 | 5.020 ms | 7168 | 2279 µs | 1268 | 6 | 6 | ✓ |

读法：DFS+memo 访问数 $=7\cdot2^{n-6}$（可达目标块状态 7 个 × 无关原子任意子集），随 $n$ 增长仍是 $2^{n-k}$（**稀疏规则并未消除指数**，只是把指数从 $n$ 降为无关原子数 $n-|R|$）；Dijkstra/A* 因为只关心到达目标的最短路径，展开数远小于闭包（A* 在 $n\le16$ 恒为 6，即最优路径上的步数）。这一条与命题 2 一致：**按需展开不是"紧凑表示"，而是"少求值"**；它可以是 Q6 中"$\widehat V$ 可算"成分的现实机制，但不是 $|\mathcal Z|$ 的压缩。

---

## 4. 原型实现（`experiments/q6_proto/`）

零依赖 Rust（`edition 2021`，无 crate 依赖，离线构建 `cargo build --release --offline`，约 2.4 s）。单文件 `src/main.rs`（~830 行），单次运行 ~0.14–0.24 s（含全部四个实验，读数见 `results-实验数据/`）。状态用 `u32` 位掩码（$n\le16$），代价 `u64`。

| 组件 | 函数 | 说明 |
| --- | --- | --- |
| (i) 全状态 DP | `values_all(sys, goal)` | 按 popcount 降序的 Bellman 递推，$O(2^n|\mathcal R|)$ |
| (ii) 按需展开 | `ondemand_dfs`（DFS+memo，前向闭包）、`dijkstra_forward`（h=0）、`astar`（可采纳 $h(S)=\lceil|G\setminus S|/\max_r\mathrm{popcount}(B_r)\rceil\cdot\min_r c_r$） | 返回最优值与访问/展开状态数 |
| (iii) 行为等价商 | `profile_classes` | 按 $(V_G(S))_{G\in\mathcal G}$ 向量分桶；同时验证 `bisim_exact`（商上 Bellman 值 == 原值，全状态） |
| (iii') 双模拟商 | `bisim_quotient`（划分精化，签名 = (旧类, 可执行规则的 (代价, 目标类) 排序多重集)）+ `quotient_values`（商上反向多源 Dijkstra = Bellman 解） | 规则匹配型 bisimulation；与 `quoted Bellman` 精确性验证 |
| (iv) 不可能性 | 精确子集目标族 / 超递增权重 / $k$ 随机目标 / ε-分桶 | 统计不同值或等价类数随 $n$ 趋势 |
| 投影 | `relevant_atoms` | 目标相关原子闭包，并全状态验证 $V_G(S)=V_G(S\cap R)$ |

输出文件（全部由程序写出）：`results-实验数据/q6_proto_output.txt`（stdout 全文）、`results-实验数据/q6_results.json`（结构化读数）、`results-实验数据/q6_scaling.tsv`（实验 1 表）、`results-实验数据/q6_impossibility.tsv`（实验 3 表）。随机种子：实验 2c 用 `seed=11,29,47`；实验 3c 用 `0xDEADBEEF ^ (n<<20)`；实验 4 用 `seed=3,7,13` 与 `seed ^ 0xA5A5A5A5`；规则生成 xorshift64。命令：
```bash
cd experiments/q6_proto && cargo build --release --offline \
  && ./target/release/q6_proto > results/q6_proto_output.txt
```

**实验 4 读数摘要**（$n=10$，|G|=2，规则数稀疏度的影响）：

| seed | 规则数 $m$ | 行为商 | 双模拟商 | 全状态 |
| --- | --- | --- | --- | --- |
| 3 | 10 / 14 / 24 | 47 / 47 / 37 | 512 / 1024 / 1024 | 1024 |
| 7 | 10 / 13 / 24 | 160 / 160 / 126 | 240 / 832 / 1024 | 1024 |
| 13 | 10 / 13 / 25 | 122 / 122 / 65 | 576 / 1024 / 1023 | 1024 |

读法：加规则让双模拟商更快饱和到全状态（更多不同代价/不同前置打破对称），行为商反而随规则增多而下降（更多捷径 → 值域碰撞增多）。

---

## 5. 与已有工作的关系（只用可查名词）

| 主题 | 名词 / 来源 | 与 Q6 的关系 |
| --- | --- | --- |
| 双模拟 / 行为等价 | Park 1981；Milner 1989；概率/加权双模拟 Larsen & Skou 1991 [待核实: 检索词 "Larsen Skou 1991 probabilistic bisimulation"] | 提供"结构可递推压缩"的精确版本 $\approx_{\mathcal G}$；命题 3.1/3.2 是其值保持特例 |
| 自动机最小化 | Myhill–Nerode；Hopcroft 1971；Paige & Tarjan 1987 | 在等价类可判定时多项式划分精化；我们原型的 `bisim_quotient` 即该范式的加权/代价版本。注意行为商 $\sim_{\mathcal G}$ 的类判定需先求值，不能套用 |
| 抽象解释 | Cousot & Cousot 1977 [待核实: 检索词 "Cousot Cousot 1977 abstract interpretation"] | 提供"抽象函数 $\alpha/\gamma$"框架；Q6 的 $\pi$ 可看作无误差要求的抽象映射（且无固定格结构） |
| 状态抽象（MDP） | Li, Walsh & Littman 2006 [待核实: 检索词 "Li Walsh Littman 2006 state abstraction MDP"]；Dean & Givan 1997 模型最小化 [待核实: 检索词 "Dean Givan 1997 model minimization Markov decision processes"] | 目标相关的值保持抽象；但已有工作通常固定目标（值函数 $V^*$）、且要求抽象是可回传的（$\alpha$-可回传等）；Q6 的核心差别是**目标族参数化 $\mathcal G$** 与 **$V_G$ 由规则内生** |
| 符号状态表示 | BDD（Bryant 1986）；OBDD 模型检验（Burch, Clarke, McMillan, Dill, Hwang 1992）[待核实: 检索词 "symbolic model checking BDD 1992"] | 是"压缩表示"真正成功的工程范式：用布尔函数的规范形代替 $2^n$ 状态枚举；Q6 的结构版应视 BDD/OBDD 为"允许的 $\mathcal Z$ 类"之一，并注意最坏指数（变量序） |
| 启发式搜索 | A*（Hart, Nilsson, Raphael 1968）；IDA*（Korf 1985）；模式数据库（Culberson & Schaeffer 1996）[待核实: 检索词 "Culberson Schaeffer 1996 pattern databases"] | 已体现在 P6 §7/§10 与本文实验 1：按需展开与启发式减少"求值"而非"表示规模" |
| 符号规划 / 因子化 MDP | Kautz & Selman 1992（planning as satisfiability）[待核实: 检索词 "Kautz Selman 1992 planning as satisfiability"]；Boutilier, Dearden, Goldszmidt 1995/2000 因子化 MDP [待核实: 检索词 "Boutilier Dearden Goldszmidt factored MDP 2000"] | 因子化表示（(d) 来源）与符号规划（真实系统上的约束编码）是一族"$\mathcal Z$ 的结构化选择" |
| 知识编译 / 加权模型计数 | Darwiche & Marquis 2002；d-DNNF（Darwiche 2001/2011）[待核实: 检索词 "knowledge compilation Darwiche Marquis 2002 d-DNNF"] | 把"离线编译成可在线查询的数据结构"形式化；是 Q6 中"查表 $\widehat V$ 的紧凑数据结构"概念的既有理论 |
| 复杂性下界 | ETH / SETH 文献中关于规划/状态空间搜索的指数下界 [待核实: 检索词 "SETH planning state space exponential lower bound"] | Q6 算法版（是否存在 $2^{o(n)}$ 精确算法）应有条件归约到这些假设；本文未做归约，仅列为后续工作 |
| 对称性破除 | 对称性归约 / 置换群轨道（Crawford et al. 1996 等）[待核实: 检索词 "symmetry breaking constraints Crawford 1996"] | (b) 来源的算法实现（置换群轨道划分） |

**与主文 §10.3 的关系**：主文已列状态抽象、双模拟、模型最小化、A*/IDA*、STRIPS/PDDL；本文补充了 BDD/符号模型检验、知识编译、加权双模拟、对称归约，并明确标出 [待核实] 的检索词，未虚构出处。诚实标注：以上名词为通行术语，**本文未逐一核对原文细节**，用于定位而非声称贡献。

---

## 6. 可检验小命题 Q6-P1 .. Q6-P5

| 编号 | 命题 | 状态 | 证伪条件 / 证据 |
| --- | --- | --- | --- |
| **Q6-P1** | 最粗精确压缩 = 值剖面商：对固定 $(\mathcal T,\mathcal G)$，任意精确压缩的核细于 $\sim_{\mathcal G}$，$c(\mathcal G)=|\mathrm{Im}\,\Phi_{\mathcal G}|$，且 $\pi^*=\Phi_{\mathcal G}$ 达到（命题 1.1） | **定义性观察**（由定义直接改写）+ 原型全状态验证 | 证伪：找到精确 $(\pi,\widehat V)$ 把两个 $\Phi_{\mathcal G}$ 不同的状态合并（若定义 1.3/1.4 无误则不可能）。检查：全部实验的规范实现，例 A 类数 $=2^b$ 精确吻合 |
| **Q6-P2** | 答案信息预算：$c(\mathcal G)\le\prod_G|\mathrm{Im}V_G|\le(nC_{\max}+2)^{|\mathcal G|}$；指数不可压缩必来自 E1/E2/E3 之一（命题 2.1/推论 2.2） | **已证**（计数论证）+ 读数：例 A $c=2^b$、例 B $c=2^n$、例 C 饱和 | 证伪：在整数有界代价单调系统中找到 $c(\mathcal G)>(nC_{\max}+2)^{|\mathcal G|}$ 的实例（与命题矛盾）；或找到 $|\mathcal G|=1$ 且 $C_{\max}=\mathrm{poly}$ 而 $c=\exp(\Omega(n))$ 的实例 |
| **Q6-P3** | 单调系统上 $V_G$ 反单调：$S\subseteq S'\Rightarrow V_G(S')\le V_G(S)$（命题 4.1）；故 parity 型交替值不能是单目标 $V_G$（推论 4.2） | **已证** | 证伪：单调规则系统上出现 $S\subset S'$ 且 $V_G(S')>V_G(S)$（需负代价或非单调规则才可能） |
| **Q6-P4** | 结构/行为商严格分离且可分指数级：存在规则族使行为商 $O(n)$ 类而双模拟商 $2^{n-o(n)}$ 类（随机规则系统 + 随机代价以高概率如此） | **论证 + 实验支持**（$n=10$：行为商 3–10 / 双模拟商 720–1020，实验 2c；4/4 随机系统呈巨额差距） | 证伪：在随机（$n$ 原子、$2n$ 规则、随机代价）系统族上，双模拟商类数/行为商类数 有 $O(n)$ 上界。待做：$n=12$–$14$ 的随机系统统计（`bisim_quotient` 为 $O(2^n\cdot m\cdot\mathrm{iter})$，$n=14$ 可行） |
| **Q6-P5** | 精确 vs 近似相变：例 B（单目标超递增权重）精确商 $=2^n$，但 ε-分桶商 $\le\lceil nC_{\max}/\varepsilon\rceil+2$；一般地，允许 ε 误差后 $c_\varepsilon(\mathcal G)\le\prod_G(\lceil nC_{\max}/\varepsilon\rceil+2)$ | **已证**（构造 + 分桶计数）+ 读数（$n=14,\varepsilon=2^{10}$：16384→16 类，最大误差 1023） | 证伪：存在实例使 ε-商仍指数大于 $\prod_G\lceil nC_{\max}/\varepsilon\rceil$（不可能，分桶本身就是 ε-商）；或 ε=2^{n-4} 时最大误差超过 ε（读数 1023≤1024 通过） |

**补充猜想（未列为正式命题，标注假设）**：
- **Q6-H1（因子化界）**：若规则-原子交互图树宽 $\le w$、代价可加、目标族局部（每个 $G$ 只涉至多 $b$ 个 bag），则存在 $\exp(O(w\log n))$ 规模的**结构可递推**表示。状态：假设（未形式化）。检验：$w=1$ 的链式系统上可直接构造；随机系统 $w=\Theta(n)$ 应退化为指数（与实验 4 一致）。证伪方向：低树宽但代价/目标耦合导致商仍需指数（如例 B 的独立原子系统树宽 0 而 $c=2^n$——说明该猜想**必须**对权重精度加有界条件，否则被例 B 直接反驳；这一点已在原型读数中暴露）。
- **Q6-H2（$k$ 目标饱和阈值）**：独立原子系统上 $k$ 个随机目标使值剖面数达到 $2^{n}$ 的阈值为 $k=\Theta(n/\log n)$（实验 3c：$n=10$ 时 $k\approx 15$ 饱和，与 $n$ 同阶）。假设/待做 $n=8,10,12,14$ 阈值曲线。

---

## 7. 对 Q6 重述的建议（重要产出）

原 Q6：

> 存在紧凑内生几何表示 $\mathcal Z$ 与 $\pi:\mathcal S\to\mathcal Z$，使对研究范围内目标族 $\mathcal G$ 有 $V_G(S)=\widehat V_G(\pi(S))$ 且 $|\mathcal Z|\ll|\mathcal S|$？

按本文分析，"存在性"太弱（命题 1 已给出平凡回答），"$|\mathcal Z|\ll|\mathcal S|$"又未限制 $\widehat V$ 的可计算性与 $\mathcal G$ 的大小，容易被例 A/B 用平凡反例击穿（$|\mathcal G|=2^n$ 或 $C_{\max}=2^n$ 时无压缩）。建议拆为三条：

- **Q6-info（定义性观察，可降为定义性命题）**：$c(\mathcal G)=|\mathrm{Im}\,\Phi_{\mathcal G}|\le\prod_G|\mathrm{Im}V_G|$；$|\mathcal G|=O(\log n)$ 且 $C_{\max}=\mathrm{poly}(n)$ 时存在多项式规模精确商（查表意义）。
- **Q6-struct（核心开放）**：对哪些规则类 $\mathcal T$ 与目标族类 $\mathcal G$（如 $|\mathcal G|=O(1)$、有界整数代价、交互图低树宽 $w$、或对称群轨道数小），存在**结构可递推**表示（$\ker\pi$ 目标兼容、$\widehat V$ 满足商上 Bellman 或因子化递推）且 $|\mathcal Z|=2^{o(n)}$？等价地：何时 $|\mathcal S/{\approx_{\mathcal G}}|$ 或某紧凑因子化表示的规模是亚指数的、且商可由多项式时间的划分精化/编译得到？
- **Q6-alg（算法版 + 近似版）**：(i) 是否存在 $2^{o(n)}$ 时间算法对所有 $(S,G)\in\mathcal Q$ 精确计算 $V_G(S)$（或给出与 ETH/SETH 型假设的条件下界）？(ii) 若允许误差 $\varepsilon$，$\varepsilon$-商 $c_\varepsilon$ 的界与构造是否可在 $2^{o(n)}$ 时间完成（例 B 显示精确→ε 可从 $2^n$ 类塌到 $O(nC_{\max}/\varepsilon)$ 类）？

**重述后 Q6 的状态**：Q6-info **定义性观察**（C-P6-13 由定义直接改写，C-P6-14 为计数界）；Q6-struct **开放**（C-P6-15 的部分分离结果已证/实验支持）；Q6-alg **开放**（近似下半已证，C-P6-17）。主文 Q6 行保留"假设/核心开放问题"，但应注明其信息论部分为定义性观察（非实质已解）。

---

## 8. 局限与未完成项

1. 原型仅覆盖**单调、确定、非负整数代价**规则（主文 §6.5 的限制同样适用）；带删除/否定/概率观测时 Bellman 退化为一般最短路/MDP，$\sim_{\mathcal G}$ 与 $\approx_{\mathcal G}$ 的定义与划分精化需重做。
2. 规模 $n\le16$（全状态 $2^n\le65536$）；实验 2c/4 只到 $n=10$（双模拟划分精化 $O(2^n m\cdot\text{iter})$ 可到 $n=14$，本次未跑全表），Q6-P4 的"$2^{n-o(n)}$ 类"只在小 $n$ 上验证（最高 1024/1024），属趋势而非渐近定理。
3. 树宽/因子化来源 (d) 未实测（仅理论条目与 Q6-H1 假设）；Q6-H1 已被例 B 部分反驳（需加权重有界条件），未完成修正版形式化。
4. 近似版只验证了 ε-分桶的一例（例 B $n=14$）；未比较相对误差/平均误差与最坏误差下的类数差异。
5. 与外部规划器/BDD 实现未做对照实验（无离线依赖可用，诚实标为未做）；[待核实] 文献出处未逐条核对原文。
6. 随机生成器的种子与规则数固定、样本量小（3–4 个种子），实验是**判据实验**非性能基准；耗时随机器缓存波动（同命令两次运行全 DP 时间可差 2–3×，见 §3 表与首轮输出）。

---

## 9. 附：与主文和 claims 的对应

| 本文内容 | 主文位置 | claims 编号 |
| --- | --- | --- |
| 命题 1.1（最粗精确压缩=值商） | §10.1 补充 | C-P6-13 |
| 命题 2.1/推论 2.2（答案信息预算） | §10.5 补充 | C-P6-14 |
| 命题 3.1/3.2/3.3（双模拟商 vs 行为商分离） | §10.3 补充，§10.2 命题 10.2 形式化替代 | C-P6-15 |
| 命题 4.1（反单调性） | §6/§10 补充 | C-P6-16 |
| §2 下界实例 + §2.3 ε-商 | §10.2 量化 | C-P6-17 |
| §7 Q6 重述建议 | §10.5 / §12.5 | C-P6-18 |
| 原型与读数 | §11 扩展 | C-P6-19 |
