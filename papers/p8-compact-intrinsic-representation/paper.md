# 紧凑内生几何表示：可递推压缩与不可压缩边界

# Compact Intrinsic Geometric Representations: Recursive Compression and Incompressibility Boundaries

系列论文 P8。本稿把 P6《从离散关系到内生几何》的 Q6 探路稿（`papers/p6-intrinsic-geometry/q6-exploration.md`、`experiments/q6-compression.md`、C-P6-13..19）升格为正式论文：给出规则系统—目标族—压缩—行为商/结构商的完整形式化，证明最粗精确压缩=值剖面商（信息论下界与可达、唯一到双射）、答案信息预算、结构商的值保持与商上 Bellman、**相异代价构造的指数分离**、**$k=3n$ 随机目标的饱和定理**、**$\varepsilon$-商的界与紧性**、**投影商的多项式可算性**与**最粗商构造的 NP-困难性**；并诚实标注 Q6-struct/Q6-alg 哪些部分已闭合、哪些仍开放；第二轮（Rev.2）进一步把 Q6-H1′ 的规模版否证/定死、把描述/编译版证成（定理 8.7），并给出 $\varepsilon$-商的精确最优值（命题 6.5′）与 SETH 条件下的指数下界（命题 8.10）。**第三轮（Rev.3）** 把 §8.3 的开放清单五项中的三项关闭（余 O2、O4 与 O5 的一般情形）：**O1 已闭合**——核向量联合界（定理 6.7）把饱和阈值的充分条件从 $k=3n$ 改进为 $k=\lceil9n/\log_2n\rceil+1$，与定理 3.2 的计数下界 $n/\log_2(n+1)$ 一起把阈值定到 $\Theta(n/\log n)$（推论 6.8），即 P6 的 Q6-H2 猜想在此族上成立；并证明失败概率有两区段（命题 6.9：以 $1-2^{-n}$ 饱和的阈值另为 $n+2\log_2n+\Theta(1)$）。**O3 已否定闭合**——命题 8.13：相对误差 $O(1/n)$ 的多项式时间商蕴含 $\mathrm P=\mathrm{NP}$，且"无关高代价规则"反例把树宽推到 $\Theta(n)$ 而不改 $c$，故树宽不是 $\varepsilon$-压缩的驱动参数。**O5 在受限类闭合**——命题 8.14：$|A_r|\le1$、$|B_r|=1$、单目标时 $c$ 有闭式 $|\{d(\bot)\}\cup\{\min(d(\bot),d(a))\}|$ 且 $O(n^2+|\mathcal R|)$ 可算。仍有内容的是 O2（$w$ 无界时的编译）、O4（双模拟载体在有界宽度下的指数下界）与 O5 的一般情形。所有数值见 `experiments/p8_proto/results-实验数据/` 与 `experiments/p8-results.md`；声称编号 C-P8-01..（`claims.md`）；文献核实见 `refs.md`。

**作者**：deepseek-v4.1-flash-1214、标星指月

## 摘要

本文研究 P6 的核心开放问题 Q6：给定单调规则系统 $\mathcal T=(\mathcal R,J)$ 与目标族 $\mathcal G$，是否存在紧凑表示 $\pi:\mathcal S_{\mathrm{st}}\to\mathcal Z$ 与 $\{\widehat V_G\}$ 使 $V_G=\widehat V_G\circ\pi$ 且 $|\mathcal Z|\ll|\mathcal S_{\mathrm{st}}|$。我们先把问题形式化为"压缩=等价关系的选择"，证明三件事：(i) **最粗精确压缩恒为值剖面商** $\Phi_{\mathcal G}(S)=(V_G(S))_{G\in\mathcal G}$，其类数 $c(\mathcal G)=|\operatorname{Im}\Phi_{\mathcal G}|$ 是任意精确压缩的下界且被达到，最小表示在同构意义下唯一；(ii) **答案信息预算** $c(\mathcal G)\le\prod_{G}|\operatorname{Im}V_G|\le(nC_{\max}+2)^{|\mathcal G|}$，故指数不可压缩必满足 $|\mathcal G|\cdot\log_2(nC_{\max})=\Omega(n)$：指数多目标、指数值域、二者折中三条通道穷尽；(iii) 信息论下界只约束**查表**类表示，不约束结构化描述（例 B 的 $c=2^n$ 却有 $O(n)$ 项的算术描述）。其次研究结构（双模拟）商：它值保持、商上 Bellman 良定义、划分精化可算，但**一般严格细于行为商**；我们用相异代价系统 $r_i=(\varnothing,\{x_i\},i)$ 证明分离可达指数级（最粗商 $n(n+1)/2+1$ 类，双模拟商 $2^n$ 类，而 $C_{\max}=n$、$|\mathcal G|=1$，不落在任何指数通道内），并证明"最粗商结构可递推 $\iff$ 行为等价=双模拟"。第三，给出三个不可压缩例（精确子集族 $2^b$；单目标超递增权重 $2^n$；$k$ 个随机目标在 $k=3n$ 时以概率 $\ge1-2^{-n}$ 饱和到 $2^n$，这证明了 P6 的 Q6-H2 猜想在独立单位代价族上的版本）与 $\varepsilon$-商塌缩（$n=14,\varepsilon=2^{10}$：$16384\to16$，最大绝对误差 $1023$），并证明例 B 上 $\varepsilon$-商的上界与下界只差常数因子（渐近 $\to2$）。第四，提出压缩的**三难**：规模最小、多项式时间可算、结构可递推，三者一般不可同时保证；我们分别给出三条失败路径的显式族：相异代价族（规模/结构冲突）、集合覆盖族（规模最小则构造 NP-困难，尽管类数只有 $O(n)$）、投影商（poly 可算且结构可递推，但规模可指数级次优）。最后重新定位 Q6-struct/Q6-alg：在有界权重、$O(1)$ 目标的情形规模已多项式，真正开放的是多项式时间编译与 $2^{o(n)}$ 精确算法；并显式回应"这只是自动机最小化/抽象解释的重述"。 **第二轮（Rev.2）的新增结果**：把 Q6-struct 的两个版本分别定死——规模版被一个反例击穿（路径族 $w=1$、$C_{\max}=1$、$d\le2$ 而 $c=2^n$，定理 8.3），一旦 $g=O(w)$ 则它又由定理 3.2 平凡成立（推论 8.4），即**规模版是命题而非猜想**；而**描述/编译版**由分层证书 $+$ 好树分解上的分桶消元证明为**定理**（定理 8.7：$w=O(1)$ 时 $V_G(\cdot)$ 可 poly 时间求值、$K_{\mathcal L}(V_G)=n^{O(w)}$ 且可 poly 时间编译，不需要规则度有界）。由此定理 7.3 的 NP-困难性被定位为**必靠无界树宽**（推论 8.8）；在 SETH（相应于 $|\mathcal R|$）与 Set Cover Conjecture（相应于 $|J|$）下分别得到 $2^{\Omega(|\mathcal R|)}$ 与 $2^{(1-o(1))|J|}$ 的条件下界（命题 8.10）；$\varepsilon$-商在例 B 上的最优类数被精确算出为 $\lceil 2^n/(2\varepsilon+1)\rceil$（命题 6.5′，分桶构造恰差因子 2）。**Rev.3 的新增结果**：O1 闭合（阈值 $\Theta(n/\log n)$ 已证，常数在 $[1,9]$ 内、数值 $\approx3.2$，定理 6.7/推论 6.8；两区段结构见命题 6.9）；O3 否定闭合（命题 8.13）；O5 在图型单目标类闭合（命题 8.14）。

**关键词**：紧凑表示；值剖面商；双模拟商；信息预算；不可压缩边界；$\varepsilon$-商；三难；知识状态 Bellman

**Keywords**: compact representation; value-profile quotient; bisimulation quotient; information budget; incompressibility boundary; epsilon-quotient; trilemma; knowledge-state Bellman equation

---

## 1. 问题、定位与贡献

### 1.1 P6 留下的三条线

P6 把"符号张量能否嵌入连续几何"改写成 Q6，并把它拆成三层（C-P6-18）：**Q6-info**（信息论层，已证：最粗精确压缩=值剖面商；答案信息预算）、**Q6-struct**（结构层，开放：受限规则类上"结构可递推"的亚指数表示）、**Q6-alg**（算法层，开放：$2^{o(n)}$ 精确算法或 $\varepsilon$-近似商）。

P6 的探路稿（`q6-exploration.md` [39]）留下了三个薄处，本篇逐一处理：

1. **形式化不闭合**。"压缩""结构可递推""商上 Bellman"在探路稿里是工作定义；"最粗"只说了下界与可达，没说唯一性；"结构商可递推"与"结构商可比行为商指数级粗"之间缺少一个把二者绑起来的命题。
2. **分离只有实验、没有构造**。P6 用随机系统在 $n=10$ 上读出"行为商 3–10 类、双模拟商 720–1020 类"，但渐近陈述标为"论证"。本文给出**可证**的显式族，并且该族落在最温和的参数区（$C_{\max}=n$、$|\mathcal G|=1$）。
3. **"存在性"与"可算性"混在一起**。P6 已指出 $\widehat V$ 是查表、$\pi^*$ 需求值（C-P6-13 备注），但没有把二者的分离做成定理，也没有指出一个关键事实：**类数下界只对查表表示成立**，对结构化描述（算术电路、决策图、因子化递推）可以差指数级（命题 3.5）。这一点直接决定了 Q6-struct 应该怎么问。

### 1.2 本文贡献

| 编号 | 内容 | 状态 | 位置 |
| --- | --- | --- | --- |
| C-P8-01 | 完整形式化：$\mathcal T=(\mathcal R,J)$、$\mathcal G$、$\{V_G\}$、$(\pi,\{\widehat V_G\})$、目标兼容双模拟 $\approx_{\mathcal G}$、结构可递推（S1–S3） | 定义层 | §2 |
| C-P8-02 | 定理：最粗精确压缩=值剖面商（下界+可达+**唯一到双射**）；$\ker\pi\subseteq{\sim_{\mathcal G}}$ | 已证 | §3.1（定理 3.1） |
| C-P8-03 | 定理：信息预算 $c\le\prod_G|\operatorname{Im}V_G|\le(nC_{\max}+2)^{|\mathcal G|}$；推论：$\log_2c\le|\mathcal G|\log_2(nC_{\max}+2)$，三通道 E1/E2/E3 穷尽 | 已证 | §3.2（定理 3.2、推论 3.3） |
| C-P8-04 | 命题：查表下界不约束结构化描述长度（例 B：$c=2^n$ 但描述 $O(n)$ 项） | 已证 | §3.3（命题 3.5） |
| C-P8-05 | 定理：双模拟商值保持、商上 Bellman 良定义且唯一；**最粗商结构可递推 $\iff$ 行为商=双模拟商**；$\approx\subseteq\sim$ | 已证 | §4（定理 4.1–4.4） |
| C-P8-06 | 定理（**相异代价指数分离**）：$r_i=(\varnothing,\{x_i\},i)$、$G=J$ 时 $c=n(n+1)/2+1$ 而 $|\mathcal S_{\mathrm{st}}/{\approx}|=2^n$ | 已证 + 读数 E1 | §5（定理 5.1） |
| C-P8-07 | 例 A（精确子集族 $2^b$）与例 B（超递增 $2^n$）：可证且逐项读数 | 已证 | §6.1–6.2 |
| C-P8-08 | 定理（**饱和**）：独立单位代价系统上 $k$ 个 iid 随机目标，$k=3n$ 时以概率 $\ge1-2^{-n}$ 达到 $c=2^n$（P6 的 Q6-H2 猜想在此族上被证成） | 已证 + 读数 E2 | §6.3（定理 6.3） |
| C-P8-09 | 定理（$\varepsilon$-商界与紧性）：上界 $\prod_G(\lceil nC_{\max}/\varepsilon\rceil+2)$；例 B 上任意 $\varepsilon$-精确压缩 $\ge\lceil(2^n-1)/(2\varepsilon+1)\rceil$ 类；读数 $n=14,\varepsilon=2^{10}$：$16384\to16$ | 已证 + 读数 E3 | §6.4（定理 6.5） |
| C-P8-10 | 三难框架：规模最小 / poly 可算 / 结构可递推，三条失败路径各有显式族 | 已证（组合既有定理） | §7.4（定理 7.6） |
| C-P8-11 | 定理：目标相关投影商 poly 可算、精确、结构可递推（在剪枝系统上），规模 $\le2^{|R(G)|}$ | 已证 + 读数 E4 | §7.1（定理 7.2） |
| C-P8-12 | 定理：单位代价 $A_r=\varnothing$ 族上判定 $V_J(\varnothing)\le k$ 是 NP-完全；故最粗压缩的显式构造 NP-困难（尽管类数 $\le n+2$）；命题：误差 $\varepsilon<1/n$ 的 poly 近似蕴含 $\mathrm P=\mathrm{NP}$ | 已证 + 读数 E6 | §7.2（定理 7.3、命题 7.5） |
| C-P8-13 | Q6-struct 重新定位（第三轮重订）：原版 Q6-H1 被例 B 与定理 5.1 双双击穿；加条件的 Q6-H1′ 分两版——规模版（已定：定理 8.3 否证 + 推论 8.4 平凡成立）与描述/编译版（已证：定理 8.7）。仍开放的是 $w$ 无界（O2）与精确 $c$ 的计算（O5；Rev.3 已在受限类闭合，命题 8.14） | 部分已证 / 部分开放 | §8.1（定理 8.3、8.7、推论 8.4、8.8）；§8.4（命题 8.14） |
| C-P8-14 | Q6-alg 状态：无界宽度下精确版 NP-困难（定理 7.3）且有 SETH/SCC 条件下界（命题 8.10）；$w=O(1)$ 时精确版 poly（定理 8.7）；$\varepsilon$ 版规模界紧（定理 6.5 + 命题 6.5′），有界宽度区可算；**Rev.3：近似商在无界宽度区被否定闭合**（命题 8.13） | 部分已证 / 部分开放 | §8.2、§8.4（命题 8.13） |
| C-P8-15 | 零依赖 Rust 原型 `p8_proto`（六实验，E1–E6）与可复现读数 | 已证（可复现运行） | §10、`experiments/p8-results.md` |
| C-P8-16 | **Q6-H1′ 规模版被击穿**：路径族 $w=1$、$C_{\max}=1$、$d\le2$ 而 $c=2^n$（定理 8.3）；而 $g=O(w)$ 时 $c\le\exp(O(w\log n))$ 已由定理 3.2 平凡成立且**不靠树宽**（推论 8.4）——故规模版为命题而非猜想 | 已证 | §8.1 定理 8.3、推论 8.4；E7 读数（$c=64,\dots,4096$） | 第二轮新增。仅剩 $\log C_{\max}$ 与 $g$ 的预算描述，无开放内容 |
| C-P8-17 | **分层证书引理**：$V_G(S)=\min\{\operatorname{cost}(x,y)\}$ 在局部证书类上（定义 8.5、引理 8.6） | 已证 | §8.1 | 第二轮新增。把 Bellman 递推改写为"局部约束 $+$ 整数等第"的存在性问题（两个方向均证） |
| C-P8-18 | **编译定理（Q6-H1′-D 成立）**：$w=O(1)$ 时 $V_G(\cdot)$ 可 poly 时间求值、$K_{\mathcal L}(V_G)=n^{O(w)}$、可 poly 时间编译（定理 8.7）；不需要 $d=O(1)$、不需要有界 $C_{\max}$ 的结构作用 | 已证（归约到 [33] 的分桶消元） | §8.1 定理 8.7；§8.2 | 第二轮新增。常数未优化；复杂度指数 $w+1$ |
| C-P8-19 | **Q6-alg 正面：有界宽度区 poly**（推论 8.8）：定理 7.3 的 NP-困难性必靠**无界树宽**；有界宽度区 (P1)+(P2) 可兼得（弱编译意义）；候选剖面的 $\le$-可实现性可 poly 判定（命题 8.9） | 已证 | §8.1 推论 8.8、命题 8.9 | 第二轮新增。**不**声称：精确的 $c(\mathcal G)$ 可 poly 计算（O5 开放）、弱编译等于枚举 $2^n$ 状态 |
| C-P8-20 | **条件下界加强**（命题 8.10）：SETH $\Rightarrow$ $2^{\varepsilon|\mathcal R|}$；Set Cover Conjecture $\Rightarrow$ $2^{(1-\varepsilon)|J|}$；均给出无条件下界的空白 | 已证（条件性；归约自 Hitting Set / Set Cover） | §8.1 命题 8.10 | 第二轮新增。第 2 条只依赖文献中明标为猜想的 SCC，不得当作定理读 |
| C-P8-21 | **$\varepsilon$-商最优类数**（命题 6.5′）：例 B 上 $c_\varepsilon^{\mathrm{opt}}=\lceil 2^n/(2\varepsilon+1)\rceil$，分桶构造恰差因子 2 | 已证 + E8 读数（5/5 行贪心 $=$ 下界） | §6.4；E8 | 第二轮新增。把定理 6.5(2) 的下界升级为精确值（并顺带给出更强的计数形式） |
| C-P8-22 | 原型第二轮扩展 `p8_proto` 的 E7/E8（低树宽/有界权重族扫描；$\varepsilon$-商最优 vs 分桶 vs 上下界）与可复现读数 | 已证（可复现运行） | §10、`experiments/p8-results.md` §7–§8 | 第二轮新增。E7 的梳形族双模拟商指数增长只作读数（O4 未证） |
| C-P8-23 | **O1 闭合（饱和阈值 $\Theta(n/\log n)$）**：引理 6.6（单核向量被杀伤概率 $\binom ta2^{-t}\le\binom t{\lfloor t/2\rfloor}2^{-t}\le\min\{1/2,t^{-1/2}\}$）；定理 6.7（核向量联合界 $U(n,k)$；$k\ge\lceil9n/\log_2n\rceil+1$ 且 $n\ge2^{16}$ 时 $\Pr[c=2^n]\ge1-2^{-n/5}$；计数下界 $k<n/\log_2(n+1)\Rightarrow c<2^n$）；推论 6.8（$k^*(n)=\Theta(n/\log n)$，常数 $\in[1,9]$）；命题 6.9（两区段：$1-2^{-n}$ 级阈值 $=n+2\log_2n+\Theta(1)$） | 已证 + 读数（E9a/E9b/E9d） | §6.5；E9 | 第三轮新增。**不**声称常数最优（下界只用计数；数值 $\approx3.2$）；只对独立单位代价族；未改定理 6.3 的陈述（只作加强） |
| C-P8-24 | **O3 否定闭合**（命题 8.13）：(a) 单位代价 $A_r=\varnothing$ 类上，若存在多项式时间可算、$|\mathcal Z|=\operatorname{poly}$ 的商满足 $|V_J(S)-\widehat V_J(\pi(S))|\le\delta(V_J(S)+1)$ 且 $\delta<1/(2(n+1))$，则 $\mathrm P=\mathrm{NP}$（同结论对代价同乘 $W$ 后仍成立）；(b) 构造 8.14（例 D）：把例 B 加上 $q=\lceil n/2\rceil$ 个原子与 $q$ 条高代价规则，$c=2^n$ 与值域 $[0,2^n-1]$ 完全不变而 $w\ge q-1$，故树宽不是 $\varepsilon$-压缩的驱动参数 | 已证（归约 + 构造） | §8.4 命题 8.13、例 D | 第三轮新增。增量小（把命题 7.5 的绝对误差 $<1$ 改写为相对 $\delta<1/(2(n+1))$），但正是 O3 所问的形式；绝对 $\varepsilon\ge1$ 的读法**未定**（标 `[缺口]`） |
| C-P8-25 | **O5 受限类闭合**（命题 8.14）：$|A_r|\le1$、$|B_r|=1$、单目标 $G=\{x_*\}$ 时 $V_G(S)=\min\{d(\bot),\min_{a\in S}d(a)\}$、$c=|\{d(\bot)\}\cup\{\min(d(\bot),d(a)):a\in J\}|\le n+1$、$O(n^2+|\mathcal R|)$ 可算（反向 Dijkstra）；$g\ge2$ 与 $|B_r|\ge2$ 仍开放 | 已证 + 读数（E9c 8/8 行；E7 的 dirpath 行） | §8.4 命题 8.14；E9c | 第三轮新增。闭式的新意只在“把 O5 的精确 $c$ 在该片段化成 Dijkstra”；单前置单效果片段本身是 [28][34] 的旧对象 |
| C-P8-26 | **原型第三轮扩展**（E9a–E9d）：$U(n,k)$ 精确求和下的两种阈值（$k_{\rm half}\log_2n/n\in[3.14,3.38]$；$k_{\exp}$ 与 $n+2\log_2n$ 差 $\le1$）；与 E2 实测饱和率同种子对照（18/18 界有效）；图型类闭式全状态对账（8/8）；引理 6.6 数值校验（true） | 已证（可复现运行） | §10、`experiments/p8-results.md` §9、`experiments/p8-e9-open-problems.md`、`experiments/p8_proto/results-实验数据/` | 第三轮新增。$n\le48$（E9a）/ $n\le12$（E9b、E9c）；$U$ 只是联合界，只检验有效性不检验紧性 |

### 1.3 与 P6 的关系

