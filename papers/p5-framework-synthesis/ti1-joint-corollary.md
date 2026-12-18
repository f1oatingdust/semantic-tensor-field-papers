# TI-1：联立的一个最小非平凡推论（不可约性定理的有限内核证明）

> **Rev.15 更正（2026-12-17，独立评审后）**：本文件原称 TI-1 为"不可约定理"、C-P5-05 标"已证（不可约定理）"。Rev.15 复核后撤回该定级：**TI-1 是作者自定义有限片段内的初等计数引理**，不是"四公理联立"的定理级证据。具体地：(i) 片段 A4 的条款（"$\rho=\bot\iff\mathrm{Reach}=\varnothing$"且"不得在仍可细分处停"）逐字就是 $\theta$ 的 (T0)+(T4)；(ii) 片段 A1 额外要求"单块起始"、片段 A2 只是记账约定 $\kappa_k=|\pi_k|$，二者都不是系列 A1/A2 的忠实形式化；(iii) A3 只约束 $w$ 而 $\theta$ 不含 $w$，故"A3 不承载"由构造决定；(iv) 证明只是 $\kappa_k\ge k+1$ 的计数，枚举 0 反例由定义同义保证。故"最小承载集恰为 {A1,A2,A4}"是该片段切法的产物，不能推出四条框架论题的独立性或联立新颖性。阅读下文时请把"定理/不可约"读作"片段内计数命题"，状态以 C-P5-05 的 Rev.15 记录为准（内核内定义性引理）。
>
> 定位：本文件是 P5 §6 的**增补专稿**（与 `papers/p6-intrinsic-geometry/q6-exploration.md` 同类的"探路稿"）。它回应外部评审的第一条要求——"为联立找到一个最小非平凡推论：明确展示一个命题，它无法从任何单条公理推出，必须同时使用至少两条或以上公理，并且在有限模型或构造性 setting 中被严格证明"。
>
> 结论先写在这里：在内核读法 **TI-1**（见 §1，是 A1/A2/A3/A4 的有限代数 fragment 而非全文形式化）中，命题 **θ**（§2）满足
> 1. **由 {A1, A2, A4} 蕴涵**（定理 TI-1，一般性证明，非枚举依赖；513k 结构穷举 0 反例作交叉验证）；
> 2. **不被 {A1, A2, A4} 的任何真子集蕴涵**，也不被任何不含这三者的公理子集蕴涵（定理 TI-1′，四个语义见证 W1–W4 + 穷举计数）；
> 3. 其上界**紧**（命题 TI-1″，构造性见证）；
> 4. **A3（度规层）不承载 θ**：θ 只依赖 (链, 成本, 预算, 报告) 分量，A3 只约束度规分量（引理 TI-1.0 可分性）——这是一个**诚实的负面结果**，它把"联立"的兑现位置定位在 {A1, A2, A4} 的计量层，并把"需要 A3 端承重的联立推论"明确留给 G2。
>
> 因而最小承载集大小 $=3>1$：θ 不是任何单条公理的推论，也不能由任何一对公理推出。这是 C-P5-03（"联立的新颖性大于各篇之和"）第一次被兑现为一个**可判定、可证伪、有反模型**的命题；但范围严格限于 TI-1 内核，不外推为 A1–A4 全文的定理。

---

## 1. 内核 TI-1 的定义

**定义 TI-1.1（结构）** 一个 TI-1 结构是六元组
$$M=(n,\;(\pi_0,\dots,\pi_m),\;\kappa,\;\beta,\;\rho,\;w),$$
其中

| 分量 | 含义 | 与公理的对应 |
| --- | --- | --- |
| $n\ge1$ | $|\Omega|$（有限论域） | 弱前提 FW（有限） |
| $(\pi_0,\dots,\pi_m)$ | $\Omega$ 的分割链，$\pi_{k+1}$ 细于 $\pi_k$ | A1 的精度层级 $\mathcal P=\{P_0\prec\cdots\prec P_m\}$ 的有限骨架 |
| $\kappa=(\kappa_0,\dots,\kappa_m)\in\mathbb N^{m+1}$ | 第 $k$ 层的记账成本 | A2 的"探针单元"计量；A4 的 $\Pi$ 记账单位 |
| $\beta\in\mathbb N\cup\{\infty\}$ | 硬预算 | A4 的 $B_{\text{step}}$ |
| $\rho\in\{\bot\}\cup\{0,\dots,m\}$ | 设备在预算 $\beta$ 下的报告层 | A2 的测量读数 + A4 的"无证据即 $\bot$" |
| $w$ | 顶层块上的权重矩阵（$\mathbb N\cup\{\infty\}$） | A3 的度规层（路径闭包，Q2） |

