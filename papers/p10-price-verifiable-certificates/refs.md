# P10 参考文献（refs）

> 纪律（`COMMON/axioms.md` §3）：**禁止编造参考文献**。下列条目均已通过 Crossref API 联网核实作者、年份、标题、卷期页（核实时点 2026-12-16，查询方式 `api.crossref.org/works?query.bibliographic=...`），逐条注明 DOI；确无法核实者保留 `[待核实: 检索词 "..."]`。正文引用编号 `[n]` 与本表一致。凡"已有数学基础"的条目在正文中标为"已有基础"，不计入新颖性声称。

## A. 最短路、动态规划、启发式搜索

1. Bellman, R. (1957). *Dynamic Programming.* Princeton University Press. `[verified: P6 refs.md 第 1 条（crossref/openalex 已核）]`（2010 重印本 DOI: 10.1515/9781400835386）
2. Dijkstra, E. W. (1959). *A note on two problems in connexion with graphs.* Numerische Mathematik, 1, 269–271. DOI: 10.1007/BF01386390 `[verified: p6 refs.md 第 3 条]`
3. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). *A formal basis for the heuristic determination of minimum cost paths.* IEEE Transactions on Systems Science and Cybernetics, 4(2), 100–107. DOI: 10.1109/TSSC.1968.300136 `[verified: p6 refs.md 第 19 条]` —— A* 与"可采纳启发式 $h\le h^*$"（本文 $L\le\operatorname{price}$ 的搜索侧对应物）。
4. Korf, R. E. (1985). *Depth-first iterative-deepening: An optimal admissible tree search.* Artificial Intelligence, 27(1), 97–109. DOI: 10.1016/0004-3702(85)90084-0 `[verified: p6 refs.md 第 20 条]`
5. Pearl, J. (1984). *Heuristics: Intelligent Search Strategies for Computer Problem Solving.* Addison-Wesley. `[verified: p6 refs.md 第 21 条（书评 DOI 10.1002/int.4550010107）]`
6. Johnson, D. B. (1977). *Efficient algorithms for shortest paths in sparse networks.* Journal of the ACM, 24(1), 1–13. DOI: 10.1145/321992.321993 `[verified: crossref: 标题/作者/卷期页吻合]` —— 重赋权势函数（对偶势）作为最短路算法的核心工具。
7. Bertsekas, D. P. (1995). *Dynamic Programming and Optimal Control.* Athena Scientific. `[verified: p6 refs.md 第 5 条]`

## B. 分支限界、割平面与树规模下界

8. Land, A. H., & Doig, A. G. (1960). *An automatic method of solving discrete programming problems.* Econometrica, 28(3), 497–520. DOI: 10.2307/1910129 `[verified: crossref]` —— 分支限界的原始文献。
9. Padberg, M., & Rinaldi, G. (1991). *A branch-and-cut algorithm for the resolution of large-scale symmetric traveling salesman problems.* SIAM Review, 33(1), 60–100. DOI: 10.1137/1033004 `[verified: crossref]`
10. Morrison, D. R., Jacobson, S. H., Sauppe, J. J., & Sewell, E. C. (2016). *Branch-and-bound algorithms: A survey of recent advances in searching, branching, and pruning.* Discrete Optimization, 19, 79–102. DOI: 10.1016/j.disopt.2016.01.005 `[verified: crossref]`
11. Dey, S. S., & Shah, P. (2022). *Lower bound on size of branch-and-bound trees for solving lot-sizing problem.* Operations Research Letters, 50(4), 430–433. DOI: 10.1016/j.orl.2022.04.008 `[verified: crossref]` —— 分支限界树规模的显式下界（本文"证书长度"讨论的搜索侧对照）。
12. Cook, W. J., Cunningham, W. H., Pulleyblank, W. R., & Schrijver, A. (1998). *Combinatorial Optimization.* Wiley. DOI: 10.1002/9781118033142 `[verified: crossref]`

## C. 线性规划对偶与松弛下界

13. Farkas, J. (1902). *Theorie der einfachen Ungleichungen.* Journal für die reine und angewandte Mathematik, 124, 1–27. DOI: 10.1515/crll.1902.124.1 `[verified: crossref]`
14. Schrijver, A. (1986). *Theory of Linear and Integer Programming.* Wiley. `[verified: crossref（书评 DOI 10.1002/net.3230200608）]`
15. Bonet, B., & Geffner, H. (2001). *Planning as heuristic search.* Artificial Intelligence, 129(1–2), 5–33. DOI: 10.1016/S0004-3702(01)00108-4 `[verified: crossref]` —— 删除松弛（delete relaxation）与 $h^{\max}$：本文"集合覆盖下界"在规划文献中的同族对象（**已有工作**，见 C-P10-10）。

