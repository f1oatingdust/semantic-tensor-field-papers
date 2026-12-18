# P12 参考文献（refs）

> 纪律（`COMMON/axioms.md` §3 与 `COMMON/writing-guide.md`）：**禁止编造参考文献**。下列条目均于本稿写作时经 Crossref API 联网核实（`https://api.crossref.org/works?query.bibliographic=...`），逐条注明核实来源与关键字段（作者、年份、标题、卷期页、DOI）；确无法核实者保留 `[待核实: 检索词 "..."]`，且正文不以其作论证支柱。正文引用编号 `[n]` 与本表一致。
>
> **每条附"与本文差异"**：这是本系列对相关工作引用的统一要求（避免"引用=背书"），也是 G3（novelty 边界）的证据之一。差异栏写的是"本文与该文献的关系"，不是"该文献的缺点"。

## A. 规划、状态空间与启发式搜索

1. Fikes, R. E., & Nilsson, N. J. (1971). *STRIPS: A new approach to the application of theorem proving to problem solving.* Artificial Intelligence, 2(3–4), 189–208. DOI: 10.1016/0004-3702(71)90010-5 `[verified: crossref（作者/年份/标题/卷/页）]`
   **与本文差异**：本文命题 4.2 的回归式与该文的目标回归同型（扣 add、加 pre），但本文没有删除效应与负文字，$Q$ 是单调知识状态上的充分条件，判据退化为集合包含 $Q\subseteq S$；本文不声称回归算子本身的原创性（见正文备注 4.3）。

2. Bylander, T. (1994). *The computational complexity of propositional STRIPS planning.* Artificial Intelligence, 69(1–2), 165–204. DOI: 10.1016/0004-3702(94)90081-7 `[verified: crossref]`
   **与本文差异**：该文给出规划判定的复杂性分类（含 delete-free 的 NP-完全性）；本文的定理 3.3、4.5、4.11 是等式/不等式，不涉及复杂性；本文引用系统复杂性只落到"引理/下界的精确求值 NP-hard"（P10 命题 4.10(b)，本文引 Karp [33] 为源）。

3. Helmert, M. (2003). *Complexity results for standard benchmark domains in planning.* Artificial Intelligence, 143(2), 219–262. DOI: 10.1016/s0004-3702(02)00364-8 `[verified: crossref]`
   **与本文差异**：同为复杂性结果（基准域）；本文不引用该文的任何具体分类，只在"删除松弛/多原子增益的边界"这一上下文里把它与 [2] 并列为复杂性背景，正文不承担技术论证。*注*：本文提到的"删除松弛"（ignore-delete）与"忽略前置"（本文命题 4.17）是**不同方向**的松弛，正文备注已显式区分，避免误读。

4. Bonet, J., & Geffner, H. (2001). *Planning as heuristic search.* Artificial Intelligence, 129(1–2), 5–33. DOI: 10.1016/s0004-3702(01)00108-4 `[verified: crossref]`
   **与本文差异**：该文的 $h^{\max}$/$h^{\mathrm{add}}$ 是**单状态**的启发式数值估计；本文的下界有两条正交来源：单状态的势函数（命题 4.15）与下闭集的对偶值/引理（命题 4.17、定理 5.2）。本文不主张任何启发式，也不报告启发式强度。

5. Hoffmann, J., & Nebel, B. (2001). *The FF planning system: Fast plan generation through heuristic search.* Journal of Artificial Intelligence Research, 14, 253–302. DOI: 10.1613/jair.855 `[verified: crossref]`
   **与本文差异**：同 [4]（启发式 vs 可验证下界）；FF 的删除松弛用于估值的可算性，本文的松弛用于把 $L_{\mathrm{cover}}$ 归位（命题 4.17），目的相反：一个要"算得出"，一个要"解释得了证明对象"。

6. Culberson, J. C., & Schaeffer, J. (1998). *Pattern databases.* Computational Intelligence, 14(3), 318–334. DOI: 10.1111/0824-7935.00065 `[verified: crossref]`
   **与本文差异**：PDB 是预计算抽象子问题的精确代价并据此得可采纳启发式，正确性依赖抽象的同态关系；本文的引理是"在残差实例上被 J1 验过"的下界，正确性依赖检查器 + 引理 A 的传播，且允许 $L<+\infty$ 的任意族与任意作用域。本文不构造 PDB。

7. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). *A formal basis for the heuristic determination of minimum cost paths.* IEEE Transactions on Systems Science and Cybernetics, 4(2), 100–107. DOI: 10.1109/TSSC.1968.300136 `[verified: crossref]`
   **与本文差异**：A* 的 $f=g+h$ 是单节点判据；本文前向侧可按 $g+h$ 排序（定义 5.4），但下界机制（引理库）与排序机制（$h$）明确分开，本文不主张任何 $h$。

8. Dechter, R., & Mateescu, R. (2007). *AND/OR search spaces for graphical models.* Artificial Intelligence, 171(2–3), 73–106. DOI: 10.1016/j.artint.2006.11.003 `[verified: crossref]`
   **与本文差异**：AND/OR 树的分支来自变量/子问题分解（AND 节点表示分解的合取）；本文后向搜索的节点是单个充分知识条件 $Q$，边是回归算子，没有显式分解树。因此该文的宽度/伪树参数不能直接搬到本文（G5 提到的 $\kappa,w$ 关系缺失即源于此）。

9. Bellman, R. (1957). *Dynamic Programming.* Princeton University Press.（重印：Princeton Landmarks in Mathematics, 2010. DOI: 10.1515/9781400835386）`[verified: crossref（重印本 DOI）；原版年份为通行记录]`
   **与本文差异**：Bellman 方程的形状相同；本文的使用点是"$\widehat V$ 满足同形方程"（定义 4.4）与"$V_G$ 是最小非负解"（命题 4.15 的势函数族视角）。本文不主张新的最优性原理。

10. Dijkstra, E. W. (1959). *A note on two problems in connexion with graphs.* Numerische Mathematik, 1, 269–271. DOI: 10.1007/BF01386390 `[verified: crossref]`
    **与本文差异**：Dijkstra 用于在回归图上按非负权求 $G\to Q$ 的 $\widehat V$（定义 4.4 后的注）。本文不改进该算法；反例（命题 5.9）说明"两侧各跑 Dijkstra 再按标准判据早停"在这里不 sound。

## B. 双向搜索

11. Nicholson, T. A. J. (1966). *Finding the shortest route between two points in a network.* The Computer Journal, 9(3), 275–280. DOI: 10.1093/comjnl/9.3.275 `[verified: crossref]`
    **与本文差异**：单向图中双向最短路的最早形式；本文的对象是两张不同图（状态图与回归图），meet 是包含关系而非同点。本文不依赖该文的具体算法，只作为双向思想的来源。

12. Kaindl, H., & Kainz, G. (1997). *Bidirectional heuristic search reconsidered.* Journal of Artificial Intelligence Research, 7, 283–317. DOI: 10.1613/jair.460 `[verified: crossref]`
    **与本文差异**：该文讨论 front-to-front 估计 $h(S,Q)$、何时倾斜到一侧等；本文的"中间段"完全由 $Q\subseteq S$ 与 $\widehat V(Q)$ 决定，不存在跨图估计量——这正是 G7（两族强度比较）缺失的表现。该文的正面对话点：本文承认"双向未必更快"，与之结论一致，但理由不同（本文是"没有定理"，该文是"有代价/收益分析"）。

13. Holte, R. E., Felner, A., Sharon, G., & Sturtevant, N. R. (2017). *MM: A bidirectional search algorithm that is guaranteed to meet in the middle.* Artificial Intelligence, 252, 232–266. DOI: 10.1016/j.artint.2017.05.004 `[verified: crossref]`（会议版：AAAI 2016, 30, DOI 10.1609/aaai.v30i1.10436，亦已核实）
    **与本文差异**：MM 的"保证相遇"依赖同一图 + 一致启发式 + 按 $g+h$ 的配对；本文命题 5.9 给出该判据在"两图 + 包含式 meet"下失效的反例。本文不提供"保证相遇"的算法（G4）。