记 $|\pi_k|$ 为块数，$\mathcal S(P_k):=\{$ $\pi_k$ 的块并集族 $\}$，故 $|\mathcal S(P_k)|=2^{|\pi_k|}$；记
$$\mathrm{Reach}(\beta):=\{k\in\{0,\dots,m\}:\kappa_k\le\beta\}.$$

**定义 TI-1.2（四条公理的内核读法，fragment）**

- **A1（轴结晶／精度—结构单调）**：$\pi_0$ 为单块分割（最粗层无可发现结构），且 $\forall k<m$：$\pi_{k+1}$ 严格细于 $\pi_k$。
- **A2（测量内生化：探针单元即成本单位）**：$\forall k:\ \kappa_k=|\pi_k|=|V^{(k)}|$（探针切片数 $=$ 块数 $=$ 单位成本）。
- **A3（度规层）**：$w$ 的路径闭包 $d$ 在所有块对上有限（连通）且满足三角不等式。
- **A4（片段名；实为“报告—预算约定”，非系列 A4）**：$\beta<\infty$；$\rho\in\mathrm{Reach}(\beta)\cup\{\bot\}$；$\rho=\bot\iff\mathrm{Reach}(\beta)=\varnothing$；且 $\rho\ne\bot\Rightarrow$ 不存在 $k>\rho$ 使 $\kappa_k\le\beta$（**硬预算停机律**：不得在仍可细分时报停）。**Rev.15：此条逐字包含 $\theta$ 的 (T0) 与 (T4)，不是系列 A4（$\mathcal L_0$ 的 R1–R8、$\Pi$、NLR）的推论或片段。**

**范围声明（必须与结论一起引用）**：TI-1 是 A1–A4 的**有限代数 fragment**，不是全文形式化。它保留的是：A1 的"精度层级严格细化 $\Rightarrow$ 可发现结构严格扩容"；A2 的"探针切片与成本单位同一"（纯计数层，**不含**对易代数、事件流 $\dot H$、$\hbar_S$）；A3 的"路径闭包度量"（**不含**代价内生 $W=\mathcal F(T)$、高阶层、缓存）；A4 的"硬预算 + 诚实报告"（**不含** $\mathcal L_0$ 的 R1–R8、NLR）。凡超出上列四个保留项的断言，本文件一概不声称。
（附加的"暴露"是良性的：命题 TI-1 由 4 个保留项中的 3 个推出，说明**至少这三项**的联合是"联立"的承载处；"至少"是可判定地紧的，见定理 TI-1′。）

---

## 2. 命题 θ（TI-1 的主命题）

**命题 θ（预算—分辨率—完备性三元组）** 对结构 $M$：
- **(T0)** $\beta<\infty$；
- **(T1)** $\mathrm{Reach}(\beta)$ 是 $\{0,\dots,m\}$ 的**初始段**（$k\in\mathrm{Reach}\wedge k'<k\Rightarrow k'\in\mathrm{Reach}$）；
- **(T2)** $\mathrm{Reach}(\beta)\ne\varnothing\Rightarrow k^\ast:=\max\mathrm{Reach}(\beta)$ 存在且 $k^\ast\le\beta-1$；
- **(T3)** $\mathrm{Reach}(\beta)\ne\varnothing\Rightarrow|\mathcal S(P_{k^\ast})|=2^{\kappa_{k^\ast}}\le 2^{\beta}$；
- **(T4)** $\rho=\bot\iff\mathrm{Reach}(\beta)=\varnothing$，且 $\mathrm{Reach}(\beta)\ne\varnothing\Rightarrow\rho=\max\mathrm{Reach}(\beta)$（报告是可达层中最细者）。

θ 的读法：**在硬预算 $\beta$ 内，最多只能走到 $\beta-1$ 层精度、最多获得 $2^\beta$ 个可发现结构，且诚实的设备必须恰好报告最细的可达层。** 这条命题在语义上就是"更精细的精度同时意味着更大的可发现结构集合与更高的资源消耗"（G1 的直觉，见 §8）的**定量闭合形式**。

---

## 3. 定理 TI-1（{A1, A2, A4} 蕴涵 θ）

**引理 TI-1.1（成本下界）** 若 A1 且 A2，则 $\kappa_0=1$ 且 $\kappa_{k+1}\ge\kappa_k+1$，故 $\kappa_k\ge k+1$。

