# P9 参考文献（refs）

> 纪律（`COMMON/axioms.md` §4、`COMMON/writing-guide.md`）：**禁止编造参考文献**。下列条目已逐条通过 Crossref / arXiv API 联网核实作者、年份、标题与卷期页（核实脚本：`api.crossref.org/works?query.bibliographic=...`、`export.arxiv.org/api/query?id_list=...`，2026-12 本仓写作期），并注明 DOI/arXiv 与核实来源 `[verified: ...]`。正文引用编号 `[ref n]` 与本表一致。**无 `[待核实]` 残留条目**。

## A. 动态规划、最短路（已有数学基础）

1. Bellman, R. (1957). *Dynamic Programming.* Princeton University Press. （2010 年重印本 DOI: 10.1515/9781400835386）`[verified: crossref/openalex；P6 refs 已核实同一书目]`
2. Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. *Numerische Mathematik*, 1, 269–271. DOI: 10.1007/BF01386390 `[verified: crossref；P6 refs 已核实]`

## B. 次模优化与组合优化

3. Nemhauser, G. L., Wolsey, L. A., & Fisher, M. L. (1978). An analysis of approximations for maximizing submodular set functions—I. *Mathematical Programming*, 14(1), 265–294. DOI: 10.1007/BF01588971 `[verified: crossref]`
4. Khuller, S., Moss, A., & Naor, J. (1999). The budgeted maximum coverage problem. *Information Processing Letters*, 70(1), 39–45. DOI: 10.1016/S0020-0190(99)00031-9 `[verified: crossref]`

## C. 在线学习、遗憾与随机逼近

5. Littlestone, N., & Warmuth, M. K. (1994). The weighted majority algorithm. *Information and Computation*, 108(2), 212–261. DOI: 10.1006/inco.1994.1009 `[verified: crossref]`
6. Cesa-Bianchi, N., & Lugosi, G. (2006). *Prediction, Learning, and Games.* Cambridge University Press. DOI: 10.1017/CBO9780511546921 `[verified: crossref]`
20. Hazan, E. (2016). Introduction to online convex optimization. *Foundations and Trends in Optimization*, 2(3–4), 157–325. DOI: 10.1561/2200000051 `[verified: crossref]`
21. Auer, P., Cesa-Bianchi, N., Freund, Y., & Schapire, R. E. (2002). The nonstochastic multiarmed bandit problem. *SIAM Journal on Computing*, 32(1), 48–77. DOI: 10.1137/S0097539701398375 `[verified: crossref]`
30. Hoeffding, W. (1963). Probability inequalities for sums of bounded random variables. *Journal of the American Statistical Association*, 58(301), 13–30. DOI: 10.1080/01621459.1963.10500830 `[verified: crossref]`
31. Robbins, H., & Monro, S. (1951). A stochastic approximation method. *The Annals of Mathematical Statistics*, 22(3), 400–407. DOI: 10.1214/aoms/1177729586 `[verified: crossref]`

## D. 缓存、存储层次、宏动作与 option

7. Belady, L. A. (1966). A study of replacement algorithms for a virtual-storage computer. *IBM Systems Journal*, 5(2), 78–101. DOI: 10.1147/sj.52.0078 `[verified: crossref]`
8. Mattson, R. L., Gecsei, J., Slutz, D. R., & Traiger, I. L. (1970). Evaluation techniques for storage hierarchies. *IBM Systems Journal*, 9(2), 78–117. DOI: 10.1147/sj.92.0078 `[verified: crossref]`
9. Sutton, R. S., Precup, D., & Singh, S. (1999). Between MDPs and semi-MDPs: A framework for temporal abstraction in reinforcement learning. *Artificial Intelligence*, 112(1–2), 181–211. DOI: 10.1016/S0004-3702(99)00052-1 `[verified: crossref]`
10. Precup, D., Sutton, R. S., & Singh, S. (1998). Theoretical results on reinforcement learning with temporally abstract options. In *Machine Learning: ECML-98*, LNCS 1398 (pp. 382–393). Springer. DOI: 10.1007/BFb0026709 `[verified: crossref]`

## E. 知识编译与描述长度

11. Darwiche, A., & Marquis, P. (2002). A knowledge compilation map. *Journal of Artificial Intelligence Research*, 17, 229–264. DOI: 10.1613/jair.989 `[verified: crossref]`
12. Selman, B., & Kautz, H. (1996). Knowledge compilation and theory approximation. *Journal of the ACM*, 43(2), 193–224. DOI: 10.1145/226643.226644 `[verified: crossref]`
13. Rissanen, J. (1978). Modeling by shortest data description. *Automatica*, 14(5), 465–471. DOI: 10.1016/0005-1098(78)90005-5 `[verified: crossref；P6 refs 已核实]`
14. Grünwald, P. D. (2007). *The Minimum Description Length Principle.* MIT Press. （章节记录 DOI: 10.7551/mitpress/4643.003.0019）`[verified: crossref 章节记录（Refined MDL）]`

## F. 遗忘、稳定性–可塑性、资源理性

