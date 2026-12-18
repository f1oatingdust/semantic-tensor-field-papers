# P7 参考文献（refs）

> 纪律（`COMMON/axioms.md` §3）：**禁止编造参考文献**。下列条目均通过 Crossref（`api.crossref.org`）或 OpenAlex（`api.openalex.org`）联网核实时，逐条注明 DOI 与核实来源 `[verified: ...]`；无法核实者保留 `[待核实: 检索词]`。正文引用编号 `[n]` 与本表一致。
> 核实日期：第一轮写作（2026）+ Rev.2（新增第 36–39 条，见 §F 末尾的核实记录）。检索方式：`curl "https://api.crossref.org/works?query.bibliographic=...&rows=3"` 与按 DOI 直接取记录（`/works/{DOI}`），每次请求间 `sleep 2–5` 秒。

## A. 最短路、超图最短路、动态规划与组合优化

1. Bellman, R. (1957). *Dynamic Programming.* Princeton University Press. `[verified: 见 P6 refs 第 1 条；2010 年重印本 DOI: 10.1515/9781400835386]`
2. Dijkstra, E. W. (1959). *A note on two problems in connexion with graphs.* Numerische Mathematik, 1, 269–271. DOI: 10.1007/BF01386390 `[verified: crossref，见 P6 refs 第 3 条]`
3. Knuth, D. E. (1977). *A generalization of Dijkstra's algorithm.* Information Processing Letters, 6(1), 1–5. DOI: 10.1016/0020-0190(77)90002-3 `[verified: crossref(query.bibliographic="A generalization of Dijkstra's algorithm Knuth")→此条]`
4. Gallo, G., Longo, G., Pallottino, S., & Nguyen, S. (1993). *Directed hypergraphs and applications.* Discrete Applied Mathematics, 42(2–3), 177–201. DOI: 10.1016/0166-218X(93)90045-P `[verified: crossref(query="Directed hypergraphs and applications Gallo Longo Pallottino Nguyen")]`
5. Gao, J., Zhao, Q., Ren, W., Swami, A., Ramanathan, R., & Bar-Noy, A. (2014). *Dynamic shortest path algorithms for hypergraphs.* IEEE/ACM Transactions on Networking, 23(6), 1805–1817. DOI: 10.1109/TNET.2014.2343914 `[verified: openalex(filter=doi:…), 作者/年份/标题逐项核对]`
6. Karp, R. M. (1972). *Reducibility among combinatorial problems.* In R. E. Miller & J. W. Thatcher (Eds.), Complexity of Computer Computations (pp. 85–103). Plenum. DOI: 10.1007/978-1-4684-2001-2_9 `[verified: crossref(DOI 直查，作者 Karp，1972)]`
7. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). *A formal basis for the heuristic determination of minimum cost paths.* IEEE Transactions on Systems Science and Cybernetics, 4(2), 100–107. DOI: 10.1109/TSSC.1968.300136 `[verified: 见 P6 refs 第 19 条]`

## B. 约束满足、结构与消解