*证明*　由 A1，$\pi_0$ 单块 $\Rightarrow|\pi_0|=1$，由 A2 $\kappa_0=1$。由 A1，$\pi_{k+1}$ 严格细于 $\pi_k$：存在 $\pi_k$ 的某块被分成 $\ge2$ 个非空块，其余块数不变，故 $|\pi_{k+1}|\ge|\pi_k|+1$，由 A2 即得。归纳得 $\kappa_k\ge\kappa_0+k=k+1$。$\square$

**引理 TI-1.2（初始段）** 若 A1 且 A2，则 $\mathrm{Reach}(\beta)$ 是 $\{0,\dots,m\}$ 的初始段，且 $\mathrm{Reach}(\beta)=\varnothing\iff\beta<1$；当 $\beta\ge1$ 时 $k^\ast=\max\mathrm{Reach}(\beta)$ 存在且 $k^\ast\le\beta-1$。

*证明*　由引理 TI-1.1，$k\mapsto\kappa_k$ 严格递增。若 $k\in\mathrm{Reach}(\beta)$ 且 $k'<k$，则 $\kappa_{k'}\le\kappa_k-1<\kappa_k\le\beta$，故 $k'\in\mathrm{Reach}(\beta)$：初始段。$\beta<1$（即 $\beta=0$）时 $\kappa_0=1>\beta$，$\mathrm{Reach}=\varnothing$；$\beta\ge1$ 时 $0\in\mathrm{Reach}$ 非空。$k\in\mathrm{Reach}\Rightarrow\kappa_k\le\beta\Rightarrow k+1\le\kappa_k\le\beta\Rightarrow k\le\beta-1$；取 $k=k^\ast$ 得 $k^\ast\le\beta-1$，并且 $k^\ast$ 存在因为 $\mathrm{Reach}$ 是 $\{0,\dots,m\}$ 的非空子集。$\square$

**引理 TI-1.3（可发现结构上界）** 在引理 TI-1.2 的条件下，$\mathrm{Reach}(\beta)\ne\varnothing\Rightarrow|\mathcal S(P_{k^\ast})|=2^{\kappa_{k^\ast}}\le2^{\beta}$。

*证明*　$k^\ast\in\mathrm{Reach}(\beta)$ 给出 $\kappa_{k^\ast}\le\beta$；由定义 $|\mathcal S(P_{k^\ast})|=2^{|\pi_{k^\ast}|}=2^{\kappa_{k^\ast}}$（A2）。$\square$

**引理 TI-1.4（报告最细可达层）** 若 A1、A2、A4，则 (T0) 成立且 $\mathrm{Reach}(\beta)\ne\varnothing\Rightarrow\rho=k^\ast$。

*证明*　(T0) 即 A4 的 $\beta<\infty$。若 $\mathrm{Reach}(\beta)=\varnothing$，A4 给 $\rho=\bot$。若 $\mathrm{Reach}(\beta)\ne\varnothing$：A4 的 $\rho=\bot\iff\mathrm{Reach}=\varnothing$ 排除了 $\rho=\bot$，故 $\rho\in\mathrm{Reach}(\beta)$，即 $\rho\le k^\ast$。若 $\rho<k^\ast$，则 $k^\ast>\rho$ 且 $\kappa_{k^\ast}\le\beta$，与 A4 的硬预算停机律矛盾。故 $\rho=k^\ast$。$\square$

**计数引理 TI-1（原“定理 TI-1”；Rev.15 改称）** 若 $M$（内核读法）满足片段 A1、A2、A4，则 $M\models\theta$。其 (T0)(T4) 直接由片段 A4 的定义给出，(T1)–(T3) 由 $\kappa_k\ge k+1$ 的计数给出。

*证明*　(T0)(T4) 由引理 TI-1.4；(T1)(T2) 由引理 TI-1.2；(T3) 由引理 TI-1.3。$\square$

> 注（依赖结构）：引理 TI-1.1 只用 A1+A2；TI-1.2 只用 A1+A2；TI-1.4 需要 A4 的"不停在仍可细分处"。所以三条公理各自都出现在证明的某一步，没有任何一条是装饰。

---

## 4. 定理 TI-1′（不可约性：最小承载集恰为 {A1, A2, A4}）

**引理 TI-1.0（A3 可分性）** A3 是仅涉及分量 $w$ 的谓词；对每个 $n\ge1$ 与任意分割链，存在 $w$ 使 A3 成立（单位完全图，$w_{ij}=1\,(i\ne j),w_{ii}=0$），且当顶层块数 $\ge2$ 时存在 $w$ 使 A3 不成立（全 $\infty$ 权重，不连通）。