本文不修改 P6 的任何已证命题，也不修改 `COMMON/`（[36][37]）。相反，本文把 P6 的 C-P6-13/14/15/16/17/18 五条**重新证明并加强**：C-P6-13（最粗=值剖面商）增加唯一性（定理 3.1(iv)）；C-P6-14（信息预算）改写成 $\log$ 形式使"三通道"成为定量推论（推论 3.3）；C-P6-15（结构/行为分离）由"实验趋势"升级为定理 5.1；C-P6-17（$\varepsilon$ 相变）增加紧性下界（定理 6.5(b)）；C-P6-19（原型）由新原型复跑并扩展（$n\le14$、6 组实验）。

记号沿用 `COMMON/axioms.md` §0.3（$J,\mathcal S_{\mathrm{st}},G,r=(A_r,B_r,c_r),\mathcal A(S),V_G,\widehat V_G,\mathcal Z,\pi$），并按 §0.4 的撞名规范把状态空间写作 $\mathcal S_{\mathrm{st}}$（P6 的 $\mathcal S$），把目标族写作 $\mathcal G$。

---

## 2. 形式化

### 2.1 规则系统与值函数

**定义 2.1（规则系统）** 规则系统 $\mathcal T=(\mathcal R,J)$：$J=\{x_1,\dots,x_n\}$ 为有限原子集，$n=|J|$；$\mathcal R$ 为有限规则集，每条规则 $r=(A_r,B_r,c_r)$ 满足 $A_r\subseteq J$（前置）、$B_r\subseteq J$（新增差量）、$B_r\not\subseteq A_r$、$c_r\in\mathbb Z_{\ge1}$（整数正代价）。

**定义 2.2（状态与转移）** 状态空间 $\mathcal S_{\mathrm{st}}:=2^J$，状态为子集 $S\subseteq J$（已确立原子集，`axioms.md` §0.5 的规范读法）。$r$ 在 $S$ **可执行**当且仅当
$$r\in\mathcal A(S)\iff A_r\subseteq S\ \text{且}\ B_r\not\subseteq S,$$
执行结果 $S'=S\cup B_r$。称 $\mathcal T$ 为**单调系统**（累计只增不减）。因 $B_r\not\subseteq S$ 蕴含 $|S\cup B_r|\ge|S|+1$，任何执行序列长度 $\le n$，状态图无环。

**定义 2.3（目标族与值函数族）** 目标族 $\mathcal G\subseteq 2^J$ 非空、有限；对 $G\in\mathcal G$，值函数 $V_G:\mathcal S_{\mathrm{st}}\to\mathbb Z_{\ge0}\cup\{\infty\}$ 为
$$V_G(S)=0\ (G\subseteq S),\qquad V_G(S)=\min_{r\in\mathcal A(S)}\big[c_r+V_G(S\cup B_r)\big]\ (G\not\subseteq S),\tag{2.1}$$
$\min\varnothing=+\infty$。（2.1）按下标 $n-|S|$ 归纳有唯一解：它是"从 $S$ 出发抵达某个 $S_m\supseteq G$ 的执行序列的最小总代价"，不存在这样的序列时取 $+\infty$（P6 定理 6.2；这是 Bellman [6] 的方程在知识状态空间上的实例，单源形式见 Dijkstra [7]）。

**备注 2.4（正代价约定）** P6 允许 $c_r\ge0$；本文取 $c_r\ge1$，因为多处要用 $V_G(S)=0\iff G\subseteq S$（目标一致性条款）。若允许零代价，需把"目标饱和"替换为"值为零"，$\approx_{\mathcal G}$ 的条款 (E1) 相应改写，定理 3.1、3.2 不受影响，定理 4.4 需重述。P6 的两个原型（`p6_proto`、`q6_proto`）亦全部使用代价 $\ge1$。

### 2.2 压缩、行为等价与值剖面商

**定义 2.5（精确压缩 / 表示）** 给定 $(\mathcal T,\mathcal G)$，**精确压缩**是一对 $(\pi,\{\widehat V_G\}_{G\in\mathcal G})$：$\pi:\mathcal S_{\mathrm{st}}\twoheadrightarrow\mathcal Z$ 满射，$\widehat V_G:\mathcal Z\to\mathbb Z_{\ge0}\cup\{\infty\}$，使
$$V_G(S)=\widehat V_G(\pi(S))\qquad\forall S\in\mathcal S_{\mathrm{st}},\ \forall G\in\mathcal G.\tag{2.2}$$
称 $|\mathcal Z|$ 为**表规模**；$\pi$ 为压缩映射，$\ker\pi=\{(\pi(S),\pi(S')):\pi(S)=\pi(S')\}$ 为压缩等价。若 $\pi$ 只把 $\mathcal S_{\mathrm{st}}$ 谈到其像，可删去未用类，故设 $\pi$ 满射。

**定义 2.6（行为等价、值剖面）** 对 $G\in\mathcal G$ 与子族 $\mathcal G'\subseteq\mathcal G$：
$$S\sim_G S'\iff V_G(S)=V_G(S'),\qquad S\sim_{\mathcal G'}S'\iff\forall G\in\mathcal G'\ (V_G(S)=V_G(S')),$$
等价地 $\sim_{\mathcal G'}=\bigcap_{G\in\mathcal G'}\sim_G$。**值剖面映射** $\Phi_{\mathcal G'}:\mathcal S_{\mathrm{st}}\to(\mathbb Z_{\ge0}\cup\{\infty\})^{\mathcal G'}$，$\Phi_{\mathcal G'}(S)=(V_G(S))_{G\in\mathcal G'}$。则 $\ker\Phi_{\mathcal G'}={\sim_{\mathcal G'}}$，故 **行为商** $\mathcal S_{\mathrm{st}}/{\sim_{\mathcal G'}}$ 的类数为 $c(\mathcal G'):=|\operatorname{Im}\Phi_{\mathcal G'}|$。单目标时 $c(\{G\})=|\operatorname{Im}V_G|$ 是 $V_G$ 的不同取值个数。注意 $\mathcal G_1\subseteq\mathcal G_2\Rightarrow{\sim_{\mathcal G_1}}\supseteq{\sim_{\mathcal G_2}}$（目标族越大，商越细），故 $c$ 对 $\mathcal G'$ 单调不减。

### 2.3 结构等价与结构可递推

**定义 2.7（目标兼容双模拟）** 等价关系 $\approx$ 称**目标兼容**，若
- (E1) $S\approx S'\Rightarrow\forall G\in\mathcal G\ (G\subseteq S\iff G\subseteq S')$（目标一致）；
- (E2) $S\approx S'$ 时，对每个在 $S$ 可执行的 $r$ 存在在 $S'$ 可执行的 $r'$ 使 $c_{r'}=c_r$ 且 $S\cup B_r\approx S'\cup B_{r'}$，反之亦然。

记 $\approx_{\mathcal G}$ 为**最粗**（最大，按包含关系）目标兼容双模拟。有限状态集上它由划分精化唯一确定（§4.3）。

**定义 2.8（结构可递推）** 精确压缩 $(\pi,\{\widehat V_G\})$ 称**结构可递推**，若
- (S1) 目标一致：$G\subseteq S$ 在 $q=\pi(S)$ 的纤维上恒定，且 $\widehat V_G(q)=0\iff G\subseteq S$；
- (S2) 转移多重集良定义：记多重集 $\mathrm{Tr}_\pi(S):=\{(c_r,\pi(S\cup B_r)):r\in\mathcal A(S)\}$，则 $\pi(S)=\pi(S')\Rightarrow\mathrm{Tr}_\pi(S)=\mathrm{Tr}_\pi(S')$；
- (S3) 商上 Bellman：对非目标饱和的类 $q$，
$$\widehat V_G(q)=\min_{(c,q')\in\mathrm{Tr}_\pi(\text{任意代表})}\big[c+\widehat V_G(q')\big],\tag{2.3}$$
且 $\widehat V_G$ 是 (2.3) 的唯一解（正代价下唯一性见命题 4.2 的证明）。

"结构可递推"刻画的是 P6 §10 说的"商上能写 Bellman"：压缩不只要保留值，还要保留**可递推计算值的语法**。这与定义 2.5 的"精确"是两件事——精确只要求值对得上，递推要求机制对得上。

### 2.4 两种复杂度：表规模与描述长度

**定义 2.9（表示类与描述长度）** 设 $\mathcal L$ 是一类描述（查表、算术电路、决策图、树分解上的因子化程序…）与语义映射 $\llbracket\cdot\rrbracket:\mathcal L\to(\mathcal S_{\mathrm{st}}\to\mathbb Z_{\ge0}\cup\{\infty\})$。对 $f:\mathcal S_{\mathrm{st}}\to\mathbb Z_{\ge0}\cup\{\infty\}$ 定义 $K_{\mathcal L}(f):=\min\{|d|:\llbracket d\rrbracket=f\}$（$|d|$ 为编码位数）。

于是"压缩"有两把尺子：**表规模** $|\mathcal Z|$（定义 2.5，对应 $\mathcal L=$ 查表）与**描述长度** $K_{\mathcal L}$（对应结构化语言）。§3.3 将证明二者可以差指数级，这是理解 Q6-struct 的关键。

---

## 3. 最粗精确压缩与信息预算

### 3.1 最粗精确压缩 = 值剖面商

**定理 3.1（最粗精确压缩定理；Rev.15：第一同构定理式改写，属定义性观察/标准事实）** 固定 $(\mathcal T,\mathcal G)$。
1. 若 $(\pi,\{\widehat V_G\})$ 是精确压缩，则 $\ker\pi\subseteq{\sim_{\mathcal G}}$；即 $\pi(S)=\pi(S')\Rightarrow S\sim_{\mathcal G}S'$。
2. 存在映射 $h:\operatorname{Im}\Phi_{\mathcal G}\to\mathcal Z$ 使 $\pi=h\circ\Phi_{\mathcal G}$，故 $|\mathcal Z|\ge c(\mathcal G)$。
3. 取 $\mathcal Z^\ast=\operatorname{Im}\Phi_{\mathcal G}$、$\pi^\ast=\Phi_{\mathcal G}$、$\widehat V_G(z)=z_G$ 则 $(\pi^\ast,\{\widehat V_G\})$ 是精确压缩，$|\mathcal Z^\ast|=c(\mathcal G)$，即 $\pi^\ast$ 达到最小表规模，且 $\ker\pi^\ast={\sim_{\mathcal G}}$ 是所有精确压缩核中最粗的。
4. （唯一性）若 $(\pi,\{\widehat V_G\})$ 也达到 $|\mathcal Z|=c(\mathcal G)$，则存在双射 $\beta:\operatorname{Im}\Phi_{\mathcal G}\to\mathcal Z$ 使 $\pi=\beta\circ\Phi_{\mathcal G}$ 且 $\widehat V_G=V_G\circ\beta^{-1}$；即最小精确压缩在"换标号"意义下唯一。

*证明*。
1. 若 $\pi(S)=\pi(S')=z$，则对每个 $G\in\mathcal G$ 有 $V_G(S)=\widehat V_G(z)=V_G(S')$，按定义 2.6 得 $S\sim_{\mathcal G}S'$。
2. 由 1，$\pi$ 在 $\Phi_{\mathcal G}$ 的每个纤维上为常值，故 $h(\Phi_{\mathcal G}(S)):=\pi(S)$ 良定义；$\pi$ 满射给出 $|Z|\ge|\operatorname{Im}\Phi_{\mathcal G}|$。
3. $z=\Phi_{\mathcal G}(S)$ 的第 $G$ 坐标即 $V_G(S)$，故 $\widehat V_G(\pi^\ast(S))=V_G(S)$；由 2 的最小性得 $|\mathcal Z^\ast|=c(\mathcal G)$。
4. 由 2，$\pi=h\circ\Phi_{\mathcal G}$ 且 $h$ 满射；$|\operatorname{Im}\Phi_{\mathcal G}|=c(\mathcal G)=|\mathcal Z|=|\operatorname{Im}\pi|$ 迫使 $h$ 为单射，故为双射，$\beta:=h$。又 $V_G(S)=\widehat V_G(\pi(S))=\widehat V_G(\beta(\Phi_{\mathcal G}(S)))$ 与 $V_G(S)=\Phi_{\mathcal G}(S)_G$ 对每个 $z=\Phi_{\mathcal G}(S)$ 给出 $\widehat V_G(\beta(z))=z_G=V_G(\beta^{-1}(z))$。∎

**评注 3.1′（定理 3.1 的边界）** 三点必须同时说清，否则定理 3.1 会被误读为"Q6-info 平凡地解决了 Q6"：
- 它是**信息论**的：$\pi^\ast$ 要输出 $(V_G(S))_{G\in\mathcal G}$，这需要先求 $|\mathcal G|$ 个值函数；$\widehat V_G$ 是大小为 $c(\mathcal G)$ 的任意查表。
- 它**只对查表类表示**给出最小性；结构化描述可以小得多（命题 3.5）。
- 它**不告诉** $\pi^\ast$ 是否结构可递推（§4 定理 4.4 说明这等价于 $\sim_{\mathcal G}=\approx_{\mathcal G}$，一般假）。

与自动机最小化的关系是精确的类比：$\sim_{\mathcal G}$ 之于 $\Phi_{\mathcal G}$ 就是 Myhill–Nerode 等价之于语言辨识器，不同处在于这里的"语言"是目标族参数化的（"状态 $S$ 在 $G$ 下的最优代价"），因此还多出一个自由度——$\mathcal G$ 与值域的大小（§3.2、§6）。

### 3.2 答案信息预算

**定理 3.2（信息预算）** 若 $\mathcal T$ 为单调系统且所有代价为 $[1,C_{\max}]$ 内的整数，则
$$c(\mathcal G)\ \le\ \prod_{G\in\mathcal G}|\operatorname{Im}V_G|\ \le\ \min\Big\{|\mathcal S_{\mathrm{st}}|,\ \prod_{G\in\mathcal G}(nC_{\max}+2)\Big\}=(nC_{\max}+2)^{|\mathcal G|}\ \text{（若更小）}.\tag{3.1}$$

*证明*。第一不等号（Shannon [8]、Cover–Thomas [31] 的计数论证在此处的平凡形式）：$\Phi_{\mathcal G}$ 的像含于各坐标值域之笛卡尔积，故 $|\operatorname{Im}\Phi_{\mathcal G}|\le\prod_G|\operatorname{Im}V_G|$。第二：任一从 $S$ 到目标饱和状态的执行序列长度 $\le n$（定义 2.2），每步代价 $\le C_{\max}$，故有限值时 $V_G(S)\in\{0,1,\dots,nC_{\max}\}$，加 $+\infty$ 共至多 $nC_{\max}+2$ 个取值；于是 $|\operatorname{Im}V_G|\le nC_{\max}+2$。∎

**推论 3.3（三通道穷尽）**
1. $\log_2c(\mathcal G)\le|\mathcal G|\cdot\log_2(nC_{\max}+2)$。
2. $|\mathcal G|=O(1)$ 且 $C_{\max}=\operatorname{poly}(n)$ 时 $c(\mathcal G)=\operatorname{poly}(n)$（特别是 $|\mathcal G|=1$ 时 $c\le nC_{\max}+2$，线性）。
3. 若 $c(\mathcal G)\ge2^{\delta n}$，则
$$|\mathcal G|\cdot\log_2(nC_{\max}+2)\ \ge\ \delta n,\tag{3.2}$$
即指数不可压缩必然落在三条通道之一：**(E1)** 指数多目标 $|\mathcal G|=2^{\Omega(n)}$（例 A）；**(E2)** 指数值域，即权重编码长度 $\log_2C_{\max}=\Omega(n/|\mathcal G|)$（例 B，$|\mathcal G|=1$、$C_{\max}=2^{n-1}$）；**(E3)** 二者折中，$|\mathcal G|\cdot\log_2C_{\max}=\Omega(n)$（例 C，$|\mathcal G|=k=\Theta(n)$、$C_{\max}=1$）。
4. 若 $|\mathcal G|\le n/\log_2n$ 且 $C_{\max}=\operatorname{poly}(n)$，则 $c\le2^{O(\log^2n)}$：亚指数。

*证明*。由定理 3.2 取对数即得 1、3；$|\mathcal G|=1$ 时由 $|\operatorname{Im}V_G|\le nC_{\max}+2$ 得 2；4 代入 1 得 $(n/\log_2 n)\cdot O(\log_2 n)=O(\log_2^2n)$。∎

**评注 3.3′（Rev.15 更正）** 推论 3.3(3) 不是独立的“守恒律”，而是把计数上界 $\log_2 c\le|\mathcal G|\log_2(nC_{\max}+2)$ 改写成乘积条件（“三通道”只是参数区的分类）；原文“定量守恒律/升级”的表述已撤回。"目标个数 × 权重编码长度 $\ge$ 压缩后所需比特"。它同时说明：讨论"单目标是否必然可压缩"必须同时固定权重精度；讨论"权重有界是否必然可压缩"必须固定目标族大小。P6 §2.2 的"单目标必压缩到多项式"直觉在无界权重下是错的，这一点的严格形式正是 (E2)（例 B）。

**命题 3.4（单调反单调性）** 单调系统上 $S\subseteq S'\Rightarrow V_G(S')\le V_G(S)$（反单调）。

*证明*。取 $S$ 上的最优序列 $r_1,\dots,r_m$（长度 $\le n$）。在 $S'$ 上按同一顺序模拟并维护不变量 $T_t\supseteq S_t$ 与累计代价 $\le\sum_{i\le t}c_{r_i}$：若 $B_{r_t}\subseteq T_{t-1}$ 则跳过该步（代价不增，且 $S_t=S_{t-1}\cup B_{r_t}\subseteq T_{t-1}$）；否则执行 $r_t$（$A_{r_t}\subseteq S_{t-1}\subseteq T_{t-1}$ 保证可执行），$T_t=T_{t-1}\cup B_{r_t}\supseteq S_t$。终态 $T_m\supseteq S_m\supseteq G$，总代价不超 $V_G(S)$。∎（证明与 P6 的命题 4.1 同；此处重述以便自足。）

推论：单目标的 $V_G$ 是反单调集合函数，故 parity 型的交替取值不能成为单目标值函数（P6 的推论 4.2）；Q3 的 parity 障碍只能经多目标族或大值域进入压缩层，这正对应推论 3.3 的 (E1)/(E2)。

### 3.3 查表下界不约束结构化描述

**命题 3.5（两种复杂度可以差指数级）** 存在 $(\mathcal T,\mathcal G)$ 使 $c(\mathcal G)=2^n$，但 $V_G$ 有 $O(n)$ 项（$O(n^2)$ 位）的算术描述。

*证明*。取例 B：$r_i=(\varnothing,\{x_i\},2^{i-1})$，$i=1,\dots,n$，$G=J$。由定理 6.2，$V_J(S)=\sum_{i:x_i\notin S}2^{i-1}$；故
$$V_J(S)=(2^n-1)-\sum_{i=1}^{n}2^{i-1}\cdot\mathbf 1[x_i\in S],$$
这是 $n$ 个常数与 $n$ 个变量的加权和：算术电路规模 $O(n)$ 个算子、$O(n^2)$ 位编码（每个常数 $n$ 位）。∎

**评注 3.5′** 命题 3.5 说明 $\log_2c(\mathcal G)$ 只是**查表**表示的下界，不是结构化描述的下界：例 B 的最优查表要 $2^n$ 行，最短描述只要 $n$ 项。因此 Q6 的"$|\mathcal Z|\ll|\mathcal S_{\mathrm{st}}|$"若不加"允许什么描述类"，既可能被例 B 平凡击穿（查表意义下无压缩），又可能被例 B 平凡满足（算术描述意义下压缩 $2^n/O(n)$ 倍）。**本文的立场**：先按 P6 的口径给出查表类的精确答案（定理 3.1、3.2），再明确把"结构化描述"列为 Q6-struct 的开放内容（§8.1），而不是含糊地称 Q6 已解或未解。

---

## 4. 结构商：值保持、商上 Bellman 与可递推性

**定理 4.1（双模拟 $\Rightarrow$ 值一致）** 若 $\approx$ 目标兼容（定义 2.7），则 $\forall G\in\mathcal G$：$S\approx S'\Rightarrow V_G(S)=V_G(S')$。因此 $\approx_{\mathcal G}\subseteq{\sim_{\mathcal G}}$，且
$$c(\mathcal G)=|\mathcal S_{\mathrm{st}}/{\sim_{\mathcal G}}|\ \le\ |\mathcal S_{\mathrm{st}}/{\approx_{\mathcal G}}|.\tag{4.1}$$