14. Pohl, I. (1971). *Bi-directional search.* In Machine Intelligence 6, 127–140. Edinburgh University Press. `[待核实: 检索词 "Pohl bi-directional search Machine Intelligence 6"]`（Crossref 未收录会议/书章；OpenAlex 检索未在预算内完成）
    **与本文差异**：经典综述性来源；本文只在"双向搜索的源头"一句提及，不作任何论证支柱。

## C. 约束满足、SAT/ASP 与规划中的 nogood 学习

15. Schiex, T., & Verfaillie, G. (1994). *Nogood recording for static and dynamic constraint satisfaction problems.* International Journal on Artificial Intelligence Tools, 3(2), 187–207. DOI: 10.1142/s0218213094000108 `[verified: crossref]`（会议版 1993, DOI 10.1109/tai.1993.633935 亦已核实）
    **与本文差异**：该文的 nogood 是"被禁止的赋值元组"，来源是约束传播的失败；本文的 nogood 是"知识状态的下闭集不可行/必贵"，来源是一个可独立验证的下界证明对象，且组织成下闭集 $\downarrow S_\lambda$（一条引理覆盖 $2^{|S_\lambda|}$ 个状态，命题 3.14）。

16. Razgon, I., & Meisels, A. (2007). *A CSP search algorithm with responsibility sets and kernels.* Constraints, 12(2), 151–177. DOI: 10.1007/s10601-007-9016-x `[verified: crossref]`
    **与本文差异**：该文用 responsibility set / kernel 在 CSP 搜索中做冲突学习；本文的引理不来自冲突分析，而来自任意 P10 证明对象（四族之一），因此"来源更宽、检查成本更高"，且可跨树共享。

17. Marques-Silva, J. P., & Sakallah, K. A. (1999). *GRASP: A search algorithm for propositional satisfiability.* IEEE Transactions on Computers, 48(5), 506–521. DOI: 10.1109/12.769433 `[verified: crossref]`
    **与本文差异**：子句学习 + 非时序回跳的经典；本文学的是带数值的下界断言，推导机制是引理 A 的传播 + J1 检查，不是归结。两条学习路径不可互推（子句不产生下界数值；引理不是归结产物）。

18. Moskewicz, M. W., Madigan, C. F., Zhao, Y., Zhang, L., & Malik, S. (2001). *Chaff: Engineering an efficient SAT solver.* Proc. DAC 2001, 530–535. DOI: 10.1145/378239.379017 `[verified: crossref]`
    **与本文差异**：同 [17]；此外该文的"watch literals/传播引擎"属工程实现层，本文不作对照。

19. Bayardo, R. J., & Schrag, R. C. (1996). *Using CSP look-back techniques to solve exceptionally hard SAT instances.* CP96, LNCS 1118, 46–60. DOI: 10.1007/3-540-61551-2_65 `[verified: crossref]`
    **与本文差异**：同 [17][18]（布尔层面的学习，非定量）。本文的学习对象与支配维护（命题 3.11）在 SAT 中没有对应物：SAT 学到的子句不会被"支配删除"。

20. Niemelä, I. (1999). *Logic programs with stable model semantics as a constraint programming paradigm.* Annals of Mathematics and Artificial Intelligence, 25(3–4), 241–273. DOI: 10.1023/a:1018930122475 `[verified: crossref]`
    **与本文差异**：ASP 的 nogood（loop formula 等）判定是模型论语义（稳定性）；本文是"最优值下界"。且 ASP 的 nogood 由规则结构直接导出，本文的引理由任意证明对象给出。

21. Steinmetz, M., & Hoffmann, J. (2017). *State space search nogood learning: Online refinement of critical-path dead-end detectors in planning.* Artificial Intelligence, 245, 1–37. DOI: 10.1016/j.artint.2016.12.002 `[verified: crossref]`
    **与本文差异（关键）**：该文学的是**布尔死端**（$V=+\infty$）并以检测器形式在线精化；本文学的是**定量引理**（$L_\lambda$ 可为有限数），其有效性由检查器独立验证、可被多个节点共享（定理 3.8(iii) 的 JL1）。本文没有该文那种检测器精化的实验循环。