*证明*　$w$ 的单位完全图：路径闭包 $d_{ij}=1\,(i\ne j)$ 满足三角不等式且全对有限。全 $\infty$：$d_{ij}=\infty$，不连通。$\square$

*检查读数*：`ti1_output.txt` 的 `[A3]` 段对 $k=1,2,3,4$ 验证 `unit_complete: a3_holds=True`，对 $k=2,3$ 验证 `disconnected: a3_holds=False`。

**命题 TI-1′（片段内的“最小承载集”；Rev.15 改称）**
1. θ 由 $\{A1,A2,A4\}$ 蕴涵（定理 TI-1）；
2. 设 $S\subseteq\{A1,A2,A3,A4\}$ 且 $\{A1,A2,A4\}\not\subseteq S$，则 $S$ 不蕴涵 θ；
3. 特别地，θ 不由任何单条公理蕴涵，不由任何一对公理蕴涵；$\{A1,A2,A4\}$ 是 θ 的**最小**公理承载集，$|$载体$|=3$；A3 不承载 θ。

*证明*　由引理 TI-1.0 与 §5 的四个见证（W1–W4）：对每个 $i\in\{1,2,4\}$，存在满足其余两条（及 A3 可按 TI-1.0 配置）而 $\neg\theta$ 的结构。若 $\{A1,A2,A4\}\not\subseteq S$，取 $i\in\{A1,A2,A4\}\setminus S$，则该见证结构满足 $S$（见证里缺的那条正是 $i$，其余条目按 A3 可分性配置），而 $\neg\theta$。故 $S\not\models\theta$。第 3 条是第 2 条的特例。$\square$

> **Rev.15 读法**：此处的"最小承载集"是相对于 §1 自定义片段（含片段 A4 对报告行为的直接规定）而言的，不是四条框架论题的独立性或"联立"证据；见证 W1–W3 之所以能成为反模型，部分原因正是片段把 $\kappa=|\pi|$ 与硬预算报告写成了约定。

**§5 见证（语义可读，逐条只缺一条公理）**

| 见证 | 结构 $(n,\;\text{块数链},\;\kappa,\;\beta,\;\rho)$ | 满足 | 违反 | θ 失败于 |
| --- | --- | --- | --- | --- |
| **W1** | $(1,\;[1,1],\;(1,1),\;1,\;1)$ | A2, A4 | **A1**（链常值，不严格细化） | (T2)：$k^\ast=1>\beta-1=0$ |
| **W2** | $(2,\;[1,2],\;(5,1),\;3,\;1)$ | A1, A4 | **A2**（成本与块数脱钩、非单调） | (T1)：$1\in\mathrm{Reach}$ 但 $0\notin\mathrm{Reach}$，非初始段 |
| **W3** | $(2,\;[1,2],\;(1,2),\;1,\;1)$ | A1, A2 | **A4**（越界报道：$\rho=1\notin\mathrm{Reach}=\{0\}$） | (T4) |
| **W3′** | $(2,\;[1,2],\;(1,2),\;\infty,\;1)$ | A1, A2 | **A4**（无硬预算） | (T0) |
| **W4** | $(2,\;[1,2],\;(1,2),\;2,\;1)$，$w$ 不连通 | A1, A2, A4 | **A3** | θ **仍成立**（故 A3 不承载 θ） |

**穷举交叉验证**（`experiments/ti1_joint_kernel/ti1_check.py`，枚举盒 $(n,\max m,\kappa\text{ 上界},\beta\text{ 上界})=(1,3,3,3),(2,3,3,3),(3,3,3,3),(4,2,3,3)$）：
结构总数 $=513240$；满足 A1∧A2∧A4 者 $172$（A3 按 TI-1.0 可配置为真）；其中违反 θ 者 **$0$**。反模型计数（$>0$ 即该子集不蕴涵 θ）：仅 A1 $43226$、仅 A2 $3749$、仅 A3 $482513$、仅 A4 $62825$；$\{A1,A2\}$ $558$、$\{A1,A4\}$ $4970$、$\{A2,A4\}$ $149$。另：A1 模型上 $|\mathcal S(P_k)|$ 严格递增的违例数 $=0$；**随机压力**（$n\le8$ 随机严格细化链 3000 例，seed=20261216，$\kappa_k=|\pi_k|$、$\beta\in0..12$、$\rho=\max\mathrm{Reach}$）满足 A1∧A2∧A4 且违反 θ 者 $=0$。

---

## 6. 命题 TI-1″（紧性：上界可达）