## D. 复杂度、近似性与证明复杂度

16. Cook, S. A. (1971). *The complexity of theorem-proving procedures.* In Proceedings of the 3rd Annual ACM Symposium on Theory of Computing (pp. 151–158). DOI: 10.1145/800157.805047 `[verified: crossref]`
17. Karp, R. M. (1972). *Reducibility among combinatorial problems.* In Complexity of Computer Computations (pp. 85–103). DOI: 10.1007/978-1-4684-2001-2_9 `[verified: crossref]` —— 集合覆盖等 21 个 NP 完全问题。
18. Garey, M. R., & Johnson, D. S. (1979). *Computers and Intractability: A Guide to the Theory of NP-Completeness.* W. H. Freeman. `[verified: crossref（书评 DOI 10.1137/1024022）]`
19. Chvátal, V. (1979). *A greedy heuristic for the set-covering problem.* Mathematics of Operations Research, 4(3), 233–235. DOI: 10.1287/moor.4.3.233 `[verified: crossref]` —— 贪心覆盖的 $H_n$ 近似界（本文 $U_{\mathrm{greedy}}$ 的质量背景）。
20. Feige, U. (1998). *A threshold of $\ln n$ for approximating set cover.* Journal of the ACM, 45(4), 634–652. DOI: 10.1145/285055.285059 `[verified: crossref]`
21. Cook, S. A., & Reckhow, R. A. (1979). *The relative efficiency of propositional proof systems.* Journal of Symbolic Logic, 44(1), 36–50. DOI: 10.2307/2273702 `[verified: crossref]` —— "证明系统"与多项式长度证明的形式框架（本文定理 4.11 的框架来源）。
22. Haken, A. (1985). *The intractability of resolution.* Theoretical Computer Science, 39, 297–308. DOI: 10.1016/0304-3975(85)90144-6 `[verified: crossref]` —— 特定证明系统的指数长度下界（反驳"随便写个证明就一定短"）。

## E. 证书、验证器与可检查计算

23. Necula, G. C. (1997). *Proof-carrying code.* In Proceedings of the 24th ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages (pp. 106–119). DOI: 10.1145/263699.263712 `[verified: crossref]`
24. Blum, M., & Kannan, S. (1995). *Designing programs that check their work.* Journal of the ACM, 42(1), 269–291. DOI: 10.1145/200836.200880 `[verified: crossref]`（会议版 1989）
25. McConnell, R. M., Mehlhorn, K., Näher, S., & Schweitzer, P. (2011). *Certifying algorithms.* Computer Science Review, 5(2), 119–161. DOI: 10.1016/j.cosrev.2010.09.009 `[verified: crossref]`
26. Goldberg, E., & Novikov, Y. (2003). *Verification of proofs of unsatisfiability for CNF formulas.* In Design, Automation and Test in Europe Conference (pp. 886–891). DOI: 10.1109/DATE.2003.1253718 `[verified: crossref]`
27. Heule, M., Hunt, W. A., & Wetzler, N. (2013). *Verifying refutations with extended resolution.* In Automated Deduction – CADE-24, LNCS (pp. 345–359). DOI: 10.1007/978-3-642-38574-2_24 `[verified: crossref]`
28. Arora, S., Lund, C., Motwani, R., Sudan, M., & Szegedy, M. (1998). *Proof verification and the hardness of approximation problems.* Journal of the ACM, 45(3), 501–555. DOI: 10.1145/278298.278306 `[verified: crossref]` —— PCP 定理：验证者随机化、需概率保证（与本文确定性三值验证器对照）。

## F. 名称区分：price of anarchy（同名不同物）

29. Koutsoupias, E., & Papadimitriou, C. (1999). *Worst-case equilibria.* In STACS 1999, LNCS (pp. 404–413). DOI: 10.1007/3-540-49116-3_38 `[verified: crossref]`
30. Roughgarden, T., & Tardos, É. (2002). *How bad is selfish routing?* Journal of the ACM, 49(2), 236–259. DOI: 10.1145/506147.506153 `[verified: crossref]`

## F'. 第二轮新增（集合覆盖整数间隙、证书化 MIP、B&B 树规模、规划与支配剪枝的证书）