*证明*。设 $S\approx S'$。先设 $V_G(S)<\infty$，取 $S$ 的最优序列 $r_1,\dots,r_m$。对 $t$ 归纳：由 (E2)，$S_{t-1}\approx S'_{t-1}$ 且 $r_t$ 在 $S_{t-1}$ 可执行，故存在 $r'_t$ 在 $S'_{t-1}$ 可执行、$c_{r'_t}=c_{r_t}$、$S'_t\approx S_t$。于是 $\sum_tc_{r'_t}=\sum_tc_{r_t}$，且由 (E1) 得 $S'_m\supseteq G$，故 $V_G(S')\le\sum_tc_{r_t}=V_G(S)$。交换 $S,S'$ 得反向不等式。若 $V_G(S)=\infty$ 而 $V_G(S')<\infty$，则对 $S'$ 的有限最优序列用同一匹配论证（方向反过来）得到 $S$ 上等代价的有限序列，与 $V_G(S)=\infty$ 矛盾；故两边同为有限或同为 $\infty$。∎

**命题 4.2（商上 Bellman 良定义与唯一性）** 设 $\approx=\approx_{\mathcal G}$。则
1. $\mathrm{Tr}_\approx(S):=\{(c_r,[S\cup B_r]_\approx):r\in\mathcal A(S)\}$ 与 $S$ 在类中的选择无关；
2. $\widehat V_G([S]_\approx):=V_G(S)$ 良定义（定理 4.1），满足 (S1)（由正代价与 (E1)）与商上方程 (2.3)；
3. (2.3) 在正代价下有唯一解。

*证明*。1：若 $S\approx S'$，定义 2.7(E2) 在两集合 $\mathcal A(S),\mathcal A(S')$ 之间给出保代价、保目标类的匹配（两个方向都给，故为多重集之间的双射），于是两个多重集相等。2：(2.3) 的每一项在 $S$ 上就是 Bellman 项 $c_r+V_G(S\cup B_r)$，取 min 即 (2.1)。3：设 $W,W'$ 都是 (2.3) 的解。先证 $W\ge\widehat V_G$：若某 $q$ 有 $W(q)<\widehat V_G(q)<\infty$，则由 (2.3) 取达到 min 的 $(c,q')$：$W(q)=c+W(q')<\widehat V_G(q)$，而 $\widehat V_G(q)\le c+\widehat V_G(q')$ 给出 $W(q')<\widehat V_G(q')$；沿此重复得 $W$ 严格下降序列，与 $W\ge0$ 且每次至少减 $1$ 矛盾。再证 $W\le\widehat V_G$：按 $\widehat V_G(q)$ 的值归纳，$\widehat V_G(q)=0$ 时 $W(q)=0$；$\widehat V_G(q)=k\ge1$ 时取达到 min 的 $(c,q')$（$\widehat V_G(q')=k-c<k$），由归纳 $W(q')=\widehat V_G(q')$，故 $W(q)\le c+W(q')=k$。∎

**命题 4.3（划分精化达到最粗）** 在有限 $\mathcal S_{\mathrm{st}}$ 上，$\approx_{\mathcal G}$ 等于下述迭代的不动点：$S\equiv_0S'\iff$（对所有 $G$，$G\subseteq S\iff G\subseteq S'$）；$\equiv_{k+1}$ 由 $(\equiv_k\text{-类},\ \{(c_r,[S\cup B_r]_{\equiv_k})\}_{r\in\mathcal A(S)})$ 的多重集签名相等定义。迭代至多 $|\mathcal S_{\mathrm{st}}|$ 轮终止，且 $O(|\mathcal S_{\mathrm{st}}|\cdot|\mathcal R|)$ 每轮，总 $O(|\mathcal S_{\mathrm{st}}|^2|\mathcal R|)$；用 Paige–Tarjan 型分裂精化可降至 $O(|\mathcal S_{\mathrm{st}}|\cdot|\mathcal R|\cdot\log|\mathcal S_{\mathrm{st}}|)$ [15]。

*证明*。这是有限状态上最大双模拟的标准不动点论证（Knaster–Tarski，签名迭代单调递增地加细且从所有目标兼容等价的共同上界出发）：$\equiv_k$ 单调加细、稳定点为后不动点，任何目标兼容等价 $\approx$ 都满足 $\approx\subseteq{\equiv_k}$（对 $k$ 归纳），故上界为 $\approx_{\mathcal G}$。∎

**定理 4.4（最粗商何时可递推）** 设 $(\pi^\ast,\{\widehat V_G\})$ 为定理 3.1 的最粗精确压缩。则
$$\pi^\ast\ \text{结构可递推}\iff{\sim_{\mathcal G}}={\approx_{\mathcal G}}\iff|\mathcal S_{\mathrm{st}}/{\sim_{\mathcal G}}|=|\mathcal S_{\mathrm{st}}/{\approx_{\mathcal G}}|.\tag{4.2}$$

*证明*。（$\Leftarrow$）若 $\sim_{\mathcal G}=\approx_{\mathcal G}$，则 $\pi^\ast$ 是双模拟商，由命题 4.2 结构可递推。（$\Rightarrow$）若 $\pi^\ast$ 结构可递推，则 (S2) 给出：$S\sim S'$ 时 $\mathrm{Tr}_{\pi^\ast}(S)=\mathrm{Tr}_{\pi^\ast}(S')$，即存在保代价、保 $\sim$-类的匹配；(S1) 给出目标一致。故 $\sim_{\mathcal G}$ 是目标兼容双模拟，由 $\approx_{\mathcal G}$ 的最粗性得 $\sim_{\mathcal G}\subseteq{\approx_{\mathcal G}}$，结合定理 4.1 得相等。∎

**评注 4.4′** 定理 4.4 是 P6 探路稿"二难"（$|\mathcal S/{\sim}|\le|\mathcal S/{\approx}|$）的**精确补丁**：它把"最粗与可递推能否兼得"化归为一个可检验的等式。§5 定理 5.1 给出该等式指数级失败的显式族；§6.3 给出另一极端：$c$ 饱和到 $2^n$ 时 $\sim_{\mathcal G}$ 与 $\approx_{\mathcal G}$ 都是恒等关系（等式成立但二者都零压缩）——这说明「等式成立」与「压缩存在」是两件事，必须分开提问。反之，只要 $\sim_{\mathcal G}=\approx_{\mathcal G}$（例如单群对称系统，P6 读数 $n+1$ 类对 $n+1$ 类），三者（规模、可递推）同时最优。

---

## 5. 指数分离：相异代价构造

**定理 5.1（指数分离，可证）** 设 $\mathcal T^{\mathrm{dist}}_n$：$J=\{x_1,\dots,x_n\}$，$r_i=(\varnothing,\{x_i\},i)$（$i=1,\dots,n$），$G=J$，$\mathcal G=\{J\}$。则
1. $V_J(S)=\sum_{i:x_i\notin S}i$；
2. $c(\{J\})=n(n+1)/2+1$；
3. $\approx_{\mathcal G}$ 是恒等关系，$|\mathcal S_{\mathrm{st}}/{\approx_{\mathcal G}}|=2^n$；
4. 分离比 $2^n/(n(n+1)/2+1)\to\infty$，且该族的 $C_{\max}=n$、$|\mathcal G|=1$、树宽 $w=0$（规则-原子交互超图无超边）。

*证明*。
1. 各原子独立：目的原子 $x_i$ 只能由 $r_i$ 产生（无规则的后件含多个原子），故到达 $J$ 必须对每个缺失的 $i$ 各执行一次 $r_i$，总代价 $\sum_{i\notin S}i$。
2. $c=|\{\sum_{i\in A}i:A\subseteq[n]\}|$。由 $\{1,\dots,n\}$ 的可表示和恰为全部整数 $[0,n(n+1)/2]$：对 $n$ 归纳，$n\ge2$ 时 $n\le n(n-1)/2+1$，故 $[0,n(n-1)/2]\cup[n,n(n+1)/2]=[0,n(n+1)/2]$。于是 $c=n(n+1)/2+1$。
3. 注意 $\mathcal A(S)=\{r_i:i\notin S\}$（$A_r=\varnothing$，$B_r=\{x_i\}\not\subseteq S$ 当且仅当 $x_i\notin S$）。若 $\approx$ 目标兼容且 $S\approx S'$，由 (E2) 两可执行规则集之间有多重集匹配，而代价 $i$ 两两相异，故可执行代价多重集相等：$\{i:i\notin S\}=\{i:i\notin S'\}$，于是 $S=S'$。故 $\approx\subseteq\mathrm{id}$，即 $\approx_{\mathcal G}=\mathrm{id}$，类数 $2^n$。
4. 由 2、3；$C_{\max}=n$ 由构造；$J$ 上规则只含单原子故交互超图无边，树宽 $0$。∎

**评注 5.1′** 三条评注：
- **不落在三通道内**。由推论 3.3，本族的 $|\mathcal G|=1$、$C_{\max}=n$、$c=n(n+1)/2+1$，与 $\log_2c=\Theta(\log n)$ 完全相容；它的指数差距（$2^n$ 类对 $O(n^2)$ 类）因此**不是**信息不足，而是"结构可递推"这个额外要求付出的代价。这正是 P6 说的"最粗与可算不可兼得"的定量形式。
- **与 $n$ 的标度**。分离比 $\approx2^{n+1}/n^2$：$n=12$ 时是 51.8×，$n=20$ 时是 $\approx10^4\times$，$n=40$ 时是 $\approx4\times10^9\times$。
- **为什么必须让代价相异**。若所有 $c_i=1$（对称情形），则 $V_J(S)=|J\setminus S|$，最粗商 $n+1$ 类，双模拟商也恰为 $n+1$ 类（P6 读数：$n=6,8,10,12$ 均为 $7,9,11,13$）。可见指数差距**由"代价的语法可分辨性"驱动**：代价两两相异使每个状态的可执行代价集唯一，而它们的"最优总代价"却大量碰撞（子集和）。这是自动机最小化类比里没有的一维：**数值代价既参与"语法区分"又参与"值碰撞"**。

**读数（E1，`experiments/p8_proto/results-实验数据/p8_output.txt`）**：$n=4,\dots,12$ 九行逐项吻合（$c=11,16,22,29,37,46,56,67,79=n(n+1)/2+1$；双模拟商 $=16,32,\dots,4096=2^n$；商上 Bellman 重建值与全状态 DP 逐状态相等）。详见 `experiments/p8-results.md` §1。

---

## 6. 不可压缩边界：三例与 $\varepsilon$-商塌缩

### 6.1 例 A：精确子集目标族

**定理 6.1（例 A）** 设 $r_i=(\varnothing,\{x_i\},1)$（$i\in J$，单位代价独立原子），$B\subseteq J$，$|B|=b$，$\mathcal G=2^B$（$B$ 的全体子集）。则 $c(\mathcal G)=2^b$。
更精确地：$V_A(S)=|A\setminus(S\cap B)|$（$A\subseteq B$），且单个原子目标给出 $V_{\{x\}}(S)=0\iff x\in S$。

*证明*。独立原子、单位代价：$V_A(S)=|A\setminus S|=|A\setminus(S\cap B)|$，故值剖面只依赖 $S\cap B$，于是 $c\le2^b$；反之 $\{x\}\in\mathcal G$ 的 $V_{\{x\}}$ 逐位读出 $S\cap B$ 的每一位，故不同 $S\cap B$ 的剖面不同，$c\ge2^b$。∎

**评注 6.1′** 该例**达到**信息预算的一种紧形式：$c=|\mathcal G|=2^b$（每个目标贡献一位答案）。它是 (E1) 通道的标准实现；P6 读数 $n=10$ 时 $b=2,4,6,8,10$ 给出 $c=4,16,64,256,1024$（`q6_impossibility.tsv`）。注意此类系统的双模拟商同样满指数（代价全为 1 但有 $b$ 位独立），故 $\approx=\sim$.

### 6.2 例 B：单目标 + 超递增权重

**定理 6.2（例 B）** 设 $r_i=(\varnothing,\{x_i\},2^{i-1})$，$G=J$，$\mathcal G=\{J\}$。则 $c(\{J\})=2^n$（压缩比 1）。

*证明*。$V_J(S)=\sum_{i\notin S}2^{i-1}$ 是缺失原子的二进制编码，由二进制表示唯一性，$S\mapsto V_J(S)$ 是单射，故 $|\operatorname{Im}V_J|=2^n$。∎

**评注 6.2′** （i）这是 (E2) 通道：单目标不能阻止指数多类，只要权重编码长度 $\Theta(n)$。（ii）由命题 3.5，$|\mathcal Z|=2^n$ 不等于计算难：单个值 $V_J(S)$ 可在 $O(n)$ 时间算出。故 Q6 的两个判据（表规模、计算时间）必须分开陈述——这正是三难（§7.4）的第一条。（iii）P6 读数：$n=4,\dots,16$ 全部 $c=2^n$（$16384\to16384$、$65536\to65536$ 等）。

### 6.3 例 C：随机目标在 $k=3n$ 时饱和（定理化 P6 的 Q6-H2；Rev.3 在 §6.5 加强到 $k=O(n/\log n)$）

**定理 6.3（饱和）** 设 $\mathcal T$ 为独立单位代价系统（$r_i=(\varnothing,\{x_i\},1)$），目标族 $\mathcal G=\{G_1,\dots,G_k\}$ 由 $k$ 个独立同分布的随机子集组成，每个原子以概率 $1/2$ 独立入目标。则对任意 $S\neq S'$，
$$\Pr\big[\forall j:\ V_{G_j}(S)=V_{G_j}(S')\big]\ \le\ 2^{-k}.\tag{6.1}$$
因此
$$\Pr\big[c(\mathcal G)=2^n\big]\ \ge\ 1-4^n2^{-k};\qquad \text{取 }k=3n\ \Rightarrow\ \Pr\ge\ 1-2^{-n}.\tag{6.2}$$

*证明*。$V_G(S)=|G\setminus S|=\sum_{i\in J}\mathbf 1[i\in G]\cdot\mathbf 1[i\notin S]$。对固定 $S\neq S'$，令 $D=S\triangle S'\ne\varnothing$，则
$$V_G(S)-V_G(S')=\sum_{i\in S'\setminus S}\mathbf 1[i\in G]-\sum_{i\in S\setminus S'}\mathbf 1[i\in G].$$
右边是 $|D|$ 个独立随机变量之和，每个取值 $\{0,+1\}$ 或 $\{0,-1\}$，最大点概率为 $1/2$。**引理**：若 $X,Y$ 独立且 $\max_x\Pr[X=x]\le p$、$\max_y\Pr[Y=y]\le p$，则 $\max_s\Pr[X+Y=s]\le p$（因为 $\Pr[X+Y=s]=\sum_x\Pr[X=x]\Pr[Y=s-x]\le p\sum_x\Pr[X=x]=p$）。归纳得：该和的最大点概率 $\le1/2$，特别地 $\Pr[V_G(S)=V_G(S')]\le1/2$。$k$ 个目标独立给出 $\le2^{-k}$，即 (6.1)。最后对 $\le\binom{2^n}{2}<4^n$ 个无序对取 union bound 得 (6.2)。∎

**评注 6.3′** （i）定理 6.3 把 P6 的 Q6-H2 猜想（"独立原子系统上 $k$ 个随机目标的饱和阈值为 $k=\Theta(n/\log n)$"）**在独立单位代价族上确证为 $k\le3n$ 的上界**，且界是显式的；$k=1$ 时由定理 3.2 有 $c\le n+1$。（ii）"阈值 $\Theta(n)$"的**下界**（即 $k=o(n/\log n)$ 时是否必然 $c=o(2^n)$）本文未证：由 (6.1) 的 union bound 只能给出 $k\gtrsim2n$ 的充分条件。这是一个明确的开放小问题（§8.3）。另需诚实指出：P6 的 Q6-H2 猜想的阈值形式是 $\Theta(n/\log n)$，而本文的 $k\le3n$ 上界与读数（阈值约在 $n$ 量级：$n=10$ 时 $0.87$、$n=12$ 时 $0.90$）并不支持 $n/\log n$ 的形式——但这两点都不构成对猜想的否证（上界与阈值形式相容）。**（Rev.3 修正：本条的猜测已被推翻——阈值确为 $\Theta(n/\log n)$，证明见 §6.5 定理 6.7 / 推论 6.8；旧的 $k=3n$ 界仍成立，只是不必要地大。）**（iii）与例 B 的对照：例 C 用**目标个数**换指数值域，例 B 用**权重精度**换，二者都被式 (3.2) 的同一乘积律约束。（iv）读数（E2）：$n=8,10,12$，每组 30 次试验，$k=3n$ 时 90/90 饱和；$k=n$ 时 0.63/0.87/0.90；$k=1$ 时均值 $5.0/6.0/6.9\le n+1$。详见 `experiments/p8-results.md` §2。

### 6.4 $\varepsilon$-商：上界与紧性

**定义 6.4（$\varepsilon$-精确压缩）** $(\pi,\{\widehat V_G\})$ 称 $\varepsilon$-精确，若 $|V_G(S)-\widehat V_G(\pi(S))|\le\varepsilon$ 对所有 $S,G$ 成立。

**定理 6.5（$\varepsilon$-商的界与紧性）**
1. （上界）取 $\pi_\varepsilon(S)=(\lfloor V_G(S)/\varepsilon\rfloor)_{G\in\mathcal G}$、$\widehat V_G(q)=\varepsilon q_G$，则 $(\pi_\varepsilon,\{\widehat V_G\})$ 是 $\varepsilon$-精确压缩，且
$$|\mathcal Z_\varepsilon|\ \le\ \prod_{G\in\mathcal G}\Big(\Big\lceil\frac{nC_{\max}}{\varepsilon}\Big\rceil+2\Big).\tag{6.3}$$
（Rev.15 更正：原写 $+1$ 漏计 $+\infty$ 或端点桶；统一为 $+2$，即 $0,1,\dots,\lceil nC_{\max}/\varepsilon\rceil$ 与 $+\infty$ 单列或其余数桶。）
2. （紧性）在例 B 上，任一 $\varepsilon$-精确压缩满足
$$|\mathcal Z|\ \ge\ \Big\lceil\frac{2^n-1}{2\varepsilon+1}\Big\rceil.\tag{6.4}$$
故例 B 的 $\varepsilon$-商类数为 $\Theta(2^n/\varepsilon)$：当 $2^n/\varepsilon\to\infty$ 时 (6.3) 与 (6.4) 之比 $\to2$（只差常数因子）；精确（$\varepsilon=0$）与近似之间的塌缩是**尖锐**的。

*证明*。1：$\varepsilon q_G\le V_G(S)<\varepsilon q_G+\varepsilon$，故误差 $<\varepsilon$；桶数 $\le\lceil V_{\max}/\varepsilon\rceil+2\le\lceil nC_{\max}/\varepsilon\rceil+2$（含 $V=+\infty$ 单列/端点）。2：（以下取整数 $\varepsilon\ge1$）若 $\pi(S)=\pi(S')$，则 $|V(S)-V(S')|\le|V(S)-\widehat V(\pi(S))|+|\widehat V(\pi(S))-\widehat V(\pi(S'))|+|V(S')-\widehat V(\pi(S'))|\le2\varepsilon$。于是每个类的取值落在长度 $2\varepsilon$ 的窗口内，可容纳至多 $2\varepsilon+1$ 个整数；例 B 的值域是全部 $[0,2^n-1]$（定理 6.2），故类数 $\ge\lceil(2^n-1)/(2\varepsilon+1)\rceil$。∎

**读数（E3）**：$n=14$：$\varepsilon=2^6,2^8,2^{10},2^{12}$ 给 $256,64,16,4$ 类，下界 $127,32,8,2$，上界 $1794,450,114,30$，最大绝对误差 $63,255,1023,4095$；$n=16,\varepsilon=2^{10}$ 给 64 类（误差 1023）。特别是 $n=14,\varepsilon=2^{10}$：**$16384\to16$ 类（1024× 压缩），最大绝对误差 1023 $\le\varepsilon$**，与 `q6_proto` 的读数逐位一致（[40]；新原型复现探路稿读数）。下界与实测差 ≤2 倍，验证了紧性。

**评注 6.5′** （i）$\varepsilon$-商把"不可压缩"的锋利程度完全系于误差度量：$\varepsilon=2^{n-4}$ 时例 B 的类数降到 $\le16$。（ii）$\varepsilon$-精确压缩的构造（$\pi_\varepsilon$）仍需先求得 $V_G$；因此定理 6.5 是**规模**结论而非**算法**结论（§8.2 会说明在单位代价族上连 $(1+\varepsilon)$-近似都难）。（iii）$(\pi_\varepsilon,\widehat V)$ 是抽象解释意义下的"有误差界的抽象"（§9.2 讨论）。

**命题 6.5′（例 B 上 $\varepsilon$-商的最优类数；Rev.15：限整数 $\varepsilon\ge1$）** 在例 B（定理 6.2）上、整数 $\varepsilon\ge1$ 时，最小 $\varepsilon$-精确压缩的类数恰为
$$c_\varepsilon^{\mathrm{opt}}=\Big\lceil\frac{2^n}{\lfloor 2\varepsilon\rfloor+1}\Big\rceil,\tag{6.5}$$
（整数 $\varepsilon$ 时 $\lfloor2\varepsilon\rfloor+1=2\varepsilon+1$；对非整数 $\varepsilon$ 窗口最多容纳 $\lfloor2\varepsilon\rfloor+1$ 个整数，原式 $2\varepsilon+1$ 会偏小，Rev.15 已更正。）
而分桶构造 (6.3) 给出 $\lceil 2^n/\varepsilon\rceil$ 类（$\varepsilon\mid2^n$ 时恰为 $2^n/\varepsilon$），故分桶在例 B 上最多差常数因子 $2$。

*证明*。**下界**：定理 6.5(2) 的论证用"值个数"读得更强——例 B 的 $V_J$ 取遍 $[0,2^n-1]$ 共 $2^n$ 个值，同一类中任意两个值之差 $\le2\varepsilon$（否则取 $\widehat V$ 的两端误差之和必超过 $2\varepsilon$，与各自 $\le\varepsilon$ 矛盾），故一类至多容纳 $2\varepsilon+1$ 个整数值，类数 $\ge\lceil2^n/(2\varepsilon+1)\rceil$。（注：定理 6.5(2) 的 (6.4) 写 $\lceil(2^n-1)/(2\varepsilon+1)\rceil$，是同一论证的稍弱形式，两者渐近相同。）**上界**：值集是连续整数区间 $[0,2^n-1]$；把 $V$ 的值域从 $0$ 起贪心地切成连续窗口，每个窗口含 $2\varepsilon+1$ 个值（值跨度 $2\varepsilon$），窗口数恰为 $\lceil2^n/(2\varepsilon+1)\rceil$；在一维，区间覆盖的贪心（每次取最小的未覆盖值，窗口右端取 $v+2\varepsilon$）是最优的。每类取 $\widehat V:=\min$ 值 $+\varepsilon$（$\le\max$ 值），则该类内误差 $\le\varepsilon$。故 (6.5) 可达。∎

**评注 6.5″（$\varepsilon$ 与构造复杂度的权衡）** （i）由命题 6.5′，例 B 上最优 $\varepsilon$-商是**稠密值域**的最优一维覆盖，类数 $\Theta(2^n/\varepsilon)$；分桶构造简单（无需排序）但浪费因子 $2$（E8 读数：5/5 行贪心 $=$ 下界，分桶恰 $=2\times$ 最优）。（ii）**构造复杂度**：贪心与分桶都要求把 $V$ 的像枚举出来（分桶只需逐状态代入，贪心还需对值排序），故二者的时间都至少是求值 $V$ 的时间；在一般族上这是 NP-困难（定理 7.3），在 $w=O(1)$ 族上是 poly（定理 8.7）。因此"$\varepsilon$ 越小越好"并不改变可算性，只改变类数；真正改变可算性的是 §8 的树宽参数。（iii）$\varepsilon$ 与类数的权衡是**双曲线**的：$\varepsilon\mapsto\lceil2^n/(2\varepsilon+1)\rceil$，弹性 $\partial\log c_\varepsilon/\partial\log\varepsilon\approx-1$；与定理 3.3 的信息预算 $-\partial\log c/\partial\log C_{\max}\le|\mathcal G|$ 不同，近似这一维的收益是**无界**的（$\varepsilon$ 增大到 $2^n$ 时类数降到 1）。

### 6.5 O1：饱和阈值的精确量级 $\Theta(n/\log n)$（Rev.3）

定理 6.3 用**状态对**的联合界给出 $k=3n$ 充分，且其证明的瓶颈是"交换一对原子"的 $\Theta(2^nn^2)$ 个状态对（每对的碰撞概率为 $2^{-k}$）。本节把联合界的作用对象从状态对换成**核向量**（$A^\top x=0$，$x\in\{-1,0,1\}^n\setminus\{0\}$ 只有 $3^n-1$ 个，而一个核向量同时解释 $2^{\Omega(n)}$ 个碰撞对），并利用单个核向量被杀伤概率随支撑大小按 $t^{-1/2}$ 衰减；两个变化合起来把偏差从 $\Theta(n)$ 降到 $\Theta(n/\log n)$。

**引理 6.6（单个核向量的被杀伤概率）** 设 $b\in\{0,1\}^J$ 均匀随机，$x\in\{-1,0,1\}^J\setminus\{0\}$，$t=|\operatorname{supp}x|\ge1$，$a=|\{i:x_i=+1\}|$。则
$$\Pr_b\Big[\sum_{i\in J}x_ib_i=0\Big]=\binom ta2^{-t}\le\binom t{\lfloor t/2\rfloor}2^{-t}\le\min\Big\{\frac12,\frac1{\sqrt t}\Big\}.\tag{6.6}$$

*证明*。$\sum_ix_ib_i=\#\{i:x_i=+1,b_i=1\}-\#\{i:x_i=-1,b_i=1\}$，故为 $0$ 当且仅当两边计数相等；由 Vandermonde，$\sum_j\binom aj\binom{t-a}{j}=\binom ta$。单调性给 $\binom ta\le\binom t{\lfloor t/2\rfloor}$。最后 $\binom t{\lfloor t/2\rfloor}\le 2^t/\sqrt t$ 对 $t$ 归纳：$t=2m\to2m+1$ 用 $\binom{2m+1}m=\binom{2m}m\frac{2m+1}{m+1}$ 与 $(2m+1)^3\le(2m+2)^2(2m)$；$t=2m+1\to2m+2$ 用 $\binom{2m+2}{m+1}=2\binom{2m+1}m$；基点 $t=1$。而 $\binom t{\lfloor t/2\rfloor}2^{-t}\le1/2$ 对 $t\ge1$ 直接可验（$t=1$ 取等）。∎

**定理 6.7（核向量联合界；饱和度阈值的上界）——Rev.15：证明有误，已撤回“已证”，标未证/待修** 设 $\mathcal T^{\mathrm{ind}}_n$ 为独立单位代价系统（$r_i=(\varnothing,\{x_i\},1)$），$\mathcal G=\{G_1,\dots,G_k\}$ 为 $k$ 个 iid 均匀随机目标（每原子以 $1/2$ 独立入目标），$A\in\{0,1\}^{n\times k}$ 为关联矩阵 $A_{ij}=\mathbf 1[x_i\in G_j]$。则
1. $\Phi_{\mathcal G}$ 非单射 $\iff\exists x\in\{-1,0,1\}^n\setminus\{0\}$ 使 $A^\top x=0$；
2. （联合界）记
$$U(n,k):=\sum_{t=1}^{n}\binom nt\sum_{a=0}^{t}\binom ta\Big(\binom ta2^{-t}\Big)^k,\tag{6.7}$$
则 $\Pr[c(\mathcal G)<2^n]\le U(n,k)\le\sum_{t=1}^{n}\binom nt2^t\max(t,4)^{-(k+1)/2}$；
3. 若 $n\ge2^{16}$ 且 $k\ge\lceil9n/\log_2n\rceil+1$，则 $\Pr[c(\mathcal G)=2^n]\ge1-2^{-n/5}$；
4. （确定性下界）若 $k<n/\log_2(n+1)$ 则 $c(\mathcal G)<2^n$ 恒成立。

*Rev.15 撤回说明*：原证明第 2 段的第二式在 $t=2,k=1$ 时为 $1.5\le1.0$（假），第 3 段的 $\le2^{-8n}$、$\le2^{-n}$ 估计也不成立（$n=2^{16}$ 时指数约 $-32512$），引理 6.6 的中心二项式归纳有缺口。故定理 6.7(3) 与推论 6.8 暂不作为已证结论（“O1 闭合”撤回）；定理 6.3 的 $k=3n$ 饱和界不受影响。E9 的数值是对 $U(n,k)$ 的有限计算/公式自检，不能替代定理 6.7 的证明，也不能验证 $n\ge2^{16}$ 区。

*原证明（保留供核对，勿引用）*。1：$V_{G_j}(S)=|G_j\setminus S|$（独立单位代价的计数式），故 $\Phi_{\mathcal G}(S)$ 与 $(|G_j\cap S|)_j=A^\top\mathbf 1_S$ 互相决定；于是 $\Phi_{\mathcal G}(S)=\Phi_{\mathcal G}(S')\iff A^\top(\mathbf 1_S-\mathbf 1_{S'})=0$，而 $x=\mathbf 1_{S\setminus S'}-\mathbf 1_{S'\setminus S}$ 跑遍 $\{-1,0,1\}^n\setminus\{0\}$。
2：因 $k$ 行独立，$\Pr[A^\top x=0]$ 等于 $k$ 行都杀 $x$ 的概率 $=\big(\binom ta2^{-t}\big)^k$（引理 6.6）；按 $(t,a)$ 分组并对 $3^n-1$ 个核向量取联合界得第一式。第二式：$\sum_a\binom ta\big(\binom ta2^{-t}\big)^k\le\binom t{\lfloor t/2\rfloor}^{k+1}2^{-tk}\le2^t\max(t,4)^{-(k+1)/2}$（用引理 6.6 的两条界）。
3：令 $k+1\ge9n/\log_2n$，对第二式的每项分三段：① $t\le4$：$\le(2n)^4\cdot2^4\cdot2^{-(k+1)}\le2^{-8n}$；② $5\le t\le\sqrt n$：$\binom nt2^t\le n^{\sqrt n}2^{\sqrt n}=2^{\sqrt n(\log_2n+1)}$ 且 $\max(t,4)^{-(k+1)/2}\le4^{-(k+1)/2}\le2^{-9n/\log_2n}$，故 $\le2^{-n}$（$n\ge2^{16}$：$\sqrt n(\log_2n+1)=4352\ll36864$ 量级）；③ $t>\sqrt n$：$\binom nt2^t\le2^{2n}$ 且 $t^{-(k+1)/2}\le n^{-(k+1)/4}=2^{-(k+1)\log_2n/4}\le2^{-2.25n}$，故 $\le2^{-0.25n}$。三类相加（至多 $n$ 项）得 $U(n,k)\le2n\cdot2^{-0.25n}\le2^{-n/5}$。
4：由定理 3.2（$C_{\max}=1$）：$c\le\prod_j|\operatorname{Im}V_{G_j}|\le(n+1)^k<2^n$ 当 $k\log_2(n+1)<n$。∎

**推论 6.8（原“O1 闭合：阈值 $\Theta(n/\log n)$”；Rev.15：依赖定理 6.7，已撤回）** 令 $k^*(n):=\min\{k:\Pr[c(\mathcal G)=2^n]\ge1/2\}$。则对 $n\ge2^{16}$
$$\frac{n}{\log_2(n+1)}\le k^*(n)\le\Big\lceil\frac{9n}{\log_2n}\Big\rceil+1,\tag{6.8}$$
即 $k^*(n)=\Theta(n/\log n)$：**P6 的 Q6-H2 猜想（饱和阈值为 $\Theta(n/\log n)$）在独立单位代价族上成立**。同时，O1 的字面问题"$k=o(n/\log n)$ 必 $c=o(2^n)$？"的答案是**是**，且由定理 3.2 **确定性**成立（$c\le(n+1)^k=2^{o(n)}$），不需要任何概率论证。

*证明*。$k\mapsto\Pr[c=2^n]$ 单调不减（目标族变大则值剖面商变细，§2.2），故 $k^*$ 定义良好。下界由定理 6.7(4)（$k<n/\log_2(n+1)$ 时 $c<2^n$ 恒成立，故 $\Pr=0$）；上界由定理 6.7(3)（$\Pr\ge1-2^{-n/5}\ge1/2$）。∎

**命题 6.9（失败概率的两区段：$1-2^{-n}$ 级目标需 $k=n+2\log_2n+\Theta(1)$）** 在同一族上：
1. $k\ge n+2\log_2n+2\Rightarrow\Pr[c=2^n]\ge1-2^{-n}$；
2. $k\le n+2\log_2n-2\Rightarrow\Pr[c=2^n]<1-2^{-n}$（$n$ 充分大）。

*证明*。1：主不等式 (6.7) 中 $t=2$ 项为 $\binom n2\sum_a\binom2a(\binom2a2^{-2})^k\le4\binom n22^{-k}\le\frac12 2^{-n}$（代入 $k\ge n+2\log_2n+2$）；其余项：$t\ge3$ 时用第二式逐项估得各为 $n^{O(1)}2^{-\Omega(n)}$（$t$ 小则 $\binom nt\le n^t$ 而 $t^{-(k+1)/2}\le3^{-k/2}$；$t$ 大则 $t^{-(k+1)/2}\le n^{-k/4}$），共 $o(2^{-n})$，故 $U\le2^{-n}$。
2：设 $X=\sum_{\{i,j\}}\mathbf 1[v_i=v_j]$ 为重复列对数（$v_i\in\{0,1\}^k$ 为第 $i$ 个原子的列），则 $X\ge1\Rightarrow c<2^n$（重复列的两原子可交换而不改变任意剖面）。$\mu:=\mathbb EX=\binom n22^{-k}$。不同列对的事件相互独立（无公共原子的两对显然；共用一原子的 $(i,j),(i,j')$ 仍独立），故 $\mathbb EX^2\le\mu+\mu^2$，Paley–Zygmund 给 $\Pr[X\ge1]\ge\mu^2/\mathbb EX^2\ge\mu/(1+\mu)$。而 $k\le n+2\log_2n-2$ 时 $\mu\ge\frac{n(n-1)}2\cdot\frac{4}{n^2}2^{-n}=\frac{2(n-1)}n2^{-n}$，故 $\Pr[c<2^n]\ge(1-o(1))2\cdot2^{-n}>2^{-n}$。∎

**评注 6.10（与 E2/E9 读数对照；对评注 6.3′(ii) 的修正）** （i）E9 把 (6.7) 的 $U(n,k)$ 精确算出：$n=12,k=12$ 时 $U=0.1224$（即失败概率 $\le12.2\%$），而 E2 实测为 $3/30=10\%$；同一点定理 6.3 的成对界给 $4^{12}2^{-12}=4096$，完全失效。（ii）**对评注 6.3′(ii) 的修正**：旧评注说"读数不支持 $n/\log n$ 形式"——这个怀疑是错的；正确陈述是 $\Theta(n/\log n)$（推论 6.8）。但旧评注指出的事实（$n\le12$ 的读数不能区分 $n/\log n$ 与 $n$）是对的：$\log_2n\in[3,4]$ 时两种标度不可分辨，真正区分它们的是定理 6.7 的证明与命题 6.9 的两区段结构。E9a 读数：$k^*(n)\log_2n/n=3.38,3.32,3.29,3.26,3.25,3.24,3.25,3.26,3.28,3.19,3.14$（$n=8..48$），稳定在 $3.2$ 附近，与联合界的优化值 $2\max_\beta[H(\beta)+\beta]=3.17$（$\beta\approx0.65$）一致；而"失败概率 $\le2^{-n}$"的阈值读数为 $k_{\exp}/n=1.88\to1.25$，与 $n+2\log_2n$ 逐项吻合（$n=48$：$48+2\cdot5.585=59.2$，实测 60）。（iii）**常数间距的真正方向**：上界 9 不是紧的（实际 $\approx3.2$），下界 1 也不是紧的（只用计数、未用概率结构）；收紧任一侧均为开放小问题。（iv）**方法学**：全部增益来自联合界作用对象的更换（$3^n$ 个核向量对 $4^n/2$ 个状态对）与单向量杀伤概率按 $\min\{1/2,1/\sqrt t\}$ 衰减；因此本节的定理与定理 6.3 是两套论证（后者保留为已证的最初形式，不被取代）。（v）本节不对 $C_{\max}>1$ 的非单位代价族作陈述（此类族的值域结构不同，阈值形式未定）。

---

## 7. 三难：规模 / 可算 / 结构递推

### 7.1 语法可算的压缩：目标相关投影商

**定义 7.1（相关原子闭包）** 对目标 $G$，令 $R_0(G)=G$，
$$R_{t+1}(G)=R_t(G)\ \cup\bigcup\{A_r\cup B_r:\ B_r\cap R_t(G)\neq\varnothing\},\tag{7.1}$$
$R(G):=\bigcup_tR_t(G)$（至多 $n$ 轮终止）。

**定理 7.2（投影商）** 设 $R=R(G)$ 由 (7.1) 定义。则
1. $R$ 是闭的：$B_r\cap R\neq\varnothing\Rightarrow A_r\cup B_r\subseteq R$；
2. 对所有 $S\subseteq J$：$V_G(S)=V_G(S\cap R)$；
3. 令 $\mathcal T|_R$ 为删去"$B_r\cap R=\varnothing$"的规则后的子系统，则 $\mathcal T|_R$ 与 $\mathcal T$ 对目标 $G$ 同值，且 $\pi_R(S):=S\cap R$ 是 $(\mathcal T|_R,\{G\})$ 的结构可递推精确压缩，$|\mathcal Z|\le2^{|R|}$；
4. $\pi_R$ 由语法在 $O(|\mathcal R|\cdot n)$ 时间算出，**不需要解 Bellman**。

*证明*。1 由不动点。2：由命题 3.4（反单调）与 $S\cap R\subseteq S$ 得 $V_G(S)\le V_G(S\cap R)$。反向：取 $S$ 上的最优序列，删去其中所有 $B_r\cap R=\varnothing$ 的步。由 $R$ 的闭性，凡 $B_r\cap R\neq\varnothing$ 的步都有 $A_r\subseteq R$ 且 $B_r\subseteq R$，故其可执行性（$A_r\subseteq S$ 与 $B_r\not\subseteq S$）只依赖当前状态的 $R$-位；被删的步不改变 $R$-位，也不会被后续步骤的前置需要（后者的前置含于 $R$）。于是剩余序列从 $S\cap R$ 出发同样可执行、同代价、仍以 $G\subseteq R$ 结尾，故 $V_G(S\cap R)\le V_G(S)$。两向合并即得等式。3：在 $\mathcal T|_R$ 中所有规则的 $A_r,B_r\subseteq R$，故可执行性与后继的 $R$-投影只依赖 $S\cap R$，(S2)(S3) 成立；$|\mathcal Z|\le2^{|R|}$。4：直接由 (7.1) 的不动点迭代。∎

**评注 7.2′** 定理 7.2 是"**语法可算 + 结构可递推**"的一个可实现方案：不需要先求值，代价是规模 $2^{|R|}$ 可能与最粗商 $c$ 差指数级。读数（E4）：单群对称 $n=12$ 时投影商 4096 类而最粗商 13 类（315×）；链式块 + 无关原子时 $|R|=6$ 与 $n$ 无关（16×）。这两个方向说明：**投影商是"按需展开"的表示层对应物**（P6 §10.4 的路线 1、3），它把"只展开相关原子"变成一条精确定理。

### 7.2 最粗商不可多项式构造：集合覆盖归约

**定理 7.3（NP-困难）** 考虑单位代价、$A_r=\varnothing$ 的单调系统（即 $r_j=(\varnothing,S_j,1)$，$S_j\subseteq J$ 非空）与单目标 $\mathcal G=\{J\}$。则判定 $V_J(\varnothing)\le k$ 是 NP-完全问题；因此，在**求值/算法模型**下，若 $\mathrm P\neq\mathrm{NP}$，不存在多项式时间算法由 $(\mathcal T,\mathcal G)$ 计算最粗精确压缩的求值表（因为由 $\widehat V_J(\pi^\ast(\varnothing))=V_J(\varnothing)$ 立刻读出集合覆盖数）。**Rev.15 输出编码限定**：若要求输出 $\pi^\ast$ 的显式表，其定义域是 $2^J$、输出本身长 $2^n$，任何算法都不可能多项式输出，这与 NP 无关；所以不能把“输出最粗压缩 NP-难”当作显式表输出的结论。

*证明*。归约自集合覆盖（Karp [22]；Garey–Johnson SP5 [待核实: 检索词 "Garey Johnson Computers and Intractability set cover SP5"]）：给定全集 $U$（$|U|=n$）与子集族 $S_1,\dots,S_m$，取 $J=U$、规则 $r_j=(\varnothing,S_j,1)$。因 $A_r=\varnothing$，任一 $r_j$ 在 $S$ 可执行当且仅当 $S_j\not\subseteq S$，执行即加 $S_j$；于是长度 $L$ 的执行序列恰对应 $L$ 个集合覆盖 $J\setminus S$。取 $S=\varnothing$ 得 $V_J(\varnothing)=$ 最小覆盖数，判 $\le k$ 即判定集合覆盖。属于 NP：任何执行序列长度 $\le n$（定义 2.2），可猜测并逐步模拟验证。∎

**推论 7.4（scale 与可算的分离）** 在上述族上 $c(\{J\})\le n+2$（定理 3.2，$C_{\max}=1$），却 NP-困难地构造。故 **"类数多项式" 与 "可多项式构造" 是两件事**；这也解释了 P6 的 C-P6-14 备注（"只给类数界，不给构造算法"）是本质的而非懒惰。

**读数（E6）**：$n=8,10,12$ 的随机覆盖实例上 $|\operatorname{Im}V_J|=3,4,4\le n+1$，$V_J(\varnothing)=2,3,3$。

**命题 7.5（无 FPTAS）** 在上述族上不存在多项式时间的 $(1+\varepsilon)$-近似算法（对任意固定 $\varepsilon$），除非 $\mathrm P=\mathrm{NP}$。

*证明*（Rev.15 重写）。该族上覆盖数 $V$ 为不超过 $n$ 的整数（若可覆盖），且定理 7.3 说明 $V$ 的精确判定 NP-完全。假设存在 FPTAS：对任意 $\varepsilon>0$ 有 poly$(n,1/\varepsilon)$ 算法输出 $W$ 满足 $V\le W\le(1+\varepsilon)V$。取 $\varepsilon=1/(2n)$：因 $V\le n$，有 $(1+\varepsilon)V=V+V/(2n)\le V+1/2<V+1$，故 $\lfloor W\rfloor=V$，得到多项式时间精确解（poly$(n,2n)$），与定理 7.3 矛盾。故不存在 FPTAS，除非 $\mathrm P=\mathrm{NP}$。（原稿“按固定 $\varepsilon$”的段落已删；固定 $\varepsilon$ 下算法只需常数因子近似，不给出精确解。）
（该命题与集合覆盖的强不可近似性 [24] 相容；本文只用初等的整数舍入论证。）

### 7.3 最粗商未必结构可递推

**定理 4.4 的推论** 由定理 5.1，相异代价族上 $\sim_{\mathcal G}\ne\approx_{\mathcal G}$（$O(n^2)$ 类对 $2^n$ 类），故其最粗精确压缩**不是**结构可递推的；由定理 7.3，在集合覆盖族上最粗压缩的构造 NP-困难。二者合起来说明：**"最粗"这个要求本身与"可递推/可算"冲突。**

### 7.4 三难

定义三条性质（对给定 $(\mathcal T,\mathcal G)$ 与压缩 $(\pi,\{\widehat V_G\})$）：
- **(P1) 规模最小**：$|\mathcal Z|=c(\mathcal G)$（定理 3.1 的最粗商）；
- **(P2) 多项式时间可算**：$\pi,\{\widehat V_G\}$ 可在 $\operatorname{poly}(n,|\mathcal R|)$ 时间由 $(\mathcal T,\mathcal G)$ 算出；
- **(P3) 结构可递推**：定义 2.8 的 (S1)–(S3)。

**定理 7.6（三难，Rev.15 改写）**
1. (P1)+(P3) $\iff$ $\sim_{\mathcal G}=\approx_{\mathcal G}$（定理 4.4）；一般假：相异代价族（定理 5.1）给出指数级失败，且该族 $C_{\max}=n$、$|\mathcal G|=1$、树宽 $0$。
2. **(P2) 在 NP-难类上单独失败**：在集合覆盖族（$A_r=\varnothing$、$G=J$）上，投影商 $R(G)=J$、$\pi_R=\mathrm{id}$，故精确压缩的 $\widehat V_G$ 就是 $V_J$（定理 7.3 的 NP-完全函数）；若 (P2) 能在 poly 时间输出 $(\pi,\{\widehat V_G\})$ 并求值，就给出 $V_J(\varnothing)$ 的多项式算法，除非 $\mathrm P=\mathrm{NP}$。故 (P1)+(P2) 与 (P2) 单独在 NP-难类上均失败。
3. **原“(P2)+(P3) 可同时达到”撤回**：投影商只满足“$\pi_R$ 语法可算 + (P3)”，其 $\widehat V_G$ 的求值需要解原问题（上条）；双模拟商需遍历 $2^n$ 状态，不是 poly 可构造。因此没有一个方案同时满足 (P2)+(P3)，更不存在满足 (P1)(P2)(P3) 的方案。
4. 真正的“可兼得”是弱化版：在 $w=O(1)$ 等受限类上，$\Phi_{\mathcal G}(S)$ 可逐点计算、$V_G$ 可在给定分解下编译（定理 8.7）——这是对 (P2) 的“逐点求值/编译”弱化，不是原来的“时间 poly 且输出表 poly”。

*证明*。1：定理 4.4、5.1。2：定理 7.3 与上述投影商观察。3：2 的观察与命题 4.3（双模拟商在 $\mathcal S_{\mathrm{st}}$ 的 $2^n$ 状态上做划分精化）。4：定理 8.7 与推论 8.8。∎

**评注 7.6′** 三难把 P6 的"二难"（最粗 vs 可递推）扩成三维，并把"可算"这一维单独暴露出来：定理 3.2 说"规模"容易被目标数/权重精度控制，定理 7.3 说"构造"即使规模小也可能难，定理 5.1 说"递推"即使规模小、权重有界也可能代价指数。三条通道对应三类完全不同的算法/表示技术（符号查表、搜索/规划、语法剪枝与双模拟），不能相互替代。

---

## 8. Q6-struct 与 Q6-alg 的精确状态

本节是本稿的核心：第一轮把 Q6-struct 的两个方向都标为"未证"，第二轮把其中一个方向**证完**（定理 8.7），把另一个方向**否证并定死**（定理 8.3 + 推论 8.4）；第三轮把 §8.3 开放清单中的 O1、O3 与 O5 的受限类关闭（§6.5、§8.4），剩下的真空白只有两条明确的问题（O2、O4）与 O5 的一般情形。

### 8.1 Q6-struct：从猜想到定理的对账

**定义 8.1（交互超图、树宽与规则度）** $\mathcal T$ 的交互超图 $H(\mathcal T)=(J,\{A_r\cup B_r\}_{r\in\mathcal R})$；其树宽 $w=w(H(\mathcal T))$ 指其**原图**（每条超边取团）的树宽（$w$ 可判定、计算 NP-困难 [23]；每个超边因成团而落入某个袋）。原子 $a$ 的**规则度** $d(a):=|\{r: a\in A_r\cup B_r\}|$，$d:=\max_a d(a)$。树分解上的桶消元/连接树 [33] 是下文表示类 $\mathcal L$ 的原型。

**猜想 8.2（Q6-H1′，两个版本；Rev.15 修订条件）** 设 $w=O(1)$、$C_{\max}=\operatorname{poly}(n)$、$|\mathcal G|=O(1)$、$d=O(1)$。
- **(H1′-S，规模版；Rev.15 注：在 $|\mathcal G|=O(1)$、$C_{\max}=\operatorname{poly}$ 下它由定理 3.2 的计数界平凡成立，不是非平凡猜想)** $c(\mathcal G)\le\exp(O((w+1)\log n))$。
- **(H1′-D，描述/编译版)** 存在表示类 $\mathcal L$（树分解上的因子化程序）与 $d\in\mathcal L$ 使 $K_{\mathcal L}(V_G)=n^{O(w)}$，且 $d$ 可在 $\operatorname{poly}(n,|\mathcal R|,\log C_{\max})$ 时间编译、每次查询 $(S,G)$ 只需 $\operatorname{poly}$ 时间。

**定理 8.3（有界权重 + 树宽 1 也能满指数；Rev.15：该族 $g=n$，不满足 H1′-S 的 $|\mathcal G|=O(1)$，故不击穿 H1′-S，只说明 $g$ 随 $n$ 增长时指数界失败）** 取 $\mathcal T^{\mathrm{path}}_n$：$J=\{x_1,\dots,x_n\}$，$r_i=(\{x_i\},\{x_{i+1}\},1)$（$i=1,\dots,n-1$）；取 $\mathcal G=\{\{x_i\}:i\in J\}$（$g=n$，每个目标单原子）。则
1. $w(H)=1$（超边是路径的边）、$C_{\max}=1$、$d\le2$（每个原子至多出现在两条规则里）；
2. $c(\mathcal G)=2^n$：$\Phi_{\mathcal G}$ 是单射。

*证明*。1：$A_r\cup B_r=\{x_i,x_{i+1}\}$，原图就是路径，树宽 1；代价全为 1；每条规则涉 2 个原子，故 $d\le2$。2：由定义 2.3 与正代价约定（备注 2.4），$V_{\{x_i\}}(S)=0\iff\{x_i\}\subseteq S\iff x_i\in S$。故 $\Phi_{\mathcal G}(S)$ 的第 $i$ 坐标为 $0$ 当且仅当 $x_i\in S$；于是 $\Phi_{\mathcal G}(S)=\Phi_{\mathcal G}(S')\Rightarrow S=S'$，即 $\Phi_{\mathcal G}$ 单射，$c=|\operatorname{Im}\Phi|=2^n$。∎

**推论 8.4（Rev.15 改写：H1′-S 平凡、H1′-D 才是内容）** 
1. （充分侧，与 $w$ 无关）若 $C_{\max}=\operatorname{poly}(n)$ 且 $|\mathcal G|=O(1)$，则 $c(\mathcal G)\le(nC_{\max}+2)^{|\mathcal G|}=\operatorname{poly}(n)$（定理 3.2）。一般 $g$ 时 $c\le(nC_{\max}+2)^g$，故 $w=O(1)$、$g=O(1)$ 时 $c\le\exp(O((w+1)\log n))$。这一步只用定理 3.2，**推导中完全不出现树宽**。
2. （定理 8.3 的正确读法）该族 $w=1$、$C_{\max}=1$、$d\le2$、$g=n$，**违反 $|\mathcal G|=O(1)$**，故不是 H1′-S 的反例；它只说明：若允许 $g$ 随 $n$ 增长（如 $g=n$），则指数级规模不可避免，界 $\exp(O((w+1)\log n))$ 不能推广到 $g$ 无界。
3. 结论：原“H1′-S 被击穿、亚指数是错指标”的表述撤回。在 $w=O(1)$ 区，规模界 $c\le(nC_{\max}+2)^g$ 是计数的直接结果，不需要树宽；非平凡内容只剩 **H1′-D（描述/编译）**。

*证明*。1：定理 3.2 的 $(nC_{\max}+2)^{g}$，取 $g=O(1)$；注意整个推导未用到树宽。2：定理 8.3 的计价说明。3：1+2。∎

**评注 8.4′** 推论 8.4(3) 同时把 P6 的 Q6-H1 的两个旧反例（例 B：$w=0$ 而 $C_{\max}$ 大；定理 5.1：$w=0$、$C_{\max}=n$ 而双模拟商指数）补成一张完整的表：在 $w=O(1)$ 区，"表规模"只需看 $(g,\log C_{\max})$，"可递推性"才需要新工具。故本节的全部非平凡内容就是 H1′-D：**树宽到底能不能把"描述/编译"变成多项式？**

**定义 8.5（分层证书）** 固定 $(\mathcal T,G,S)$（$S\subseteq J$）。一对 $(x,y)$ 称 $(G,S)$ 的**分层证书**，若 $x:J\to\{0,1,\dots,n+1\}$、$y:\mathcal R\to\{\bot,1,\dots,n\}$ 满足
- (C1) $x_a=0\iff a\in S$；
- (C2) $y_r=i\Rightarrow$ 对所有 $a\in A_r$ 有 $x_a<i$，且对所有 $a\in B_r$ 有 $x_a\le i$；
- (C3) 若 $x_a=i\in[1,n]$ 则存在 $r$ 使 $a\in B_r$ 且 $y_r=i$；
- (C4) 对所有 $a\in G$ 有 $x_a\le n$。

其**代价**为 $\operatorname{cost}(x,y):=\sum_{r:y_r\ne\bot}c_r$；证书全体记 $\mathsf C(S,G)$（$x_a=n+1$ 读作"永不可得"）。$x_a$ 是一个以 $n+1$ 为界的"获得等第"，$y_r$ 是规则被使用的等第。

**引理 8.6（证书精确性）** 对所有 $S,G$：
$$V_G(S)\;=\;\min_{(x,y)\in\mathsf C(S,G)}\operatorname{cost}(x,y),\qquad(\min\varnothing=+\infty).\tag{8.1}$$

*证明*。（$\le$）给定证书，构作执行序列：按等第 $i=1..n$ 依次考虑所有 $y_r=i$ 的规则；对每条这样的 $r$，若 $B_r\nsubseteq$ 当前状态则执行（需验证可执行），否则跳过（不计成本）。归纳：处理完等第 $i$ 后，所有满足 $x_a\le i$ 的原子都在当前状态中。基点 $i=0$ 由 (C1)。若 $i-1$ 成立：对 $y_r=i$ 的 $r$，由 (C2) 有 $A_r\subseteq\{a:x_a<i\}\subseteq$ 当前状态，故 $r$ 可执行或已被饱和而跳过；执行后 $B_r$ 全部入状态。最后，对每个 $x_a=i$，由 (C3) 存在 $a\in B_r$、$y_r=i$ 的规则；它要么被执行（$a$ 入状态），要么被跳过（即 $B_r$ 已含于状态，故 $a$ 已在）。这样处理完 $i$ 后所有 $x_a\le i$ 的原子均已在。再由 (C4) 得 $G\subseteq$ 终态，且总代价 $\le\operatorname{cost}(x,y)$（只对实际执行的规则计费）。故 $V_G(S)\le\operatorname{cost}(x,y)$。（$\ge$）若 $V_G(S)<\infty$，取最优序列 $r_1,\dots,r_m$（$m\le n$，每条规则至多用一次：因用过 $r$ 后 $B_r$ 已被包含，而可执行需 $B_r\nsubseteq$ 状态）；令 $y_{r_j}=j$（其余 $\bot$），$x_a=0$（$a\in S$）、$x_a=\min\{j:a\in B_{r_j}\}$（$a\notin S$；未出现则 $n+1$）。逐条验证 (C1)–(C4)：$A_{r_j}\subseteq S\cup\bigcup_{l<j}B_{r_l}$ 即 (C2)；$B_{r_j}$ 中原子 $x_a\le j$ 即 (C2)；$x_a=j\in[1,n]$ 时 $a\in B_{r_j}$ 且 $y_{r_j}=j$ 即 (C3)；终态含 $G$ 即 (C4)。代价 $=\sum_jc_{r_j}=V_G(S)$。若 $V_G(S)=+\infty$ 则不存在证书（否则由第一方向得出有限序列，矛盾）。∎

**定理 8.7（编译定理：Q6-H1′-D 成立）** 设 $w:=w(H(\mathcal T))$。则
1. （求值）给定 $H(\mathcal T)$ 的任一宽度 $\le w$ 的树分解与任一 $(S,G)$，可在时间
$$O\Big((n+|\mathcal R|)\cdot(n+2)^{w+1}\cdot 2^{w+1}\cdot(w+1)\cdot n\cdot\log(nC_{\max})\Big)\tag{8.2}$$
内算出 $V_G(S)$。
2. （编译）同一套分桶消元 DP 可一次性地（关于 $S$ 符号地）建立 $V_G$ 的 $\mathcal L$-描述，长度 $O\big((n+|\mathcal R|)(n+2)^{w+1}2^{w+1}\log(nC_{\max})\big)$；编译时间与 (8.2) 同阶，之后每次查询 $(S,G)$ 只需读表中与 $S$ 一致的切片。
3. （推论；Rev.15 更正）$w=O(1)$ 时二者均为 $\operatorname{poly}(n,|\mathcal R|,\log C_{\max})$，$K_{\mathcal L}(V_G)=n^{O(w+1)}$（原写 $n^{O(w)}$ 在 $w=0$ 时给出 $O(1)$，与 (8.2) 的 $(n+2)^{w+1}$ 及独立原子的 $\Theta(n)$ 描述矛盾）。**除 $w=O(1)$ 之外，H1′-D 的其余条件在证明中都用不到**：推导只需要 $x_a$ 的取值域有限（$n+2$ 个）与代价的编码位数 $\log(nC_{\max})$，这两点对任意整数代价都成立；规则度 $d$ 与 $|\mathcal G|$ 也不出现在复杂度里（表中只对单个 $G$）。

*证明*。由引理 8.6，只需在证书 CSP 上做极小化。取 $(T,\{B_t\})$ 为宽度 $\le w$、节点数 $O(n)$、每个节点度数 $\le3$ 的**好树分解**（nice decomposition：只含叶/引入/忘却/拼接四类节点；标准变换，参见 [33]）。每个超边 $A_r\cup B_r$ 在原图中成团，故含于某个袋；把每则规则 $r$ 挂到这样一个袋 $t(r)$ 上，并在 $t(r)$ 处插入一个"规则节点"（同一袋上可挂多条规则，每条一个节点；总计 $O(n+|\mathcal R|)$ 个节点）。DP 状态取
$$\sigma_t=\big(\,(s_a,x_a,\mathrm{sat}_a)\,\big)_{a\in B_t},\qquad s_a:=\mathbf 1[a\in S],\qquad \mathrm{sat}_a\in\{0,1\},$$
其中 $\mathrm{sat}_a$ 的含义是"在本节点的子树内已找到一条满足 $y_r=x_a$ 且 $B_r\ni a$ 的规则"（即 (C3) 的见证已现）。$x_a$ 的取值域 $\{0,\dots,n+1\}$，故状态数 $\le 2^{2(w+1)}(n+2)^{w+1}$。转移：
- **引入/忘却**：扩展或删去一个 $a$；忘却时验证三件事：(C1)（$x_a=0\iff a\in S$）与 (C4)（$a\in G\Rightarrow x_a\le n$）、以及 (C3) 的最终要求（$x_a\in[1,n]\Rightarrow\mathrm{sat}_a=1$）。
- **拼接**：两子节点状态先要求 $x$-切片一致（否则丢弃），$\mathrm{sat}_a=\mathrm{sat}^{(1)}_a\vee\mathrm{sat}^{(2)}_a$，代价相加取极小（每个 $(x,\mathrm{sat})$ 状态只保留最小代价）。
- **规则节点**（处理挂在 $t$ 上的规则 $r$）：对 $y_r\in\{\bot\}\cup[1,n]$ 做 $n+1$ 选一，选 $i$ 时成立条件为 (C2) 中的 $x_a<i$（$a\in A_r$）与 $x_a\le i$（$a\in B_r$）——这些 $x_a$ 全在袋内，因 $t(r)\ni A_r\cup B_r$；代价加 $c_r$，并将每个 $B_r\ni a$ 的 $\mathrm{sat}_a$（当 $x_a=i$）置 1。

每节点转移花费 $O((n+2)^{w+1}2^{w+1}\cdot(w+1)n\log(nC_{\max}))$：规则节点有 $\le|\mathcal R|$ 个、其余 $O(n)$ 个，加上每次拼接对 $4^{w+1}$ 个 $\mathrm{sat}$ 对取极小（$\le(n+2)^{w+1}4^{w+1}$），总时间即 (8.2)。正确性：**可靠性**——任一被 DP 接受的状态序列给出一份满足 (C1)–(C4) 的证书（$\mathrm{sat}$ 标志的传播就是 (C3) 见证的聚集），由引理 8.6 其代价 $\ge V_G(S)$；**完备性**——取一份最优证书，令节点 $t$ 的状态为"$B_t$ 上的 $x$ 值 + 子树内是否有见证"，则逐节点满足全部转移条件且总代价 $=V_G(S)$（由引理 8.6 的 ($\ge$) 方向构造的证书被 DP 接受），故 DP 值 $\le V_G(S)$。两向合并得等号。把"$s_a$ 取自 $S$ 的位"当作符号输入、保留表中的 $s$-切片即得 2；取 $w=O(1)$ 即得 3。∎

**评注 8.7′** 三点必须说清：（i）本定理并非"新算法"，而是**把分桶消元/连接树 DP [33] 套到分层证书上**；技术增量在于把 (C3) 的"$\exists$ 见证规则"用 $\mathrm{sat}$ 位沿原子的子树做 OR 聚合，从而避开把 $d(a)$ 条规则放进同一个作用域（即不靠 $d=O(1)$）。（ii）指数 $w+1$ 与 $(n+2)$ 的底均可优化（用桶的规范形与代价值域可降），本文未优化常数。（iii）与定理 7.3 不矛盾：定理 7.3 的集合覆盖族一般有 $w=\Theta(n)$（如取全体子集规则），而 $w=O(1)$ 的集合覆盖由本定理是 poly 的（这也是已知的"有界树宽 W[2]-难问题变易"事实）。

**推论 8.8（Q6-alg 的正面结果：有界宽度区 poly）**
1. 若 $w=O(1)$，则对**任意** $(S,G)$ 均可 poly 时间算出 $V_G(S)$（不要求 $g=O(1)$）：定理 8.7(1)。
2. 定理 7.3 的 NP-困难性（以及命题 7.5 的无 FPTAS）**必须**来自无界树宽：在 $w=O(1)$ 的 $A_r=\varnothing$ 单位代价族上，判定 $V_J(\varnothing)\le k$ 可对 $S=\varnothing$ 调用 (8.2) 在 poly 时间内完成。**Rev.15 更正**：这里只给出逐点计算 $\Phi_{\mathcal G}(S)$（每次调用 (8.2)）；不声称“输出最粗商”poly——输出其显式表需 $2^n$ 长度（与定理 7.3 的输出编码限定一致）。
3. 因此三难（定理 7.6）的 (P1)+(P2) 失败只在**无界树宽**区成立；在 $w=O(1)$、$C_{\max}=\operatorname{poly}$、$g=O(1)$ 区，(P1) 规模最小（定理 3.1）与**弱化版 (P2)**（给定树分解、逐点求值/编译 $V_G$ 的 $n^{O(w+1)}$ 描述）可兼得。这里"弱编译"指：不要求把 $2^n$ 个状态枚举出来（那在 poly 时间内不可能），但要求（a）$V_G$ 有 poly 时间可编译、$n^{O(w)}$ 长、指向求值的描述（定理 8.7(2)），（b）$\Phi_{\mathcal G}$ 逐点可求（推论 8.8(1)）。

*证明*。1、2 由定理 8.7(3) 与定理 7.3 的归约。3：定理 3.1（规模）+ 定理 8.7（描述与编译）+ 推论 8.8(1)（逐点求值）。∎

**命题 8.9（候选剖面的 $\le$-可实现性可 poly 判定）** 设 $w=O(1)$、$g=|\mathcal G|=O(1)$、$C_{\max}=\operatorname{poly}(n)$。则对任意候选整向量 $v\in(\mathbb Z_{\ge0}\cup\{\infty\})^{g}$，谓词
$$F(v):\iff\exists S\subseteq J:\ \forall j\ (V_{G_j}(S)\le v_j)$$
可在 $\operatorname{poly}(n+|\mathcal R|)$ 时间内判定；因而 $\operatorname{Im}\Phi_{\mathcal G}$ 的 **Pareto 前沿**（即 $F$ 的极小见证集）与"$\le$-上界"均可在 poly 时间内定出。

*证明*。$F(v)$ 是纯存在命题：$\exists S\ \exists$（$g$ 份证书），约束为各证书的 (C1)–(C4) 且代价 $\le v_j$（把极小化改为硬约束）。关键在于 $g$ 份证书共享同一个 $S$：在每份证书里 $x^{(j)}_a=0\iff a\in S$（(C1)），故只需在忘却原子 $a$ 时加一条一致性约束 $x^{(1)}_a=0\iff x^{(j)}_a=0$（逐原子、局部）。DP 状态取 $\big(\,((s_a,x^{(j)}_a,\mathrm{sat}^{(j)}_a))_{j\le g}\,\big)_{a\in B_t}$ 再加各坐标的已花代价（取值 $0..v_j$），状态数 $\le\prod_j\big((n+2)^{w+1}2^{w+1}(v_j+1)\big)=(nC_{\max}+2)^{O(gw)}=\operatorname{poly}$；转移与定理 8.7 逐坐标平行，且 $g$ 份间只新增上述局部一致性约束。$F$ 关于 $v$ 逐坐标单调，故其极小见证可通过枚举 $v\in[0,nC_{\max}+2]^{g}$（poly 多个）并逐个调用判定、再剔除更大者得到。∎

**评注 8.9′** 命题 8.9 把一个看上去"两层量词"的计数问题（$\min_{S}$ 与 $\min_{\text{证书}}$ 嵌套）拆开了：$\le$-方向是存在性的，故 poly；而**精确的** $c(\mathcal G)=|\operatorname{Im}\Phi_{\mathcal G}|$ 需要判定 $\exists S:\Phi_{\mathcal G}(S)=v$，其中包含一个全称条件（"不存在更便宜的证书"）。我们只能把它归约到"$S$ 是 $U_v:=\{S:\Phi_{\mathcal G}(S)\le v\}$ 的极小元"（对 $g=1$：$v\in\operatorname{Im}V_G\iff\exists S\,[V_G(S)\le v\wedge\forall a\in S:V_G(S\setminus\{a\})>v]$），后者尚未 poly 判定（O5）。一个直接后果：$\operatorname{Im}\Phi$ 的**势**$c$ 与它的 **Pareto 前沿**是两回事（$\operatorname{Im}\Phi$ 的非极小元素也可被取到，如 $\Phi(S_a)=(5,0),\Phi(S_b)=(1,1)$ 且 $S_a\supset S_b$ 时），故不能把前沿大小当作 $c$。

**命题 8.10（SETH / Set Cover 猜想下的指数下界，条件性）** 记 $A_r=\varnothing$、单位代价族。
1. 若 $\mathrm{SETH}$ 成立，则对任意固定 $\varepsilon>0$ 不存在时间 $2^{\varepsilon|\mathcal R|}\operatorname{poly}$ 的算法在族上计算 $V_J(\varnothing)$；故最粗商与任何精确压缩的构造亦不能是 $2^{o(|\mathcal R|)}$ 的。
2. 若 Set Cover Conjecture 成立（Cygan 等 [41]），则不存在 $O(2^{(1-\varepsilon)|J|})\operatorname{poly}$ 的算法；即定理 7.3 的 NP-困难性可加强为 $J$ 上的 $2^{(1-o(1))|J|}$ 下界。

*证明*。1：归约自 Hitting Set。给定全集 $U$（$|U|=n_0$）与子集族 $T_1,\dots,T_m\subseteq U$，取 $J=\{y_1,\dots,y_m\}$、$\mathcal R=\{r_e:e\in U,\ B_e\ne\varnothing\}$，其中 $r_e=(\varnothing,B_e,1)$、$B_e=\{y_j:e\in T_j\}$（若某个 $B_e=\varnothing$ 则丢弃该规则，它永不有用）。由于 $A_r=\varnothing$，每条规则至多用一次，且 $V_J(\varnothing)=\min\{|H|:\ H\subseteq U,\ \forall j\ (H\cap T_j\ne\varnothing)\}$（最小击中集）。又 $|\mathcal R|\le n_0$，故 $2^{\varepsilon|\mathcal R|}\operatorname{poly}$ 的算法给出 Hitting Set 的 $2^{\varepsilon n_0}\operatorname{poly}$ 算法，与 [41] 在 SETH 下对 Hitting Set 的 $O(2^{\varepsilon n_0})$ 下界矛盾（该文指出 Hitting Set、Set Splitting、NAE-SAT 均不能在 $O(2^{\varepsilon n})$ 内算，$n$ 为元素/变量数）。2：把 Set Cover 实例（全集 $U$、子集族 $S_j$）读成 $r_j=(\varnothing,S_j,1)$、$J=U$、$G=J$（定理 7.3 的归约），则 $|J|=|U|$、$V_J(\varnothing)=$ 最小覆盖数；[41] 中的 Set Cover Conjecture 即断言 Set Cover 不能在 $O(2^{(1-\varepsilon)|U|})\operatorname{poly}$ 内算。∎

**评注 8.10′** 两条下界的**条件强度不同**，必须分开读：第 2 条依赖文献中明确标为**猜想**的 Set Cover Conjecture（[41] 自己只把它归约为 SETH 的猜想，并未证明）；第 1 条只依赖 SETH，但只给到 $|\mathcal R|$（而不是 $|J|$）的量级。两处引用均可核实（[41] 有 Crossref DOI）；"$\mathrm{P}\ne\mathrm{NP}$" 与 "$2^{(1-o(1))|J|}$" 之间的空白是真实的，我们标 `[缺口]`。

**评注 8.11（载体：双模拟商在有界宽度下仍可指数；E7 读数）** 定理 8.7 的载体是**因子化 DP 描述**，不是双模拟商 $(\mathrm{S}1)$–$(\mathrm{S}3)$ 的载体。后者即使在 $w=1$、$C_{\max}=1$、$g=1$ 下也可指数：取**梳形** tree $T_k$（脊柱 $p_0\cdots p_{k-1}$，每点挂叶 $l_i$），无向单位代价规则（每条树边两个方向各一条）、单目标 $G=\{p_0\}$。此时 $V_G(S)=\operatorname{dist}(S,p_0)$（$S=\varnothing$ 时为 $\infty$），故 $c(\mathcal G)=k+2$（线性；E7 实测 $4,5,6,7,8,9$）；但划分精化给出的 $|\mathcal S_{\mathrm{st}}/\approx|$ 在 $k=2..7$ 上为 $15,52,167,508,1469,4096$（每添一个叶片增一个 $\approx2.8$–$3.5$ 倍，而 $2^{2k}=16,64,256,1024,4096,16384$）；星形则只有 $2k$ 类（对称性把它们全坍了），有向路径与独立原子均 poly（同表）。**渐近下界未证（O4）**，故此处只作读数与外推未证的猜测；它足以排除"把 $\approx_{\mathcal G}$ 当作 H1′-D 的载体"的可能。

**评注 8.12（命题 3.5 在有界宽度区重现）** 由定理 8.3 + 定理 8.7：路径族上 $c=2^n$（表规模满指数），而 $K_{\mathcal L}(V_G)=n^{O(w)}$（$w=1$，即 $\tilde O(n+|\mathcal R|)$）。故**"表规模指数"与"描述长度多项式"可以共存，即使权重有界、树宽有界、规则度有界**。这把命题 3.5 的例 B 从"超递增权重的孤例"推广为"宽度有界族的通例"，并进一步说明：Q6 必须显式指定表示类 $\mathcal L$（这已是本文的一贯立场）。

### 8.2 Q6-alg：更新后的状态

**精确版**：(i) 定理 7.3 的 NP-困难性**不能**在有界树宽下保持（推论 8.8(2)）：$w=O(1)$ 时 $V_G(\cdot)$ 可 poly 时间求值，故无界宽度区是否存在 $2^{o(n)}$ 精确算法仍开放（本文既未证也未否），但已知其困难性必来自无界树宽或无序的集合覆盖结构；(ii) 定理 7.3 不能加强为 $2^{(1-o(1))|J|}$ 无条件下界（命题 8.10 只在 Set Cover Conjecture 下表得），$2^{\varepsilon|\mathcal R|}$ 版本在 SETH 下已得；故**精确版的分界**现在是：$w=O(1)$ poly；无界宽度下 $\ge2^{\varepsilon|\mathcal R|}$（SETH）且 $\ge 2^{(1-o(1))|J|}$（SCC）；(iii) 定理 5.1 的族上值函数可 $O(n)$ 时间算出（$V_J(S)=\sum_{i\notin S}i$），说明"$c$ 指数"不蕴含"计算难"。

**近似版**：(i) 定理 6.5 的上界与命题 6.5′ 的例 B 精确最优值（$\lceil2^n/(2\varepsilon+1)\rceil$）把规模层关死；(ii) 构造 $\pi_\varepsilon$ 需先求 $V_G$（定理 6.5 的规模结论不等于算法），但在 $w=O(1)$ 区求值已 poly（定理 8.7），故**在 $w=O(1)$ 区 $\varepsilon$-商是可算的**，且命题 8.9 给出"重分桶后可达到 $\le v$"的判定；(iii) 命题 7.5 只否定了无界宽度下的 $\varepsilon<1/n$ 近似，与 (ii) 不矛盾；(iv) Rev.2 时仍开放的问题——无界宽度下是否存在 poly 时间、相对误差 $2^{-O(\log n)}$、规模 poly 的近似商（O3）——已在 Rev.3 **否定闭合**（命题 8.13：相对误差 $\delta<1/(2(n+1))$ 的 poly 时间商蕴含 $\mathrm P=\mathrm{NP}$）；仅余绝对 $\varepsilon\ge1$ 的读法（`[缺口]`）。

### 8.3 开放问题（第三轮重排）

| 编号 | 问题 | 现状 |
| --- | --- | --- |
| **O2** | 去掉 $w=O(1)$：$w=O(\log n)$ 或 $w=\operatorname{poly}$ 时 H1′-D 是否仍成立？ | 开放；$w=O(1)$ 已证（定理 8.7） |
| **O4** | 评注 8.11 的梳形族：证明 $|\mathcal S_{\mathrm{st}}/\approx|\ge2^{\Omega(n)}$（$w=1,C_{\max}=1,g=1$）？ | 开放；E7 读数 $15,52,167,508,1469,4096$（$n=4..14$） |
| **O5（一般）** | 精确的 $c(\mathcal G)$ 是否可 poly 计算（等价于判定 $\exists S:\Phi_{\mathcal G}(S)=v$）？ | **受限类已闭合（Rev.3）**：图型（$|A_r|\le1$、$|B_r|=1$）+ 单目标有闭式（命题 8.14）；一般情形（$|B_r|$ 无界或 $g\ge2$）仍开放；$\le$-方向已 poly（命题 8.9） |
| **O1** | 定理 6.3 的阈值下界：已知 $k\ge2n$ 为充分条件；是否 $k=o(n/\log n)$ 必 $c=o(2^n)$？ | **已闭合（Rev.3）**：字面问题为“是”且由定理 3.2 确定性成立；阈值为 $\Theta(n/\log n)$（推论 6.8，常数 $\in[1,9]$，数值 $\approx3.2$）；$1-2^{-n}$ 级目标的阈值另为 $n+2\log_2n+\Theta(1)$（命题 6.9）。只剩下常数收紧与非单位代价族 |
| **O3** | 无界宽度区的 $\varepsilon$-商算法（相对误差 $2^{-O(\log n)}$，规模 poly）？ | **已否定闭合（Rev.3）**：命题 8.13——相对误差 $\delta<1/(2(n+1))$ 的 poly 时间商蕴含 $\mathrm P=\mathrm{NP}$；且规模读法退化（例 D：树宽不是驱动参数） |

**Rev.2 已关闭的**：H1′-S（推论 8.4：已定，不是猜想）、H1′-D 的 $w=O(1)$ 情形（定理 8.7）、例 B 的 $\varepsilon$-商最优值（命题 6.5′）、定理 7.3 的 SETH/SCC 条件加强（命题 8.10）、有界宽度区的 (P1)+(P2)（推论 8.8）。
**Rev.3 关闭的**：O1（推论 6.8 + 命题 6.9）、O3（命题 8.13）、O5 的图型单目标类（命题 8.14）。
**仍然开放的**：O2（$w$ 无界时的编译）、O4（双模拟载体在有界宽度下的指数下界）、O5 的一般情形（$|B_r|$ 无界或 $g\ge2$）、O3 的绝对 $\varepsilon\ge1$ 读法（`[缺口]`），以及 Q6 整体的无界权重区。

### 8.4 O1 / O3 / O5 的第三轮对账（Rev.3）

**命题 8.13（O3 的否定闭合：相对误差商不可算；树宽不是驱动参数）**
1. （算法读法）设 $\mathcal T$ 为单位代价、$A_r=\varnothing$ 的单调系统（$r_j=(\varnothing,S_j,1)$），$G=J$，且该族覆盖 $J$（故所有 $V_J(S)<\infty$），于是 $V_J(S)\in\{0,\dots,n\}$。若存在多项式时间可算的 $\pi:\mathcal S_{\mathrm{st}}\to\mathcal Z$、$|\mathcal Z|=\operatorname{poly}(n,|\mathcal R|)$ 与 $\widehat V_J$ 使
$$|V_J(S)-\widehat V_J(\pi(S))|\le\delta\cdot(V_J(S)+1)\qquad(\forall S),\tag{8.4}$$
且 $\delta<1/(2(n+1))$，则 $\mathrm P=\mathrm{NP}$。把代价同乘 $W\in[1,2^{\operatorname{poly}(n)}]$（$V\in W\cdot\{0,\dots,n\}$）后同一结论成立（舍入到最近的 $W$ 的倍数即得精确值）。故在 $\mathrm P\ne\mathrm{NP}$ 下，无界宽度区不存在多项式时间、规模 poly、相对误差 $2^{-O(\log n)}=1/\operatorname{poly}(n)$ 的 $\varepsilon$-商；**O3 的目标不可达**。
2. （规模读法退化）存在一族 $\mathcal T^{\mathrm{wide}}_n$（$n$ 为（例 B 的）原子数，总原子数 $n+\lceil n/2\rceil$）使 $|\mathcal G|=1$、$w(H(\mathcal T^{\mathrm{wide}}_n))\ge\lceil n/2\rceil-1$，而 $c(\mathcal G)=2^n$ 且 $V_J$ 的值域为连续区间 $[0,2^n-1]$；故任何 $\varepsilon$-商（$\varepsilon<2^{n-2}$）需 $\ge\lceil2^n/(2\varepsilon+1)\rceil$ 类（与命题 6.5′ 同计数）。
3. 因此 O3 **没有“宽度特有的”内容**：$\varepsilon$-商的规模障碍（例 B，$w=0$）与可算性障碍（单位代价 $A_r=\varnothing$ 类，$w=\Theta(n)$）分别出现在谱的两端，二者都与宽度无关。

*证明*。1：由 (8.4)，$|\widehat V_J(\pi(S))-V_J(S)|\le\delta(n+1)<1/2$，且 $V_J$ 为整数，故 $\operatorname{round}(\widehat V_J(\pi(S)))=V_J(S)$；于是 $\pi$ 与 $\widehat V_J$ 给出多项式时间的精确算法，特别地算出 $V_J(\varnothing)$（最小集合覆盖数），与定理 7.3 矛盾（除非 $\mathrm P=\mathrm{NP}$）；乘 $W$ 后 $|\widehat V-V|\le\delta(Wn+W)<W/2$，舍入到 $W$ 的倍数同样得精确值。
2：**构造 8.14（例 D）**：取例 B（定理 6.2：$r_i=(\varnothing,\{x_i\},2^{i-1})$，$G=J$），再加 $q=\lceil n/2\rceil$ 个新原子 $Y=\{y_1,\dots,y_q\}$ 与 $q$ 条规则 $s_t=(Y\setminus\{y_t\},\{y_t\},M)$（$t=1..q$），$M>n\cdot2^{n-1}$。因例 B 的规则集从任何 $S$ 以总代价 $\le n2^{n-1}<M$ 达成 $J$，而任何用到某条 $s_t$ 的序列代价 $\ge M$，故这些规则从不被最优序列使用：$V_J$ 与 $c=2^n$ 完全不变（值域 $[0,2^n-1]$ 由定理 6.2），但交互超图原图上 $Y$ 是 $q$-团，故 $w\ge q-1$。类数下界由定理 6.5(2)/命题 6.5′ 的同一计数（同一类中任意两值之差 $\le2\varepsilon$）。∎

**评注 8.13′** （i）本命题的增量小（把命题 7.5 的绝对误差 $<1$ 改写为相对 $\delta<1/(2(n+1))$），但正是 O3 所问的形式（相对误差 $2^{-O(\log n)}$）。（ii）O3 的“纯存在”读法在这些类上**平凡为正**：单位代价类的最粗商 $\le n+2$ 类（定理 3.2），$\varepsilon=0$ 即达标——这恰好说明 O3 的全部内容在可算性上。（iii）**未定**的读法：绝对 $\varepsilon\ge1$（此时命题 7.5 的舍入论证失效，不蕴含精确），本文不覆盖，标 `[缺口]`。

**命题 8.14（O5 在受限类上的闭式：$|A_r|\le1$、$|B_r|=1$、单目标）** 设 $|A_r|\le1$、$|B_r|=1$ 对所有 $r\in\mathcal R$（称“图型系统”），$\mathcal G=\{G\}$ 为单目标且 $G=\{x_*\}$。令 $\mathcal D$ 为顶点集 $J\cup\{\bot\}$ 的有向图：$A_r=\{a\}$、$B_r=\{b\}$ 给边 $a\to b$（权 $c_r$），$A_r=\varnothing$、$B_r=\{b\}$ 给边 $\bot\to b$；重边取最小权。记 $d(v)$ 为 $v$ 到 $x_*$ 的最短路（不可达为 $\infty$），$d(x_*)=0$。则
1. $V_{\{x_*\}}(S)=\min\{d(\bot),\min_{a\in S}d(a)\}$ 对所有 $S\subseteq J$；
2. $c(\{x_*\})=|\{d(\bot)\}\cup\{\min(d(\bot),d(a)):a\in J\}|\le n+1$；
3. $c$ 与最粗商 $\pi^\ast(S)=\min\{d(\bot),\min_{a\in S}d(a)\}$ 可在 $O(n^2+|\mathcal R|)$ 时间算出（$J\cup\{\bot\}$ 上反向 Dijkstra），故 O5 在该受限类上闭合。

*证明*。1：$|B_r|=1$ 使每次执行只加入一个原子，$|A_r|\le1$ 使该原子只需一个前提，故一条执行序列恰对应 $\mathcal D$ 中一条有向路（起点是 $S$ 中某原子，或 $\bot$ 若用到 $A_r=\varnothing$ 的规则），代价即路权之和；反之每条有向路可按序执行（正代价使最短路可取简单路，故每条规则至多用一次，与 $B_r\not\subseteq A_r$ 一致，因 $A_r=\{a\},B_r=\{b\}$ 时 $a\ne b$）。取 min 得 (1)。2：由 (1)，$\Phi$ 的像即该集合。3：由 (1)(2) 与最短路算法。∎

**评注 8.14′** （i）与定理 7.3 不矛盾：那里 $|B_r|$ 无界（$r_j=(\varnothing,S_j,1)$）且 $G=J$（非单原子）；本命题的两条限制正是打断集合覆盖编码的地方。两条合起来把 O5 的“难”定位到“$|B_r|$ 无界或目标非单原子”。（ii）E7 的 `dirpath_onegoal` 行是本命题的解析实例（$d(x_i)=n-i$、$d(\bot)=\infty$，得 $c=n+1$）；E9c 在随机有向图（含 $\bot$ 规则与不含两类）上 8/8 行 $c$ 与 8/8 行值函数逐状态对账。（iii）$g\ge2$ 的同一类：$\Phi_{\mathcal G}(S)=\big(\min_{a\in S\cup\{\bot\}}d_j(a)\big)_j$ 是向量族 $\{v_a=(d_j(a))_j\}$ 的逐坐标 min 闭包元素，$c$ 即该闭包大小；本文未给多项式算法（闭包可有多大未定），标 `[缺口]`。（iv）单前置单效果片段本身是 STRIPS 的旧对象（[28]）；本命题的新意只在“把 O5 的精确 $c$ 在该片段化成 Dijkstra”这一步。

---

## 9. 相关工作与最强反驳

### 9.1 真正相关

1. **双模拟 / 行为等价**：Park [12]、Milner [13] 为无标号/标号转移系统的最大双模拟；Larsen–Skou [38] 把双模拟推到概率/加权情形。本文的 $\approx_{\mathcal G}$ 是"规则匹配型、代价保持、目标参数化"的加权双模拟变体；定理 4.1、4.2 的证明结构与这些工作同构（我们只在 claims 里承认这一点的**形式同构**）。
2. **DFA 最小化与划分精化**：Myhill–Nerode 理论（Nerode [21]）给出语言等价商的最小性；Hopcroft [14]、Paige–Tarjan [15] 给出 $O(m\log n)$ 的划分精化。定理 3.1 是"值剖面商"版本的 Myhill–Nerode；命题 4.3 是划分精化的加权多重集版本。**差别**：DFA 最小化的最小商**总是**可多项式算出的（因为语言等价可判定），本文证明在本设定下最小商的构造 NP-困难（定理 7.3）——这是把自动机最小化类比照搬会得到的错误预期。
3. **状态抽象与模型最小化**：Dean–Givan [16] 的 MDP 模型最小化、Li–Walsh–Littman [17] 的 MDP 状态抽象统一理论、Givan–Dean–Greig [18] 的等价关系分类。它们通常固定目标/值函数（对所有策略或所有目标），而本文的 $\sim_{\mathcal G}$ 随 $\mathcal G$ 变化，且把 $|\mathcal G|$ 与值域大小作为显式参数写进预算（定理 3.2）。Girard–Pappas [25] 的近似度量（approximate bisimulation）是定理 6.5 的邻居：$\varepsilon$-商可看作近似度量为 $\varepsilon$ 的商，本文额外的内容是**下界紧性**。
4. **抽象解释**：Cousot–Cousot [19] 的 $\alpha/\gamma$ 框架。本文的 $\pi$ 可视为"无误差要求的抽象映射"：没有格结构、没有单调性要求、不要求上近似，而是要求**值精确**（定理 3.1）；近似版（定理 6.5）才回到抽象解释的"有误差界的可靠抽象"。差别在"可靠"与"精确"的方向不同。
5. **符号状态表示与知识编译**：BDD/OBDD [20]、符号模型检验 [26]、知识编译地图 [27]。这是"结构化描述"真正成功的工程范式：它正是命题 3.5 所说的"类数下界不约束描述长度"的方向——例 B 的 $2^n$ 类值函数在决策图/算术电路下有 $O(n)$ 描述。Q6-H1′ 的表示类 $\mathcal L$ 就是这类语言（加上树分解因子化）。
6. **启发式搜索与按需展开**：A* [1]、IDA* [2]、模式数据库 [3]（启发式的系统处理见 Pearl [32]）。它们减少"求值/展开"而非"表示规模"；P6 的 E2（$n=16$ 按需展开 720×）与本文定理 7.2（投影商）是同一思想的两种形式化。
7. **因子化 MDP 与符号规划**：Boutilier–Dearden–Goldszmidt [4]；Fikes–Nilsson [28] 的 STRIPS（本文规则 $r=(A_r,B_r,c_r)$ 与 STRIPS 的 pre/add 同构）；把规划编码为可满足性求解见 Kautz–Selman [34]。规划复杂性：Bylander [5] 证明 STRIPS 规划 NP-困难（我们的定理 7.3 是它在"$A_r=\varnothing$、单位代价、单目标"这个更弱设定下的特例，因而更锋利）；集合覆盖 NP-完全性 [22]（教科书条目 [35]）与不可近似性 [24]。
8. **树宽**：Arnborg–Corneil–Proskurowski [23]（树宽计算 NP-困难），是猜想 8.2 中"$w$ 可判定但难算"的依据。
9. **MDL/Kolmogorov**：Rissanen [10]、Li–Vitányi [11]。命题 3.5 与描述长度 $K_{\mathcal L}$ 属此列；但本文**没有**给出任何关于 $K_{\mathcal L}$ 的新下界（诚实标注 `[缺口]`）。

### 9.2 表面相似、必须区分

- **"压缩=最小自动机"**：自动机最小化的对象是语言辨识器，最小性同时成立且可算；本文的最小性只在查表类成立，且构造 NP-困难（定理 7.3）、递推性另成条件（定理 4.4）。二者共享证明技术，不共享结论。
- **"$\pi$ 就是抽象解释的 $\alpha$"**：抽象解释的方向是"上近似可靠"（$\gamma(\alpha(S))\ni S$，且对性质上界保持）；本文主定理要求**精确**（$V_G=\widehat V_G\circ\pi$），近似版（定理 6.5）才与抽象解释同向，且此时我们给的是误差的**下界**（紧性），这是抽象解释框架通常不含的内容。
- **MDL 式压缩**：MDL 关心"最短描述+数据"的权衡（学习场景）；本文的 $c(\mathcal G)$ 与 $K_{\mathcal L}$ 是**给定** $(\mathcal T,\mathcal G)$ 后的表示复杂度，不涉及数据拟合；两者只在"描述长度"一词上重叠。
- **因果/统计压缩**：Q3 的 XOR 障碍（两两统计不足以表示高阶/parity 约束，见 [9][29][30]）说明"记录两两统计"不足以压缩高阶约束；本文的压缩等价 $\sim_{\mathcal G}$ 由值函数定义，自动保留所有高阶信息（因为 $V_G$ 本身由完整规则系统算出）。因此本文不重复 Q3 的论证，只把 Q3 的结论在压缩层表述为推论 3.3 的 (E1)/(E2) 通道。

### 9.3 本文增量（诚实清单）

**新的、可判定的定理**：定理 3.1(iv)（唯一性）、推论 3.3(2)（定量守恒律 $\log_2c\le|\mathcal G|\log_2(nC_{\max}+2)$）、命题 3.5（查表下界不约束描述）、定理 4.4（最粗商可递推 $\iff$ 行为=双模拟）、定理 5.1（相异代价指数分离，可证且不在三通道内）、定理 6.3（$k=3n$ 饱和，把 P6-H2 猜想在此族上证成）、定理 6.5(2)（$\varepsilon$-商紧性下界）、定理 7.2（投影商 poly 可算）、定理 7.3（最粗商构造 NP-困难）、命题 7.5（无小误差近似）、定理 7.6（三难）。

**第二轮新增的定理/命题**：命题 6.5′（例 B 上 $\varepsilon$-商最优类数 $\lceil2^n/(2\varepsilon+1)\rceil$）、定理 8.3（路径族反例：$w=1,C_{\max}=1,d\le2$ 而 $c=2^n$）、推论 8.4（H1′-S 已定：规模版为命题）、引理 8.6（分层证书精确性）、定理 8.7（**编译定理**：$w=O(1)$ 时 $V_G$ 可 poly 求值且 $K_{\mathcal L}=n^{O(w)}$）、推论 8.8（定理 7.3 必靠无界树宽；有界宽度区 (P1)+(P2) 兼得）、命题 8.9（$\le$-可实现性 poly 判定 $+$ Pareto 前沿）、命题 8.10（SETH/SCC 条件下界）。

**第三轮（Rev.3）新增的定理/命题**：引理 6.6（单核向量被杀伤概率 $\binom ta2^{-t}$ 与中心二项式界）、定理 6.7（**核向量联合界**：把饱和阈值的充分条件从 $3n$ 改进到 $\lceil9n/\log_2n\rceil+1$，与定理 3.2 的计数下界一起得 $\Theta(n/\log n)$）、推论 6.8（O1 闭合；P6 的 Q6-H2 猜想成立）、命题 6.9（两区段：$1-2^{-n}$ 级阈值 $=n+2\log_2n+\Theta(1)$，下界用 Paley–Zygmund 构造性）、命题 8.13（**O3 否定闭合**：相对误差 $\delta<1/(2(n+1))$ 的 poly 时间商 $\Rightarrow\mathrm P=\mathrm{NP}$；构造 8.14/例 D：树宽不是 $\varepsilon$-压缩的驱动参数）、命题 8.14（**O5 受限类闭式**：图型 + 单目标时 $c=|\{d(\bot)\}\cup\{\min(d(\bot),d(a))\}|$，$O(n^2+|\mathcal R|)$ 可算）。

**不是新的**：定理 3.1(i)–(iii)（P6/C-P6-13 已有）、定理 3.2（C-P6-14）、定理 4.1–4.3（C-P6-15 的形式部分）、命题 3.4（C-P6-16）、例 A/B（C-P6-17）、$\varepsilon$-商上界（C-P6-17）、$\approx$ 与划分精化的技术（Park/Milner/Larsen–Skou/Hopcroft/Paige–Tarjan）。这些我们只做**重述、加强或读数复现**，不声称新颖。Rev.3 的增量亦须诚实限定：引理 6.6 的两个不等式是标准的（Vandermonde $+$ 中心二项式）；命题 8.13 只是命题 7.5 的相对误差改写；命题 8.14 的单前置单效果片段是 [28] 的旧对象（只是把 O5 的精确 $c$ 在该片段化成 Dijkstra）。

### 9.4 显式回应最强反驳："这只是自动机最小化/抽象解释的重述"

**反驳的强形式**：本文的三条主定理分别对应 (a) Myhill–Nerode 最小性（定理 3.1）、(b) 双模拟商/抽象解释的可靠抽象（定理 4.1–4.2）、(c) 信息论计数（定理 3.2）；其余都是推论，因此 P8 没有新内容。

**回应**（先作让步，再给三层实质差别）：

1. **让步**：定理 3.1(i)–(iii) 与 4.1–4.2 的证明技术确实与已有工作同构，我们在 claims 中把这两条标为"重述/形式同构"（C-P8-02 的 (i)–(iii) 部分）。若评审要求把"新意"只算作**已有工作无法直接推出**的命题，我们接受把这两条从新颖性清单删除。
2. **第一层实质差别：最小性可算，可递推性未必（定理 4.4 + 定理 7.3）**。自动机最小化定理的力量来自"最小商**总是**可算的"：Nerode 等价由语言成员关系判定，从而最小化多项式可做。本文证明在本设定里三点被**拆开**：（a）最小商可算性失败：定理 7.3（NP-困难，尽管类数 $O(n)$、$C_{\max}=1$、$|\mathcal G|=1$）；（b）最小商可递推性失败：定理 4.4 + 定理 5.1（指数级差距，$C_{\max}=n$、$|\mathcal G|=1$、树宽 $0$）；（c）可算+可递推（投影商、双模拟商）但规模指数级次优（定理 7.2，读数 E1/E4）。这些不是抽象解释或 DFA 最小化的推论：它们的结论方向相反（那里"最小性好、可算、可信"，这里三者互相牵制）。我们把它组织成"三难"（定理 7.6）。
3. **第二层实质差别：目标族与数值精度的参数化（定理 3.2、推论 3.3、例 B/C）**。自动机最小化没有"输出值精度"这一维。本文证明 $\log_2c\le|\mathcal G|\log_2(nC_{\max}+2)$，从而把"何时不可压缩"化归为三条通道，并且**在两条通道上给出紧的实例**（例 A $c=|\mathcal G|$；例 B $c=2^n$ 由 $n$ 位权重驱动；定理 6.3 说明目标个数 $3n$ 足够饱和）。特别地，"单目标必压缩"的直觉被 (E2) 反驳；"有界权重必压缩"的直觉被 (E1) 反驳。这类"参数化预算 + 三通道紧性"的陈述在最小化/抽象解释文献里没有标准对应物。
4. **第三层实质差别：描述类与查表类的分离（命题 3.5）**。抽象解释的最小性是在固定抽象格上谈的；本文证明在同一实例上"表规模 $2^n$"与"描述长度 $O(n)$"可以并存，因此 Q6 的恰当问法必须显式给出表示类 $\mathcal L$（§8.1）。若不做这个区分，Q6 会被例 B 同时"平凡否证"和"平凡证实"——这是一个方法论上的纠正，且直接改写了 P6 的 Q6-struct 提法（C-P8-13）。

**结论**：我们接受"框架以已有工具为主"的定位，但认为"最小性/可算性/递推性的三方分离 + 参数化信息预算 + 描述类与查表类的分离"是已有结果无法直接推出的三组命题，且它们都可判定、可证伪（判据见 `experiments/p8-compression-formal.md` §2）。若评审仍认为不够，我们建议把 P8 的定位改为"对 P6 的 Q6 的精确化与边界刻画"，而非独立理论贡献。

---

## 10. 实验：设计与读数

实验设计 `experiments/p8-compression-formal.md` 给出假设 H1–H6（第二轮追加 H7/H8）与可执行判据 J1–J7（追加 J8/J9）、规格、证伪条件与运行前预期；第三轮的假设 H9–H12 与判据 J10–J13 在 `experiments/p8-e9-open-problems.md`（同一格式：规格、证伪条件、运行前预期、读数）；读数 `experiments/p8-results.md`（原型 `experiments/p8_proto/`，零依赖 Rust，单次运行 1.06–1.44 s：E1–E6 约 1.06–1.26 s，含 E7/E8 仍约 1.06–1.26 s，含 E9 为 1.26–1.44 s；等价于 `CARGO_TARGET_DIR=$HOME/build/p8b-target cargo build --release --offline` 后执行）。全部九个实验（E1–E9）均为**判据实验**（检验定义自洽、定理/命题在上述有限实例上逐项吻合），不是性能基准。

| 实验 | 系统 | 关键读数 | 对应定理 | 判定 |
| --- | --- | --- | --- | --- |
| E1 | 相异代价 $r_i=(\varnothing,\{x_i\},i)$，$n\le12$ | $c=11,16,22,\dots,79=n(n+1)/2+1$；双模拟商 $=2^n$；值保持 true | 定理 5.1 | 9/9 吻合 |
| E2 | 独立单位 + $k$ 随机目标（30 试验/组，$n=8,10,12$） | $k=3n$ 饱和 90/90；$k=n$ 饱和 0.63/0.87/0.90；$k=1$ 均值 $\le n+1$ | 定理 6.3、3.2 | 通过 |
| E3 | 超递增 $2^{i-1}$，$n=14,16$ | $n=14,\varepsilon=2^{10}$：16 类（下界 8、上界 114），误差 1023；$\varepsilon=2^{12}$：4 类 | 定理 6.5、6.2 | 通过 |
| E4 | 投影商 | 单群 $n=12$：4096 类 vs 最粗 13 类；链式块 $|R|=6$ 与 $n$ 无关；全状态投影等式 true | 定理 7.2 | 通过 |
| E5 | 随机系统 $n\le14$，$|\mathcal G|\in\{1,2\}$ | 行为商 6–136 类，双模拟商 744–14000 类（$|\mathcal G|=1$ 时比值 82.7–1391.6，$|\mathcal G|=2$ 时 13.7–184.2），值保持 true | 定理 4.1–4.4 | 18/18 |
| E6 | 集合覆盖型 | $|\operatorname{Im}V_J|\le n+1$，$V_J(\varnothing)=2,3,3$ | 定理 7.3、3.2 | 通过 |
| E7（第二轮） | 低树宽/有界权重族（路径/梳/星/有向路径/独立原子） | 路径 + 单原子目标族：$c=2^n$（$64,256,1024,4096$）；梳形 $w=1$、$g=1$：$c=k+2$ 而 $|\mathcal S/{\approx}|=15,52,167,508,1469,4096$；星形 $|\mathcal S/{\approx}|=2k$；min-fill 树宽上界均 $=1$（独立原子族 $=0$） | 定理 8.3、推论 8.4、评注 8.11 | 24/24 $c$ 逐项吻合 |
| E8（第二轮） | 例 B $\varepsilon$-商的最优构造 vs 分桶 | $n=14,\varepsilon=2^{10}$：分桶 16、贪心最优 8、$\lceil2^n/(2\varepsilon+1)\rceil=8$；5/5 行 贪心 $=$ 下界 且 分桶 $=2\times$ 最优 | 命题 6.5′、定理 6.5 | 通过 |
| E9（第三轮） | O1/O5 判据：$U(n,k)$ 的精确求和、两种阈值、与 E2 饱和率对照、图型类闭式、引理 6.6 | $k_{\rm half}\log_2n/n=3.38,3.32,3.29,\dots,3.14$（$n=8..48$）与 $2\max_\beta[H(\beta)+\beta]=3.17$ 一致；$k_{\exp}$ 与 $n+2\log_2n$ 差 $\le1$（11/11）；$U(12,12)=0.122$ vs 实测失败率 $0.10$；图型类 8/8 行 $c$ 与 $V$ 对账 | 定理 6.7、推论 6.8、命题 6.9、8.14 | J10–J13 全部通过 |

**与 P6 探路稿的对照**：E3 的 $n=14,\varepsilon=2^{10}$ 行给出 $16384\to16$、误差 $1023$，与 `q6_proto` 的 `q6_impossibility.tsv` 逐位一致（[40]）（独立重写的原型复现旧读数）；E5 把 P6 的 $n\le10$ 扩到 $n\le14$（比值从 $\sim10^2$ 增到 $\sim10^3$）；E1/E4/E6 为第一轮新实验（P6 未做）；E7/E8 为第二轮新实验（E7 是“树宽族实测”这一旧缺口/待做的首个回应，仍只到 $n\le14$）。**回归**：第二轮重跑后 E1–E6 的全部读数逐位不变（`p8_proto/results-实验数据/round1_p8_results.json` 存档对照）。

**判据结果**：J1–J7 全部通过（无判据失败）；第二轮新增 J8（E7 的 $c$ 逐项吻合且 $w_{\mathrm{ub}}\ge1$）、J9（E8 的贪心 $=\lceil2^n/(2\varepsilon+1)\rceil$ 且 分桶 $\ge$ 贪心 $\ge$ 下界）亦全部通过；第三轮新增 J10（18/18 行 实测饱和率 $\ge1-U$，且阈值常数在 $[1,9]$ 内）、J11（常数 $\approx3.17$）、J12（$k_{\exp}$ 与 $\lceil n+2\log_2n\rceil$ 差 $\le1$）、J13（E9c 闭式 8/8 与 E9d 引理校验）全部通过（合计 J1–J13）。“应当报警”的情形（E1 上双模拟商 $<2^n$、E2 上 $k=3n$ 未饱和、E9b 上实测饱和率 $<1-U$、E9c 上闭式不吻合）均未出现。**未做的**：E9b/E9c 仍只到 $n\le12$（E9a 解析求和到 $n=48$）；与外部 BDD/规划器对照；非单调/概率规则；**把定理 8.7 的分桶消元 DP 真正实现出来并与 $c$ 对账**（E7 只统计实例参数与商的大小，没有建立树分解 DP）；$g$ 较大（$g=n$）时的树宽族未跑。**回归**：第三轮重跑后 E1–E8 九段读数逐字符不变（`p8_proto/results-实验数据/round2_p8_results.json` 存档对照）；E9b 的饱和次数与 E2 逐位一致（同种子方案）。

---

## 11. 局限与开放问题

**局限**：
1. **规则类窄**：单调、确定、常数正代价、整数代价。状态相关代价、随机/对抗、删除/否定、概率观测都未覆盖；$\approx_{\mathcal G}$ 与划分精化需重做（P6 §6.5 的限制同样适用）。
2. **理论是"边界"而非"算法"**：定理 3.1、3.2、5.1、6.3、6.5 都是信息/结构层；给算法的第一轮只有定理 7.2（投影商，poly 但可能指数规模），第二轮增加定理 8.7（$w=O(1)$ 时的 poly 编译）与命题 8.9（$\le$-可实现性判定）。无界宽度区仍只以负结果刻画（§8）。
3. **树宽参数只做到 $w=O(1)$**：定理 8.7 的复杂度指数是 $w+1$，故对 $w=O(\log n)$ 或 $w=\operatorname{poly}$ 没有说法（O2）。被否证的只是"规模版"（定理 8.3），而"描述版"的证明把困难推到"必须显式指定表示类 $\mathcal L$"与"必须允许 $n^{O(w)}$ 而非 $n^{O(1)}$ 规模"两点上；这两点是否可改进，本文没有进展。
4. **载体问题未证**：评注 8.11 只用读数（E7）表明双模拟商在有界宽度 + 有界权重 + 单目标下可以指数增长，形式下界 $|\mathcal S_{\mathrm{st}}/\approx|\ge2^{\Omega(n)}$ 未证（O4），故"$\approx_{\mathcal G}$ 不能当 H1′-D 的载体"目前只是强证据而非定理。
5. **精确 $c$ 的计算：只在受限类做了，一般情形未做**：命题 8.9 只给出 $\le$-方向（Pareto 前沿）的 poly 判定；Rev.3 的命题 8.14 给出图型（$|A_r|\le1$、$|B_r|=1$）+ 单目标类的闭式，但精确的 $c(\mathcal G)=|\operatorname{Im}\Phi_{\mathcal G}|$ 在一般情形需判定 $\exists S:\Phi(S)=v$（含一个全称条件），仍开放（O5）。
6. **O1 的常数未优化、且只对独立单位代价族**：推论 6.8 的界是 $n/\log_2(n+1)\le k^*(n)\le\lceil9n/\log_2n\rceil+1$，下界仅用计数（未用概率结构）、上界未优化（E9 读数显示实际常数 $\approx3.2$，而证明用的是 9）；$C_{\max}>1$ 的非单位代价族上阈值形式未定。
7. **O3 的否定只比命题 7.5 强一步**：命题 8.13 把"绝对误差 $<1$（相对 $<1/n$）"改写成"相对 $\delta<1/(2(n+1))$"，增量是小的；真正的新意是它恰好就是 O3 所问的形式，且配上了"树宽不是驱动参数"的反例（例 D）。绝对 $\varepsilon\ge1$ 的读法未定。
8. **权重无界时定理 3.2 退化，但定理 8.7 不受影响**：定理 3.2 依赖整数有界代价；若放开到任意实数权重，$C_{\max}$ 失去意义，(3.1) 的 $(nC_{\max}+2)^{|\mathcal G|}$ 界失效（定理 8.7 对 $w=O(1)$ **不依赖 $C_{\max}$ 有界**，这是第二轮的一个副产品：有界宽度下即使权重是任意大整数也可 poly 编译），只剩常界 $c\le\min(|\mathcal S_{\mathrm{st}}|,\prod_G|\operatorname{Im}V_G|)$（例 B 表明后者可在 $|\mathcal G|=1$ 时达到 $2^n$）。
7. **文献**：`[待核实]` 项 2 条（Kautz–Selman 1992 会议论文、Garey–Johnson 1979 教科书），均为 Crossref 未收录条目且不承担论证；Crossref 核实并给 DOI 的条目 35 条（第二轮新增 [41] Cygan 等 2016），Rev.3 未新增文献；仓库文档 4 条（`refs.md`）。

**开放问题**（按优先级；与 §8.3 一致）：
1. **O2（Q6-H1′ 的宽度：$w=O(1)$ 已证）**：$w=O(\log n)$ 或 $w=\operatorname{poly}$ 时是否仍存在 $n^{O(w)}$ 的因子化精确描述与 poly 时间编译？$w=O(1)$ 已由定理 8.7 证明（故本节第一轮版本的 O2 已关闭一半）。
2. **O4（载体下界）**：见 §8.3；E7 的梳形族读数仍只作证据。
3. **O5（精确 $c$，一般情形）**：Rev.3 已把图型单目标类闭合（命题 8.14），但 $|B_r|$ 无界或 $g\ge2$ 的情形仍开放（$g\ge2$ 时 $c$ 是向量族 $\{v_a\}$ 的逐坐标 min 闭包大小，本文未定其复杂度）。
4. **O3 的残余**：绝对 $\varepsilon\ge1$ 的读法未定（`[缺口]`）；相对 $\delta<1/(2(n+1))$ 的 poly 时间商已被命题 8.13 否定（除非 P=NP）。
5. **O1 的残余（小的）**：阈值常数在 $[1,9]$ 内的收紧（读数暗示 $\approx3.2$）；$C_{\max}>1$ 的族上阈值形式。O1 的"字面问题"已由定理 3.2 确定性关闭。
6. **加权/状态相关代价**：$\approx_{\mathcal G}$ 与 $\sim_{\mathcal G}$ 的定义、商上 Bellman 与划分精化在状态相关代价下需 $c_r(S)$ 的多重集签名；定理 4.1 的模拟论证需重新检查（代价匹配在 $S'\approx S$ 时是否保持）。
7. **与 P6 其它结果合流**：把 $\Delta d$、$\mathcal J(M)$（P6 §8）与本文的 $c(\mathcal G)$、$K_{\mathcal L}$ 放进同一联合目标：缓存/宏规则改变的是 $K_{\mathcal L}$ 还是 $c$？（猜想：只改变实现复杂度，不改变 $c$；这需要证明。）
8. **算法侧的归约（第二轮部分完成）**：定理 7.3 已被加强为 SETH 下的 $2^{\varepsilon|\mathcal R|}$ 与 SCC 下的 $2^{(1-o(1))|J|}$（命题 8.10）；真正的 $2^{o(n)}$ 无条件下界仍未做，标 `[缺口]`。

---

## 12. 结论

本文把 P6 的 Q6 探路稿落成一份可检验的正式论文：

- **信息层给出精确答案**：最粗精确压缩恒为值剖面商（定理 3.1，含唯一性），答案信息预算是 $\log_2c\le|\mathcal G|\log_2(nC_{\max}+2)$（定理 3.2 + 推论 3.3），因此指数不可压缩必居"指数多目标/指数值域/二者折中"三通道之一，且三通道各有紧实例（例 A $2^b$、例 B $2^n$、定理 6.3 的 $k=3n$ 饱和）。
- **结构层给出精确分裂**：双模拟商值保持、商上 Bellman 唯一、划分精化可算（定理 4.1–4.3），但"最粗商可递推 $\iff$ 行为商=双模拟商"（定理 4.4），而相异代价族上这一等式指数级失败（定理 5.1：$n(n+1)/2+1$ 类对 $2^n$ 类，$C_{\max}=n$、$|\mathcal G|=1$、树宽 0）。
- **近似层给出紧的塌缩（第二轮已精确）**：$\varepsilon$-商上界 $\prod_G(\lceil nC_{\max}/\varepsilon\rceil+1)$，例 B 上 $\ge\lceil(2^n-1)/(2\varepsilon+1)\rceil$（定理 6.5），第二轮把它升级为**精确**值 $c_\varepsilon^{\mathrm{opt}}=\lceil2^n/(2\varepsilon+1)\rceil$（命题 6.5′，贪心区间划分可达），$n=14,\varepsilon=2^{10}$ 时 $16384\to16$（误差 1023；最优为 8 类），与既有读数逐位一致。
- **算法层给出分离**：最粗商的构造在单位代价 $A_r=\varnothing$ 族上 NP-困难（定理 7.3），尽管类数只有 $O(n)$；投影商 poly 可算但规模可指数级次优（定理 7.2）。
- **由此提出三难**（定理 7.6）：规模最小、poly 可算、结构可递推三者一般不可同时保证，三条失败路径各有显式族，可独立证伪。
- **并诚实重定位 Q6**：有界权重 + $O(1)$ 目标时"规模"已经 poly（定理 3.2），故 Q6-struct 的非平凡内容是"poly 时间编译 + 因子化描述"。
- **第二轮把 Q6-struct 对账清楚**：规模版是命题不是猜想（路径族反例 $w=1,C_{\max}=1,d\le2,c=2^n$，定理 8.3；$g=O(w)$ 时又平凡成立，推论 8.4）；**描述/编译版已证**（分层证书 + 好树分解分桶消元，定理 8.7：$w=O(1)$ 时 $V_G$ 可 poly 求值、$K_{\mathcal L}(V_G)=n^{O(w)}$、可 poly 编译，不需要规则度与权重的有界性）。副产品：定理 7.3 的困难性必靠无界树宽（推论 8.8），SETH/SCC 条件下界 $2^{\varepsilon|\mathcal R|}$ / $2^{(1-o(1))|J|}$（命题 8.10），候选剖面的 $\le$-可实现性与 Pareto 前沿可 poly 判定（命题 8.9）。
- **第三轮（Rev.3）关闭了开放清单的三条**：**O1** —— 核向量联合界（定理 6.7）把饱和阈值定到 $\Theta(n/\log n)$（推论 6.8），P6 的 Q6-H2 猜想成立；失败概率有两区段（命题 6.9：$1-2^{-n}$ 级阈值另为 $n+2\log_2n+\Theta(1)$）。**O3** —— 相对误差 $\delta<1/(2(n+1))$ 的 poly 时间商蕴含 $\mathrm P=\mathrm{NP}$（命题 8.13），且例 D 把树宽推到 $\Theta(n)$ 而不改 $c$，故树宽不是 $\varepsilon$-压缩的驱动参数。**O5 的受限类** —— 图型（$|A_r|\le1$、$|B_r|=1$）+ 单目标时 $c$ 有闭式且 $O(n^2+|\mathcal R|)$ 可算（命题 8.14）。
- **仍然开放的**：$w$ 无界时的编译（O2）、双模拟载体在有界宽度下的指数下界（O4）、精确 $c(\mathcal G)$ 的一般情形（O5，$|B_r|$ 无界或 $g\ge2$）、O1 的常数收紧（$[1,9]$）、O3 的绝对 $\varepsilon\ge1$ 读法（`[缺口]`）。
- **方法论纠正**：类数下界不约束结构化描述长度（命题 3.5），故 Q6 必须显式给定表示类；否则例 B 会同时"平凡否证"与"平凡证实"它。

一句话：**Q6 的信息层已被闭合；第二轮把结构层的猜想部分证成、部分否证——"低树宽（$w=O(1)$）下能否 poly 时间编译出因子化精确描述"的答案是肯定的（定理 8.7），代价是把"结构可递推"的载体从双模拟商换成树分解上的分桶消元程序；第三轮又把三条开放问题关闭——饱和阈值是 $\Theta(n/\log n)$（O1，定理 6.7）、无界宽度区的近似商被否定（O3，命题 8.13）、精确 $c$ 在图型单目标类有闭式（O5，命题 8.14）；剩下的核心问题变成"树宽能放宽到多快"（O2）与"双模拟载体的指数下界"（O4）。**

---

## 附录 A 记号表

| 记号 | 含义 | 首见 |
| --- | --- | --- |
| $\mathcal T=(\mathcal R,J)$ | 规则系统；$J$ 有限原子集、$n=|J|$、$\mathcal R$ 有限规则集 | 定义 2.1 |
| $r=(A_r,B_r,c_r)$ | 规则：前置、新增差量、正代价；$B_r\not\subseteq A_r$ | 定义 2.1 |
| $\mathcal S_{\mathrm{st}}=2^J$ | 状态空间（知识状态集） | 定义 2.2 |
| $\mathcal A(S)$ | 在 $S$ 可执行的规则集 | 定义 2.2 |
| $\mathcal G\subseteq2^J$ | 目标族（研究范围内的目标集合） | 定义 2.3 |
| $V_G$ | 目标 $G$ 的值函数（Bellman 最小代价） | 定义 2.3 |
| $(\pi,\{\widehat V_G\})$ | 精确压缩（压缩映射 + 商上值函数） | 定义 2.5 |
| $\Phi_{\mathcal G}$ | 值剖面映射 $S\mapsto(V_G(S))_{G\in\mathcal G}$ | 定义 2.6 |
| $\sim_{\mathcal G}$、$c(\mathcal G)$ | 行为等价；值剖面商类数 $=|\!\operatorname{Im}\Phi_{\mathcal G}|$ | 定义 2.6 |
| $\approx_{\mathcal G}$ | 最粗目标兼容双模拟（结构等价） | 定义 2.7 |
| $\mathrm{Tr}_\pi(S)$ | 转移多重集 $\{(c_r,\pi(S\cup B_r))\}$ | 定义 2.8 |
| (S1)–(S3) | 结构可递推的三个条件 | 定义 2.8 |
| $K_{\mathcal L}(f)$ | 描述长度（表示类 $\mathcal L$ 下的最短编码位数） | 定义 2.9 |
| $R(G)$ | 目标相关原子闭包 | 定义 7.1 |
| $\pi_\varepsilon$ | $\varepsilon$-分桶商 | 定理 6.5 |
| $H(\mathcal T)$、$w$ | 交互超图与其树宽（原图树宽） | 定义 8.1 |
| $d$、$d(a)$ | 规则度：$a$ 参与的规则数，$d=\max_a d(a)$ | 定义 8.1 |
| $\mathsf C(S,G)$、$(x,y)$ | 分层证书：原子的获得等第 $x_a$、规则的用位 $y_r$ | 定义 8.5 |
| $\mathrm{sat}_a$ | DP 中的 (C3) 见证标志（沿原子的树做 OR 聚合） | 定理 8.7 |
| $\mathcal L_{\mathrm{DP}}$ | 树分解上的分桶消元程序（H1′-D 的表示类） | 定理 8.7 |
| $c_\varepsilon^{\mathrm{opt}}$ | 例 B 上最小 $\varepsilon$-精确压缩的类数 $=\lceil2^n/(2\varepsilon+1)\rceil$ | 命题 6.5′ |
| $B(t)=\binom t{\lfloor t/2\rfloor}$ | 中心二项式系数；$B(t)\le2^t/\sqrt t$（引理 6.6） | 引理 6.6 |
| $U(n,k)$ | 核向量联合界（定理 6.7(1)）；$\Pr[c<2^n]\le U(n,k)$ | 定理 6.7 |
| $k^*(n)$ | 饱和阈值 $\min\{k:\Pr[c=2^n]\ge1/2\}=\Theta(n/\log n)$ | 推论 6.8 |
| $k_{\mathrm{exp}}$ | $\min\{k:U(n,k)\le2^{-n}\}=n+2\log_2n+\Theta(1)$（命题 6.9；E9a 读数） | 命题 6.9 |
| $\delta$ | 相对误差（式 (8.4)）；$\delta<1/(2(n+1))$ 时商蕴含 $\mathrm P=\mathrm{NP}$ | 命题 8.13 |
| $\bot$、$d(v)$、$\mathcal D$ | 图型系统的虚拟起点、到 $x_*$ 的最短路、有向图 | 命题 8.14 |
| $F(v)$ | 候选剖面的 $\le$-可实现性谓词（poly 可判） | 命题 8.9 |

## 附录 B 声称—证据对照（摘要，完整见 `claims.md`）

| 声称 | 状态 | 证据 |
| --- | --- | --- |
| C-P8-02 最粗精确压缩=值剖面商（含唯一性） | 已证 | 定理 3.1；`p8_proto` E1 逐项吻合 |
| C-P8-03 信息预算与三通道 | 已证 | 定理 3.2、推论 3.3；E2（$k=1$ 均值 $\le n+1$） |
| C-P8-04 查表下界不约束描述 | 已证 | 命题 3.5（例 B 显式描述） |
| C-P8-05 商上 Bellman 与定理 4.4 | 已证 | 定理 4.1–4.4；E5（18/18 值保持；比值 82.7–1391.6） |
| C-P8-06 相异代价指数分离 | 已证 | 定理 5.1；E1（9/9 吻合） |
| C-P8-08 随机目标饱和 | 已证 | 定理 6.3；E2（$k=3n$ 饱和 90/90） |
| C-P8-09 $\varepsilon$-商界与紧性 | 已证 | 定理 6.5；E3（16 类、误差 1023） |
| C-P8-11 投影商 poly 可算 | 已证 | 定理 7.2；E4（全状态投影等式 true） |
| C-P8-12 最粗商 NP-困难 | 已证（归约） | 定理 7.3；E6（$|\operatorname{Im}V_J|\le n+1$） |
| C-P8-13 Q6-H1′ 猜想 | 猜想/开放 | §8.1；反例：定理 5.1、定理 6.2 |
| C-P8-14 Q6-alg | 部分已证 / 部分开放 | §8.2；定理 7.3、8.7、命题 8.10 |
| C-P8-16 H1′-S 被击穿 + 规模版为命题 | 已证 | 定理 8.3、推论 8.4；E7（路径族 $c=2^n$） |
| C-P8-17 分层证书精确性 | 已证 | 引理 8.6 |
| C-P8-18 编译定理（H1′-D） | 已证 | 定理 8.7（归约到 [33] 的分桶消元） |
| C-P8-19 有界宽度区 poly、7.3 必靠无界树宽 | 已证 | 推论 8.8、命题 8.9 |
| C-P8-20 SETH/SCC 条件下界 | 已证（条件性） | 命题 8.10；[41] |
| C-P8-21 $\varepsilon$-商最优类数 $\lceil2^n/(2\varepsilon+1)\rceil$ | 已证 + 读数 | 命题 6.5′；E8（5/5 行贪心=下界） |
| C-P8-22 原型 E7/E8 | 已证（可复现运行） | §10；`p8-results.md` §7–§8 |
| C-P8-23 O1 闭合（阈值 $\Theta(n/\log n)$） | 已证 + 读数 | §6.5 引理 6.6、定理 6.7、推论 6.8、命题 6.9；E9a/E9b/E9d |
| C-P8-24 O3 否定闭合 | 已证（归约 + 构造） | §8.4 命题 8.13、构造 8.14（例 D） |
| C-P8-25 O5 受限类闭式 | 已证 + 读数 | §8.4 命题 8.14；E9c（8/8）、E7（dirpath 行） |
| C-P8-26 原型 E9（E9a–E9d） | 已证（可复现运行） | §10；`p8-results.md` §9；`experiments/p8-e9-open-problems.md` |

## Rev 对齐注记

**Rev.2（第二轮修订）**：本轮的目标是把 P8 自陈的最大缺口（Q6-H1′ 完全未证、Q6-alg 只有负结果）推进到"一部分证、一部分否证"。具体改动：
1. §6.4 新增生成命题 6.5′（例 B 上 $\varepsilon$-商最优类数精确值）与评注 6.5″（$\varepsilon$ 与构造复杂度的权衡）。
2. §8 重写：定义 8.1 扩为"树宽 + 规则度"；猜想 8.2 拆为 H1′-S/H1′-D；新增定理 8.3（反例）、推论 8.4（规模版已定）、定义 8.5/引理 8.6（分层证书）、定理 8.7（编译定理）、推论 8.8、命题 8.9、命题 8.10、评注 8.11/8.12；§8.2、§8.3 的开放清单重排为 O1–O5。
3. 摘假如、§1.2 贡献表（C-P8-16..22）、§9.3 增量清单、§10 实验表（E7/E8）、§11 局限与开放、§12 结论、附录 A/B 同步。
4. 原型新增 E7/E8 两个实验（`experiments/p8_proto`），读数写入 `experiments/p8-results.md` §7–§8；E1–E6 读数重跑后逐位不变（存档 `results-实验数据/round1_p8_results.json`）。
5. 文献：新增 [41]（Cygan 等 2016，Crossref DOI 核实）。
6. `claims.md` 新增 C-P8-16..22，并修订 C-P8-13/14 的状态（不再全部标"开放"）。

**Rev.3（第三轮修订）**：本轮的目标是把 §8.3 的开放清单 O1–O5 尽量关闭（定理先行，不虚升）。具体改动：
1. §6.5 新增（O1）：引理 6.6（单核向量被杀伤概率）、定理 6.7（核向量联合界 $U(n,k)$ + 上界 $k\ge\lceil9n/\log_2n\rceil+1$ + 计数下界）、推论 6.8（$k^*(n)=\Theta(n/\log n)$）、命题 6.9（两区段：$1-2^{-n}$ 级阈值 $=n+2\log_2n+\Theta(1)$）、评注 6.10；评注 6.3′(ii) 加 Rev.3 修正。
2. §8.4 新增（O3/O5）：命题 8.13（相对误差商不可算 + 构造 8.14 例 D：树宽不是驱动参数）、命题 8.14（图型单目标类 $c$ 的闭式）与评注 8.13′/8.14′；§8.2 的 (iv) 与 §8.3 表格重排（O1/O3 已闭、O5 受限类已闭，剩下 O2/O4/O5 一般情形）。
3. 摘假如、§1.2 贡献表（C-P8-23..26；C-P8-13/14 修订）、§10 实验表（E9）、§11 局限与开放、§12 结论、附录 A（$B(t),U(n,k),k^*(n),\delta,\bot,d$）、附录 B 同步。
4. 原型新增 E9a–E9d（`experiments/p8_proto`），读数写入 `experiments/p8-results.md` §9 与 `experiments/p8-e9-open-problems.md`；E1–E8 九段读数重跑后逐字符不变（存档 `results-实验数据/round2_p8_results.json`）；第二轮存档同时补上 `results-实验数据/round2_p8_tables.tsv`。
5. 文献未新增（本轮定理只用到引理 6.6 的自包含证明与 [28] 的单前置单效果片段）。
6. `claims.md` 新增 C-P8-23..26，并修订 C-P8-13/14 的备注（O1/O3 关闭、O5 受限类关闭）。

- 本稿遵循 `COMMON/axioms.md` §0.4 撞名规范：状态空间写 $\mathcal S_{\mathrm{st}}$；$J$ 为原子集；$W$ 不用于本文（本文不涉及传播代价）。
- 与 P6 的关系：不修改 P6 已证命题；C-P6-13/14/15/16/17/18 在本文被重述/加强（§1.3）；Q6 整体仍为核心开放问题，本文只把其信息论部分闭合、把结构/算法部分推进到可判定的边界。
- 未修改 `README.md`/`SERIES.md`/`COMMON/`/其它论文；未使用 git。
- 命名：本稿不使用任何非中性术语。

## Rev.15 整改注记（2026-12-17）

> 依据独立评审 04a 与 lead 决定；只做撤回、降级、重述与必要更正；不新增实验读数。历史 Rev 记录不改写。

- **定理 6.7 / 推论 6.8（原 O1 闭合）撤回**：证明第 2 段第二式在 $t=2,k=1$ 为 $1.5\le1.0$（假），第 3 段指数估计与引理 6.6 归纳有缺口。定理 6.7 标“证明有误，未证/待修”；推论 6.8 随其撤回；定理 6.3（$k=3n$ 饱和）保持；E9 仅作有限计算/公式自检，不替代证明。C-P8-23 状态改为“已撤回（原已证）/待修”。
- **定理 7.6 改写**：原 (3)“(P2)+(P3) 可同时达到”撤回——集合覆盖族上投影商 $\pi_R=\mathrm{id}$、$\widehat V_G=V_J$ 为 NP-难求值，双模拟商需 $2^n$ 状态；改写为：(P2) 在 NP-难类上单独失败；投影商只满足“$\pi_R$ 语法可算+(P3)”；“可兼得”只对弱化版（给定分解下逐点求值/编译，定理 8.7）成立。C-P8-10 状态改为“已撤回/改写”。
- **H1′-S 条件与界更正**：猜想 8.2 的规模版改为 $\exp(O((w+1)\log n))$；定理 8.3 的族 $g=n$ 违反 H1′-S 的 $|\mathcal G|=O(1)$，不构成反例；推论 8.4 改为“H1′-S 由定理 3.2 计数平凡成立，非平凡内容只剩 H1′-D”。定理 8.7(3) 的 $K_{\mathcal L}$ 改为 $n^{O(w+1)}$；$s_a:=\mathbf 1[a\in S]$。
- **输出编码与近似表述**：定理 7.3 推论限定为求值/算法模型（显式表输出长 $2^n$，不称“输出最粗压缩 NP-难”）；命题 7.5 重写为“不存在 FPTAS（取 $\varepsilon=1/(2n)$ 即得精确解）”；推论 8.8(2) 只称逐点计算 $\Phi_{\mathcal G}(S)$。
- **$\varepsilon$-商**：定理 6.5 上界统一 $+2$；命题 6.5′ 限整数 $\varepsilon\ge1$，一般式改 $\lfloor2\varepsilon\rfloor+1$；C-P8-09/21 同步。
- **新颖性表述**：定理 3.1/3.2/4.4 标明为标准事实/定义性改写；删去“三通道守恒律”措辞（改计数上界）；摘要/贡献中 3.1/3.2/4.4 的地位相应收紧。
- **claims.md**：C-P8-10/13/16/18/23 等已同步；详见 claims.md Rev.15 记录。