22. Steinmetz, M., & Hoffmann, J. (2017). *Critical-path dead-end detection versus nogoods: Offline equivalence and online learning.* ICAPS 2017, 27, 283–287. DOI: 10.1609/icaps.v27i1.13802 `[verified: crossref]`
    **与本文差异**：该文比较"检测器"与"nogood"两种技术是否等价；本文不做等价性比较，而是把 nogood 作为 $L=+\infty$ 的引理纳入同一检查器（推论 3.4）。

23. Steinmetz, M., & Hoffmann, J. (2018). *LP heuristics over conjunctions: Compilation, convergence, nogood learning.* IJCAI 2018, 4866–4873（编号 672）. DOI: 10.24963/ijcai.2018/672 `[verified: crossref（标题/作者/年份/会议）]`
    **与本文差异（关键）**：该文的 LP 是**启发式估价器**（求可采纳数值），并讨论合取下摊薄 LP 成本；本文把同一族的对偶当作**可验证证明对象**，并证明它等于"忽略前置的松弛回归图"上的对偶值（命题 4.17）。同族对象，不同角色。

24. Kolobov, A., Mausam, & Weld, D. S. (2010). *SixthSense: Fast and reliable recognition of dead ends in MDPs.* AAAI 2010, 24, 1108–1114. DOI: 10.1609/aaai.v24i1.7752 `[verified: crossref]`
    **与本文差异**：概率设定 + 启发式识别；本文是确定性单调设定，死端由 $L=+\infty$ 的证书给出，正确性由检查器而非启发式可靠性承担。本文不涉及概率 MDP。

25. Razgon, I.（规划中的 nogood 学习工作） `[待核实: 检索词 "Razgon nogood learning planning"]`
    **核实过程（如实记录）**：Crossref 以 `query.bibliographic="Razgon nogood learning planning"`、`query.author=Razgon` 两组检索均未返回规划方向的 nogood 论文（返回的是 CSP 方向的 [16] 及无关条目）；DBLP 检索接口被反爬拦截；OpenAlex 作者+主题检索返回 3 条，均为 CSP/约束求解。**结论**：可行性检查稿把"Razgon 的 nogood learning in planning"列为重复风险提示，但本稿未能核实到该条目，故不引用、不作论证支柱。若后续核实到，应在此处补 DOI 并复核正文 §7.1 的表述。

## D. 可验证性、证明日志与知识编译

26. McConnell, R. M., Mehlhorn, K., Näher, S., & Schweitzer, P. (2011). *Certifying algorithms.* Computer Science Review, 5(2), 119–161. DOI: 10.1016/j.cosrev.2010.09.009 `[verified: crossref]`
    **与本文差异**：该文给"算法 + 检查器 + 反例（witness of wrongness）"的通用框架；本文的引理在该框架内是一种**可复用**的证书积木，特殊点是"同一证书被多次引用"，故需要支配与共享簿记（命题 3.11、3.12）。经典的 proof logging 每条推导通常只用一次（树/DAG），不需要这一层。

27. Cruz-Filipe, L., Heule, M. J. H., Hunt, W. A., Kaufmann, M., & Schneider-Kamp, P. (2017). *Efficient certified RAT verification.* CADE-26, LNCS 10395, 220–236. DOI: 10.1007/978-3-319-63046-5_14 `[verified: crossref]`
    **与本文差异**：该文是"不可满足性证明"的机器检查与高效实现；本文是"最优性下界"的检查与复用。共享的只有"检查器必须独立、便宜、可拒绝"这一纪律。

28. Heule, M. J. H., Hunt, W. A., & Wetzler, N. (2013). *Trimming while checking clausal proofs.* FMCAD 2013, 181–188. DOI: 10.1109/fmcad.2013.6679408 `[verified: crossref]`
    **与本文差异**：clausal proof 的修剪与检查；本文的证书是四族下界对象 + 树形引用，不涉及 DRAT/RAT 的解析完备性。同 [27]。

29. Darwiche, A., & Marquis, P. (2002). *A knowledge compilation map.* Journal of Artificial Intelligence Research, 17, 229–264. DOI: 10.1613/jair.989 `[verified: crossref]`
    **与本文差异**：知识编译是离线一次性构造可查询表示；本文是搜索中的在线学习，且**不**主张表示大小的定理（那属 P8 的 Q6 分支）。本文只在"为什么不做表示大小断言"处引用。