40. Lovász, L. (1975). *On the ratio of optimal integral and fractional covers.* Discrete Mathematics, 13(4), 383–390. DOI: 10.1016/0012-365X(75)90058-8 `[verified: crossref；作者 Lovász L.，卷 13 期 4 页 383–390，1975]` —— 集合覆盖 LP 的整数间隙 $\Theta(\log n)$（本文命题 4.19 的**已有基础**：间隙本身不新，本文的增量是把它读成证书长度分层）。
41. Cheung, K. K. H., Gleixner, A., & Steffy, D. E. (2017). *Verifying Integer Programming Results.* In Integer Programming and Combinatorial Optimization (IPCO 2017), LNCS, pp. 148–160. DOI: 10.1007/978-3-319-59250-3_13 `[verified: crossref；作者 Cheung/Gleixner/Steffy，页 148–160，2017；Crossref 未给卷号]` —— MIP 求解结果的验证方案（LP 对偶 + 证明日志）：**"可验证最优性证书"在 MIP 侧已有**。
42. Dey, S. S., Dubey, Y., & Molinaro, M. (2022). *Lower bounds on the size of general branch-and-bound trees.* Mathematical Programming, 198(1), 539–559. DOI: 10.1007/s10107-022-01781-z `[verified: crossref；卷 198 期 1 页 539–559；摘要核实（Semantic Scholar/arXiv 2103.09807）：对 packing、set covering、TSP 构造显式实例使任何 general B&B 树指数规模，并把结论做成 Chvátal 等割平面下界工作的 B&B 类比]` —— 树规模的**无条件**指数下界（本文 §4.9 之 2 的对照；与本文实例族不同源，不可互推）。
43. Dold, S., Helmert, M., Nordström, J., Röger, G., & Schindler, T. (2025). *Pseudo-Boolean Proof Logging for Optimal Classical Planning.* In Proceedings of the International Conference on Automated Planning and Scheduling (ICAPS), 35, 54–63. DOI: 10.1609/icaps.v35i1.36101 `[verified: crossref；5 位作者，卷 35 页 54–63；摘要核实：为经典规划任务引入可由第三方独立验证的**下界证书**，给出基于伪布尔约束、与算法无关的生成框架，并把 A* 改为产出最优性证明（以模式数据库与 hmax 为例）]` —— **与本篇最接近的已有工作**；C-P10-10(b) 据此把"可验证最优性证书这一想法"记为已有。
44. Bogaerts, B., Gocht, S., McCreesh, C., & Nordström, J. (2023). *Certified Dominance and Symmetry Breaking for Combinatorial Optimisation.* Journal of Artificial Intelligence Research, 77. DOI: 10.1613/jair.1.14296 `[verified: crossref；4 位作者，JAIR 77，2023-08-14；Crossref 未提供页码]` —— 支配/对称剪枝的**带证书**版本：正是本文命题 4.18(a) 所说"(T1) 分支完备性若放宽，必须随附证书"的实例。
45. Alon, N., & Boppana, R. B. (1987). *The monotone circuit complexity of Boolean functions.* Combinatorica, 7(1), 1–22. DOI: 10.1007/BF02579196 `[verified: crossref；卷 7 页 1–22，1987]` —— 单调电路规模下界技术（本文 §4.9 之 1 提到的"同类技术"，本文未使用其下界）。
46. Urquhart, A. (1987). *Hard examples for resolution.* Journal of the ACM, 34(1), 209–219. DOI: 10.1145/7531.8928 `[verified: crossref；卷 34 期 1 页 209–219，1987]` —— 分辨率的硬例子（与 [22] Haken 同族；本文只作"特定证明系统确有指数下界"的对照，不引用其结论于本文模型）。

## F''. 第三轮新增（瓶颈路径、单调规划可达性）

47. Gabow, H. N., & Tarjan, R. E. (1988). *Algorithms for two bottleneck optimization problems.* Journal of Algorithms, 9(3), 411–417. DOI: 10.1016/0196-6774(88)90031-4 `[verified: crossref；作者 Gabow/Tarjan，卷 9 页 411–417，1988-09]` —— 瓶颈路径/生成树的算法文献（本文命题 4.25 的**已有基础**：$eta=\min_\pi\max_t c_{r_t}$ 的算法不新，新的是把它读成 $O(1)$ 字段的证书并给出与层级切割的关系）。
48. Bylander, T. (1994). *The computational complexity of propositional STRIPS planning.* Artificial Intelligence, 69(1–2), 165–204. DOI: 10.1016/0004-3702(94)90081-7 `[verified: crossref；作者 Bylander，卷 69 页 165–204，1994-09]` —— 命题 STRIPS 规划的复杂度（本文用它作"单调/删除下可达性"的背景；我们只用到的具体事实是"效应只增时的闭包 = 唯一极大可达状态"，这一事实本文自证，不依赖该文的定理）。

## G. 仓库内文档