**命题 TI-1″** 对任意 $\beta\ge1$，存在满足 A1、A2、A4 的结构使 $k^\ast=\beta-1$ 且 $|\mathcal S(P_{k^\ast})|=2^{\beta}$ 同时取等。

*证明（构造）*　取 $n=\beta$，$\pi_k$ 为"$\{0\},\dots,\{k-1\}$ 各自成块，其余 $\{k,\dots,\beta-1\}$ 为一块"（$k=0,\dots,\beta-1$）：$\pi_0$ 单块，每步严格细化一个块 $\Rightarrow$ A1；$|\pi_k|=k+1\Rightarrow$ A2 取 $\kappa_k=k+1$；取 $\beta$ 为预算、$\rho=\beta-1$：$\mathrm{Reach}=\{0,\dots,\beta-1\}$，$\rho$ 为最细可达层 $\Rightarrow$ A4。此时 $k^\ast=\beta-1$，$|\mathcal S(P_{\beta-1})|=2^{\beta}$。$\square$

*检查读数*（`[紧性]` 段）：$\beta=1,2,3,4$ 均 `k*==beta-1:True`、`|S|==2^beta:True`、`theta=True`。故 (T2)(T3) 的界不能改进。

---

## 7. 结论、范围、缺口

- **实际证明了什么（Rev.15 更正）**：在自定义片段 TI-1 中，$\theta$ 由片段 A1∧A2∧A4 推出，且其片段内最小承载集为 $\{A1,A2,A4\}$；证明是计数（$\kappa_k\ge k+1$），枚举 513240 结构、172 个三公理模型、0 反例可复现但属定义重言。**它不兑现**"四公理联立的新颖性"：片段 A4 把 $\theta$ 的 (T0)(T4) 写进前提、片段 A1/A2 非系列论题、A3 与 $\theta$ 无关。C-P5-05 由"已证（不可约定理）"改为"内核内定义性引理"，C-P5-03 退回假设（见 P5 §6.7）。
- **诚实的负面结果**：**A3 不承载 θ**（定理 TI-1′ 第 3 条 + 见证 W4）。这说明该推论是"计量层"的联立产物，几何代价层 $(W=\mathcal F(T))$、高阶层（Q3/Q4）与缓存（Q5）都没有参与。因此"联立"若要覆盖 A3，需要**另一条** 以 A3 端承重的命题（即 §6.3 的 G2：粗粒化判据的双重身份），这是下一轮的明确目标。
- **缺口**：(i) TI-1 只覆盖 A1–A4 的四个保留项，对易代数/事件流/$\mathcal L_0$/代价内生/高阶层不在内核内；(ii) 内核成本是计数型 $\kappa_k=|\pi_k|$；一般严格递增成本 $c_k=f(|\pi_k|)$ 下界改为 $k^\ast\le f^{-1}(\beta)-1$，证明相同（未在检查器内实现）；(iii) 概率核、连续极限、CRUD（非单调）标度未进入内核；(iv) 枚举盒有限（$n\le4$），一般性由 §3 的证明承担，枚举只作交叉验证。
- **可证伪条件**：若在 TI-1 内核内找出一个结构满足 A1∧A2∧A4 且 $\neg\theta$，或找出满足 $\{A1,A2,A4\}\setminus\{i\}$ 且 $\neg\theta$ 的结构使某个"必需性"失败（后者会 weakening 而非推翻，因为"必需"是存在性断言），定理 TI-1/TI-1′ 即被推翻。前一类反例的搜索已给 0 结果。

---

## 8. 与 G1（三重同一）的关系、以及不重复声称

- P5 §6.6 的 G1.2 已给出 $R(B)$ 为有限初始段且 $|R(B)|\le B$，其证明与本文引理 TI-1.2 同构。**本文不重复声称 G1 的新颖性**：G1 的贡献是"三链同索引"的定义层陈述；TI-1 的**增量**是：(a) 把依赖写清为 $\{A1,A2,A4\}$ 并以反模型证明不可约；(b) 补上 (T3) 的可发现结构双指数量上界 $|\mathcal S(P_{k^\ast})|\le2^\beta$ 及其紧性；(c) 补上 (T4) 的报告最优性（G1.2 只讲 $R(B)$ 的形状，未讲报告 $\rho$）；(d) 给出 A3 不承载的负面结论。
- 声称登记：**C-P5-05**（见 `COMMON/claims-ledger.md` 与 `papers/p5-framework-synthesis/claims.md`），Rev.15 状态 **内核内定义性计数引理（原“已证（不可约定理）”撤回）**，范围限自定义片段 TI-1；不升 C-P5-01/02/03，C-P5-03 已于 Rev.15 退回假设。