30. De Wulf, M., Doyen, L., Henzinger, T. A., & Raskin, J.-F. (2006). *Antichains: A new algorithm for checking universality of finite automata.* CAV 2006, LNCS 4144, 17–30. DOI: 10.1007/11817963_5 `[verified: crossref]`
    **与本文差异**：数学内核（包含序下用反链表示前沿、Sperner 型指数界）相同；对象不同（自动机状态集 vs $Q$ 空间的条件集），目的不同（判定语言包含 vs 剪枝与 meet 前沿的表示）。本文只用它支撑"前沿最坏规模可以是指数"（命题 3.12、备注 4.13），不用它做算法。

31. Clarke, E. M., Grumberg, O., Jha, S., Lu, Y., & Veith, H. (2000). *Counterexample-guided abstraction refinement.* CAV 2000, LNCS 1855, 154–169. DOI: 10.1007/10722167_15 `[verified: crossref]`（期刊版：J. ACM 50(5), 752–794, 2003, DOI 10.1145/876638.876643，亦已核实）
    **与本文差异**：CEGAR 的精化来自**反例**（假路径）并修改抽象；本文的引理来自**下界证明**（不是反例），且不修改抽象、只加入可验证断言。共享的只是"用失败信息缩小搜索"这一抽象层。

32. Bryant, R. E. (1986). *Graph-based algorithms for Boolean function manipulation.* IEEE Transactions on Computers, C-35(8), 677–691. DOI: 10.1109/TC.1986.1676819 `[verified: crossref]`
    **与本文差异**：符号表示（BDD）是"表示层"的技术；本文的下界对象是"证明层"的对象（四族之一），不涉及表示压缩。本文不构造 BDD。

33. Karp, R. M. (1972). *Reducibility among combinatorial problems.* In Complexity of Computer Computations, 85–103. Plenum. DOI: 10.1007/978-1-4684-2001-2_9 `[verified: crossref]`
    **与本文差异**：该文给出集合覆盖的 NP-完全性；本文用它支撑"下界/引理的精确求值是 NP-hard"（P10 命题 4.10(b)），从而说明"整条流程无多项式时间保证"。本文不给出新的复杂性下界。

## E. 本系列内部文档（不作文献计数，仅供定位）

- Ⅰ. `papers/p6-intrinsic-geometry/paper.md`：知识状态空间与 Bellman（§6）、price/切割下界/证书（§7）、组合爆炸（§10）。
- Ⅱ. `papers/p10-price-verifiable-certificates/paper.md`：定义 3.1（规则系统）、3.6–3.7（证书与验证器）、3.8–3.9（B&B 树与树形证书）、推论 4.7、命题 4.10、命题 4.14–4.18、定理 4.15。
- Ⅲ. `papers/p9-geometry-economics-learning-forgetting/paper.md`：命题 3.2（选项单调性，与本文引理 A 的分工见备注 2.5）。
- Ⅳ. `papers/p8-compact-intrinsic-representation/paper.md`：定理 6.3（饱和，与命题 3.14 的备注 3.15 对齐）。
- Ⅴ. `applications/combinatorial-explosion/feasibility-check.md`：定理先行检查（引理 A–F、命题 G、定理 H、命题 I/J/K、缺口 G1–G7）。

## F. 待核实条目汇总

| 编号 | 条目 | 检索词 | 处理 |
| --- | --- | --- | --- |
| 14 | Pohl 1971, bi-directional search | `"Pohl bi-directional search Machine Intelligence 6"` | 正文仅作"源头"提及，不作论证支柱 |
| 25 | Razgon 规划方向 nogood 学习 | `"Razgon nogood learning planning"` | 正文明确写"未能核实"，不引用 |

**计数**：共 33 条文献 + 5 条系列内部文档；其中 31 条经 Crossref 核实并回填 DOI（含 8、9、13、15、26、31 的双版本核实），2 条 `[待核实]`（编号 14、25）。`[待核实]` 条目均不与任何定理/命题的证明相关。