31. `COMMON/axioms.md`（共享公理与记号，v0.2 Rev.2 对齐）
32. `COMMON/corrigenda.md`（Rev.2，修正 6：price 上下界夹逼）
33. `COMMON/brief-intrinsic-geometry.md`（P6 brief，§7 price 与三问）
34. `COMMON/writing-guide.md`（写作指南）
35. `COMMON/claims-ledger.md`（系列声称账本，建议追加 C-P10-*）
36. `papers/p4-stratified-self-reference/paper.md`（$\mathcal L_0$ 与三/四值判定）
37. `papers/p6-intrinsic-geometry/paper.md` §7（price、切割下界与最优性证书）、§12
38. `papers/p6-intrinsic-geometry/claims.md`（C-P6-06、Q1–Q6）
39. `experiments/p6-e4-bounds.md`、`experiments/p6_proto/results-实验数据/p6_proto_output.txt`（E4 读数）

## 待核实条目（如实登记）

- `[待核实: 检索词 "branch-and-bound proof complexity exponential lower bound proof system"]` —— **第二轮更新**：已核实到 [42]（*Lower bounds on the size of general branch-and-bound trees*，显式 packing/set covering/TSP 实例上 general B&B 树的指数下界），故"树规模可以无条件指数大"这一层**有**真实文献支撑；但**仍未**找到与"把 B&B 树翻成可独立核查的证书并给出长度公式"逐字对应的工作（这是本篇 C-P10-13 的定位；最接近的是 [41,43] 的证明日志路线与 [44] 的带证书剪枝）。检索词："branch-and-bound certificate proof logging"、"verifiable branch and bound optimality certificate"。
- `[待核实: 检索词 "three-valued verifier certified invalid unknown proof"]` —— 三值/四值判定仍沿用 P4 定义 3（$\{\text{accept},\text{reject},\text{unknown}\}$ + $\Pi$ 的 halt）；第二轮未引入外部来源，仍只标注"沿用 P4"。
- `[待核实: 检索词 "monotone circuit lower bound set cover certificate length"]` —— 本文命题 4.20(c) 的无条件下界需要"势函数/覆盖 DP 的电路规模下界"；未找到覆盖本文族（势函数为 $2^{|N|}$ 元函数）的定本，故 [45] 只作技术层面的参照，不引用其结论。
- `[待核实: 检索词 "verifiable lower bound certificate bottleneck cut polyhedral potential"]` —— 第三轮把 $L_{\mathrm{cut}}$ 读成瓶颈值的 $O(1)$ 字段证书、把 GRA 写成"状态图势函数 + 反向闭性"；未找到逐字对应的工作（最接近的是[41,43] 的证明日志与 [25] 的可认证算法；势函数用于最短路见 [2,6]）。检索词："bottleneck path dual certificate max-min cut"、"verifiable lower bound certificate state graph potential"、"certifying algorithm shortest path potential"。
- `[待核实: 检索词 "three-valued logic verification unknown verdict" ]` —— 本文的三值/四值判定沿用 P4 定义 3 的 $\{\text{accept},\text{reject},\text{unknown}\}$ 与 $\Pi$ 的 halt，未引入三值逻辑的经典文献（Kleene 强三值逻辑等）；因此不引用外部来源，仅标注"沿用 P4"。

## 核验方式记录

- 查询端点：`https://api.crossref.org/works?query.bibliographic=<关键词>&rows=2&select=DOI,title,author,issued,container-title,volume,page,type`（脚本一次性查询，无 API key）。
- 命中后逐条比对：标题、第一/第二作者姓氏与名首字母、年份、期刊名、卷、页。凡"标题/作者/年份/卷页"四项中任一与记忆不符者，按接口返回改正（例如 McConnell 等 2011 实际发表于 *Computer Science Review* 5(2):119–161，而非 ACM Computing Surveys；Roughgarden–Tardos 刊于 JACM 49(2) 而非 51 卷）。
- 第 1–5、7 条沿用 `papers/p6-intrinsic-geometry/refs.md` 的已核实记录（同一仓库、同一核验方式）。
- 第三轮（条目 47–48）核实时点另记：查询端点同上（`https://api.crossref.org/works?query.bibliographic=...&rows=2&select=DOI,title,author,issued,container-title,volume,page,type`）；47 逐条比对标题/作者/卷期页通过（Gabow & Tarjan，J. Algorithms 9:411–417，1988）；48 比对通过（Bylander，Artificial Intelligence 69:165–204，1994）。**未新增任何未核实条目**。
- 第二轮（条目 40–46）核实时点另记：查询端点同上；40 与 46 逐条比对标题/作者/卷期页通过；41 的卷号 Crossref 未给（只给 LNCS 与页 148–160）；42、43 另取摘要（Semantic Scholar `paper/DOI:...?fields=title,abstract`）核对陈述，摘要要点已抄入条目备注；44 的页码 Crossref 未提供（JAIR 线上卷），不臆造；45 的卷期为 Combinatorica 7(1):1–22。**未新增任何未核实条目**；如需引用上述之外的文献，须先在此登记 `[待核实]`。