15. Murre, J. M. J., & Dros, J. (2015). Replication and analysis of Ebbinghaus' forgetting curve. *PLoS ONE*, 10(7), e0120644. DOI: 10.1371/journal.pone.0120644 `[verified: crossref]`（对应 Ebbinghaus 1885 遗忘曲线之现代复现；原书 *Über das Gedächtnis* 1885 为经典，未另附 DOI）
16. Anderson, J. R., & Schooler, L. J. (1991). Reflections of the environment in memory. *Psychological Science*, 2(6), 396–408. DOI: 10.1111/j.1467-9280.1991.tb00174.x `[verified: crossref]`
17. French, R. M. (1999). Catastrophic forgetting in connectionist networks. *Trends in Cognitive Sciences*, 3(4), 128–135. DOI: 10.1016/S1364-6613(99)01294-2 `[verified: crossref]`
18. Kirkpatrick, J., Pascanu, R., Rabinowitz, N., Veness, J., Desjardins, G., Rusu, A. A., Milan, K., Quan, J., Ramalho, T., Grabska-Barwinska, A., Hassabis, D., Clopath, C., Kumaran, D., & Hadsell, R. (2017). Overcoming catastrophic forgetting in neural networks. *Proceedings of the National Academy of Sciences*, 114(13), 3521–3526. DOI: 10.1073/pnas.1611835114 `[verified: crossref]`
19. Grossberg, S. (1987). Competitive learning: From interactive activation to adaptive resonance. *Cognitive Science*, 11(1), 23–63. DOI: 10.1111/j.1551-6708.1987.tb00862.x `[verified: crossref]`
24. Simon, H. A. (1955). A behavioral model of rational choice. *The Quarterly Journal of Economics*, 69(1), 99–118. DOI: 10.2307/1884852 `[verified: crossref]`
25. Russell, S., & Wefald, E. (1991). Principles of metareasoning. *Artificial Intelligence*, 49(1–3), 361–395. DOI: 10.1016/0004-3702(91)90015-C `[verified: crossref]`
26. Howard, R. A. (1966). Information value theory. *IEEE Transactions on Systems Science and Cybernetics*, 2(1), 22–26. DOI: 10.1109/TSSC.1966.300074 `[verified: crossref]`
27. Lieder, F., & Griffiths, T. L. (2020). Resource-rational analysis: Understanding human cognition as the optimal use of limited computational resources. *Behavioral and Brain Sciences*, 43, e1. DOI: 10.1017/S0140525X1900061X `[verified: crossref：issued 2019（online first）、卷 43；本表按正式卷期记 2020]`

## G. 次模函数（综述与单调性缺失）

22. Krause, A., & Golovin, D. (2014). Submodular function maximization. In *Tractability: Practical Approaches to Hard Problems* (pp. 71–104). Cambridge University Press. DOI: 10.1017/CBO9781139177801.004 `[verified: crossref]`
23. Feige, U., Mirrokni, V. S., & Vondrák, J. (2011). Maximizing non-monotone submodular functions. *SIAM Journal on Computing*, 40(4), 1133–1153. DOI: 10.1137/090779346 `[verified: crossref]`

## H. 记忆增强学习（外部记忆机制）

28. Graves, A., Wayne, G., & Danihelka, I. (2014). Neural Turing Machines. arXiv:1410.5401 `[verified: arxiv api（id_list=1410.5401，标题/作者核对）]`
29. Weston, J., Chopra, S., & Bordes, A. (2014). Memory Networks. arXiv:1410.3916 `[verified: arxiv api（id_list=1410.3916，标题/作者核对）]`

## I. 系列内部引用（非文献，仅索引）

- **P4**：`papers/p4-stratified-self-reference/paper.md`（$\mathcal L_0$、$\Pi=(B_{\mathrm{step}},B_{\mathrm{alloc}},d_{\max}=1,\mathrm{halt})$、NLR、A4 诚实条款）。本文命题 5.8 的接口对象。
- **P6**：`papers/p6-intrinsic-geometry/paper.md`（Q1–Q6、定义 6.1–6.3、命题 8.1、定理 8.2 即 Q5、定义 8.4 的 $\mathcal J$、§9 的遗忘讨论）。本文的骨架来源与记号来源。
- **P6 探索**：`papers/p6-intrinsic-geometry/q6-exploration.md`（Q6-info/struct/alg 拆分）。
- **共享公理**：`COMMON/axioms.md`（§0.3–0.5 记号与消歧、A1–A4）、`COMMON/corrigenda.md`（修正 2、5、8）、`COMMON/brief-intrinsic-geometry.md` §6–§9。

## J. 文献—正文对应表（便于核对引用无遗漏/无越界）

| 正文位置 | 引用 | 用途 |
| --- | --- | --- |
| §2.1 定义 2.3 后 | [ref 1,2] | 标"Bellman 方程/最短路为已有基础" |
| §6 反驳 A | [ref 7,8] | 缓存/存储层次为已有工作 |
| §6 反驳 A | [ref 9,10] | 宏动作/options 为已有工作 |
| §5 命题 5.3(c) | [ref 3] | $(1-1/e)$ 次模贪心（已有结果） |
| §5 注 5.3a | [ref 4] | 预算/成本版本的界需另证 |
| §5 命题 5.5 | [ref 30] | Hoeffding 不等式 |
| §5 注 5.7b | [ref 31] | Robbins–Monro 型随机逼近 |
| §5 命题 5.7 | [ref 5,6] | 指数权重/加权多数遗憾界 |
| §8（一） | [ref 11–14] | 知识编译、MDL |
| §8（一） | [ref 15–19] | 遗忘曲线、稳定性–可塑性 |
| §8（一） | [ref 20,21] | 在线凸优化、组合 bandit |
| §8（一） | [ref 22,23] | 次模综述、非单调次模 |
| §8（一） | [ref 24–27] | 有限理性、元推理、信息价值、资源理性 |
| §8（一） | [ref 28,29] | 外部记忆机制（最近似但不同） |