8. Schaefer, T. J. (1978). *The complexity of satisfiability problems.* In Proceedings of the 10th Annual ACM Symposium on Theory of Computing (STOC '78), 216–226. DOI: 10.1145/800133.804350 `[verified: crossref(DOI 直查，作者 Schaefer，STOC '78)]`
9. Beeri, C., Fagin, R., Maier, D., & Yannakakis, M. (1983). *On the desirability of acyclic database schemes.* Journal of the ACM, 30(3), 479–513. DOI: 10.1145/2402.322389 `[verified: crossref(query="On the desirability of acyclic database schemes Beeri Fagin Maier Yannakakis")]`
10. Dechter, R. (1999). *Bucket elimination: A unifying framework for reasoning.* Artificial Intelligence, 113(1–2), 41–85. DOI: 10.1016/S0004-3702(99)00059-4 `[verified: crossref(query="Bucket elimination a unifying framework for reasoning Dechter")]`
11. Dechter, R. (2003). *Constraint Processing.* Morgan Kaufmann. `[verified: 见 P6 refs 第 24 条（章节 DOI 10.1016/B978-155860890-0/50003-7）]`
12. Gottlob, G., Leone, N., & Scarcello, F. (2002). *Hypertree decompositions and tractable queries.* Journal of Computer and System Sciences, 64(3), 579–627. DOI: 10.1006/jcss.2001.1809 `[verified: crossref(query="Hypertree decompositions and tractable queries")]`
13. Arnborg, S., Corneil, D. G., & Proskurowski, A. (1987). *Complexity of finding embeddings in a k-tree.* SIAM Journal on Algebraic and Discrete Methods, 8(2), 277–284. DOI: 10.1137/0608024 `[verified: crossref(DOI 直查，作者 Arnborg/Corneil/Proskurowski)]`
14. Bistarelli, S., Montanari, U., & Rossi, F. (1997). *Semiring-based constraint satisfaction and optimization.* Journal of the ACM, 44(2), 201–236. DOI: 10.1145/256303.256306 `[verified: crossref(query="Semiring-based constraint satisfaction and optimization Bistarelli Montanari Rossi")]`
15. Bylander, T., Allemang, D., Tanner, M. C., & Josephson, J. R. (1991). *The computational complexity of abduction.* Artificial Intelligence, 49(1–3), 25–60. DOI: 10.1016/0004-3702(91)90005-5 `[verified: crossref(query="computational complexity of abduction Bylander")]`
16. Dechter, R., & Mateescu, R. (2007). *AND/OR search spaces for graphical models.* Artificial Intelligence, 171(2–3), 73–106. DOI: 10.1016/j.artint.2006.11.003 `[verified: crossref(query="AND/OR search spaces for graphical models")]`

## C. 因子图、信念传播、高阶依赖

17. Kschischang, F. R., Frey, B. J., & Loeliger, H.-A. (2001). *Factor graphs and the sum-product algorithm.* IEEE Transactions on Information Theory, 47(2), 498–519. DOI: 10.1109/18.910572 `[verified: crossref(query="Factor graphs and the sum-product algorithm Kschischang Frey Loeliger")]`
18. Yedidia, J. S., Freeman, W. T., & Weiss, Y. (2005). *Constructing free-energy approximations and generalized belief propagation algorithms.* IEEE Transactions on Information Theory, 51(7), 2282–2312. DOI: 10.1109/TIT.2005.850085 `[verified: crossref(query="Constructing free-energy approximations and generalized belief propagation algorithms Yedidia")]`
19. Koller, D., & Friedman, N. (2009). *Probabilistic Graphical Models: Principles and Techniques.* MIT Press. `[verified: 见 P6 refs 第 36 条（书评 DOI 10.1017/S0269888910000275）]`
20. Wainwright, M. J., & Jordan, M. I. (2008). *Graphical models, exponential families, and variational inference.* Foundations and Trends in Machine Learning, 1(1–2), 1–305. DOI: 10.1561/2200000001 `[verified: 见 P6 refs 第 37 条]`
21. Gaitonde, J., Moitra, A., & Mossel, E. (2025). *Bypassing the noisy parity barrier: Learning higher-order Markov random fields from dynamics.* In Proceedings of STOC 2025. DOI: 10.1145/3717823.3718231 `[verified: 见 P6 refs 第 29 条（openalex）]`

## D. 离散微分几何与连续化

22. Hirani, A. N. (2003). *Discrete Exterior Calculus.* PhD thesis, California Institute of Technology. arXiv:math/0508341；DOI（arXiv 记录）: 10.48550/arXiv.math/0508341 `[verified: openalex(search="Discrete Exterior Calculus Hirani")→2005, arXiv, DOI 10.48550/arxiv.math/0508341]`
23. García Trillos, N., & Slepčev, D. (2016). *Continuum limit of total variation on point clouds.* Archive for Rational Mechanics and Analysis, 220(1), 193–241. DOI: 10.1007/s00205-015-0929-z `[verified: crossref(query="Continuum limit of total variation on point clouds")]`
24. Shi, W. (2026). *Continuum limit of hypergraph p-Laplacian equations on point clouds.* Chaos, Solitons & Fractals, 118905. DOI: 10.1016/j.chaos.2026.118905 `[verified: crossref(DOI 直查，作者 Shi，2026)]`

## E. 双模拟与状态抽象

25. Park, D. (1981). *Concurrency and automata on infinite sequences.* In LNCS 104 (pp. 167–183). Springer. DOI: 10.1007/BFb0017309 `[verified: 见 P6 refs 第 12 条]`
26. Milner, R. (1989). *Communication and Concurrency.* Prentice-Hall. `[verified: 见 P6 refs 第 13 条]`
27. Larsen, K. G., & Skou, A. (1991). *Bisimulation through probabilistic testing.* Information and Computation, 94(1), 1–28. DOI: 10.1016/0890-5401(91)90030-6 `[verified: 见 P6 refs 第 38 条]`

## F. 树宽与 CSP 对偶、k-相容性与 bounded width（Rev.2 新增）

36. Feder, T., & Vardi, M. Y. (1998). *The computational structure of monotone monadic SNP and constraint satisfaction: A study through Datalog and group theory.* SIAM Journal on Computing, 28(1), 57–104. DOI: 10.1137/S0097539794266766 `[verified: crossref(query="The computational structure of monotone monadic SNP and constraint satisfaction a study through Datalog and group theory")→此条；DOI 直查给出 28(1) 57–104, issued 1998-01]`
37. Atserias, A., Bulatov, A. A., & Dalmau, V. (2007). *On the power of k-consistency.* In Automata, Languages and Programming (ICALP 2007), LNCS, pp. 279–290. Springer. DOI: 10.1007/978-3-540-73420-8_26 `[verified: crossref(query="On the power of k-consistency Atserias Bulatov Dalmau")→此条；DOI 直查给出 page 279-290，作者 Atserias/Bulatov/Dalmau]`
38. Grohe, M. (2007). *The complexity of homomorphism and constraint satisfaction problems seen from the other side.* Journal of the ACM, 54(1), 1–24. DOI: 10.1145/1206035.1206036 `[verified: crossref(query="The complexity of homomorphism and constraint satisfaction problems seen from the other side Grohe")→此条；DOI 直查给出 54(1) 1–24, issued 2007-03]`
39. Diestel, R. (2017). *Graph Theory* (5th ed.). Graduate Texts in Mathematics 173, Springer. DOI: 10.1007/978-3-662-53622-3 `[verified: crossref(DOI 直查，作者 Diestel，2017，Springer Berlin Heidelberg)]`

> 新增 4 条的用途（不引入任何未核实条目）：[36] 模板级 bounded width 理论（本文只在实例层面说话，用于界定"阈值型判据"的限度，命题 6.9 的说明）；[37] $k$-相容性的能力边界（同上）；[38] 树宽与 CSP 可解性的对偶刻画（§2.1(b)、§6.4 引理 6.5 与命题 6.7 的背景）；[39] 树宽对子图单调与树上子树族的 Helly 性质（引理 6.5、定理 6.6 的证明引用）。
> 核实日期：本轮（Rev.2）。检索方式：`curl "https://api.crossref.org/works?query.bibliographic=...&rows=3"` 与按 DOI 直取 `/works/{DOI}`，请求间 `sleep 2`。

## G. 仓库内文档

28. `COMMON/brief-intrinsic-geometry.md`（P6 完整 brief；本篇的问题来源）
29. `COMMON/corrigenda.md`（Rev.2，修正 1–8）
30. `COMMON/axioms.md`（共享公理与记号 v0.2）
31. `COMMON/claims-ledger.md`（系列声称账本）
32. `COMMON/writing-guide.md`（写作指南）
33. `papers/p6-intrinsic-geometry/paper.md`（P6 主稿；本篇引其 §5、§6、§7）
34. `papers/p6-intrinsic-geometry/q6-exploration.md`（Q6 专项；本篇引其命题 1.1 与双模拟/行为商分离）
35. `papers/p6-intrinsic-geometry/claims.md`（P6 声称表；本篇引 C-P6-04、C-P6-15）

## 引用核验状态说明

- 第 1–2、7、11、19–21、25–27 条沿用 P6 已核实的记录（P6 refs 逐条给出 DOI 与核实来源）；本轮未重新联网，但保留了原核实链。
- 第 3–6、8–10、12–18、22–24 条第一轮通过 Crossref / OpenAlex 重新核实（查询串与返回的 DOI 见各条 `[verified: ...]`）。
- 第 36–39 条为 Rev.2 新增，均经 Crossref 双向核实（query.bibliographic 检索 + DOI 直查），核实记录见各条 `[verified: ...]`。正文对它们的引用位置：`paper.md` §2.1(b)、§6.4（命题 6.9 的说明、引理 6.5 与定理 6.6 的证明）。
- 正文 `[n]` 与本表编号一一对应。本表**无剩余 `[待核实]` 文献条目**；正文两处 `[待核实]` 是**技术命题的精确指数**（hypertree width 的复杂度指数），不是文献占位：
  - `paper.md` 命题 6.3：`[待核实: 检索词 "hypertree width CSP complexity exponent"]` —— 已确认 [12] 给出了"有界 hypertree width ⇒ 多项式可解"的定性结论，但本文未核实其精确指数依赖。
- 未引入任何未经核实的文献；`2-decomposable relations`、$\alpha$-acyclic hypergraphs 等术语源 [9][11]，本文未另立新条目。
