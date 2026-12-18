# 参考文献（refs.md）

> **纪律**：禁止编造参考文献。本表已联网核实（Crossref / OpenAlex / arXiv API）作者、年份、标题与卷期页，并逐条注明 DOI/arXiv 与核实来源 `[verified: ...]`；确无法核实者保留 `[待核实: 原因]`。

## 系列内部

> Rev.3（2026-12-15）：P1–P4 已定稿并合入 main；P5 正文细节引用已回填至各篇定稿节/命题编号，不再使用 `[对齐: P# 待定稿核对]` 标记。

- [P1] 轴本体论与精度相关可发现结构：作为两次相变的轴结晶（本系列；`papers/p1-axis-ontology/paper.md`）— 引用见 P1 §3–§4、定义 3.4–3.5、命题 4.1–4.9。
- [P2] 离散张量几何：图上 Bellman 变分与四原语（本系列；`papers/p2-discrete-tensor-geometry/paper.md`）— 引用见 P2 §3.4、§4、§7。
- [P3] 观测者内生化：测量、行动与观察者效应的统一代数（本系列；`papers/p3-observer-internalization/paper.md`）— 引用见 P3 定义 2–15、命题 4.1–4.8。
- [P4] 分层自指：一切入场与最薄场外边界（本系列；`papers/p4-stratified-self-reference/paper.md`）— 引用见 P4 定义 1–7、命题 1–8。
- [P6] 从离散关系到内生几何：符号计算的变分原理（本系列，P2 的数学升级/基础论文；`papers/p6-intrinsic-geometry/paper.md`）— Rev.2 增补（见 P5 Rev.2 对齐注记）。

## 因果推断

1. Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press. DOI: 10.1017/CBO9780511803161 `[verified: crossref]` — $do$-演算与结构化因果模型（对应原检索词 "Pearl Causality models reasoning inference 2009"；§5.1）。
2. Pearl, J. (1995). *Causal diagrams for empirical research.* Biometrika, 82(4), 669–688. DOI: 10.1093/biomet/82.4.669 `[verified: crossref]` — 干预与观测的区分（原检索词 "structural causal model intervention observation distinction"；§5.1）。
3. Shpitser, I., & Pearl, J. (2006). *Identification of joint interventional distributions in recursive semi-Markovian causal models.* In Proceedings of AAAI-06 (pp. 1219–1226). `[verified: openalex]` — 因果可识别性与 $do$-演算（原检索词 "causal discovery identifiability do-calculus"；§9 O4）。
4. Spirtes, P., Glymour, C., & Scheines, R. (2000). *Causation, Prediction, and Search* (2nd ed.). MIT Press. DOI: 10.1002/sim.1415（书评，确认 2000 年第 2 版）`[verified: openalex/crossref(书评)]` — 因果发现（§9 O4）。

## 信息几何与离散几何

5. Amari, S. (2016). *Information Geometry and Its Applications.* Applied Mathematical Sciences 194, Springer Japan. DOI: 10.1007/978-4-431-55978-8 `[verified: crossref]` — 连续统计流形上的信息几何（原检索词 "Amari information geometry and its applications 2016"；§5.2）。
6. Ollivier, Y. (2009). *Ricci curvature of Markov chains on metric spaces.* Journal of Functional Analysis, 256(3), 810–864. DOI: 10.1016/j.jfa.2008.11.001 `[verified: crossref/openalex]` — 图上曲率/离散 Ricci 曲率（原检索词 "discrete differential geometry graph Laplacian curvature"；§5.2）。
7. Wolfer, G., & Watanabe, S. (2023). *Information geometry of Markov kernels: a survey.* Frontiers in Physics, 11, 1195562. DOI: 10.3389/fphy.2023.1195562 `[verified: openalex]` — 离散信息几何（原检索词 "discrete information geometry statistical manifold graph"；§5.2、§9 O3）。
8. Bellman, R. (1957). *Dynamic Programming.* Princeton University Press. DOI: 10.1126/science.127.3304.976.a（Science 书评，确认 1957 年 Princeton UP 出版；2010 年重印 DOI: 10.1515/9781400835386）`[verified: crossref/openalex]` — 动态规划与 Bellman 方程原始来源（原检索词 "Bellman dynamic programming 1957"；§5.2、§2.3）。
9. Marsden, J. E., & West, M. (2001). *Discrete mechanics and variational integrators.* Acta Numerica, 10, 357–514. DOI: 10.1017/S096249290100006X `[verified: crossref/openalex]` — 离散变分/最小作用量原理（原检索词 "discrete action principle Bellman variational"；§5.2）。

## 测量、具身认知与观察者效应

10. Varela, F. J., Thompson, E., & Rosch, E. (1991). *The Embodied Mind: Cognitive Science and Human Experience.* MIT Press. DOI: 10.7551/mitpress/6730.001.0001 `[verified: crossref]` — 具身认知（原检索词 "Varela Thompson Rosch embodied mind cognitive science 1991"；§5.3）。
11. Ozawa, M. (2003). *Universally valid reformulation of the Heisenberg uncertainty principle on noise and disturbance in measurement.* Physical Review A, 67(4), 042105. DOI: 10.1103/PhysRevA.67.042105 `[verified: openalex]` — 量子测量中的观测者效应/扰动（原检索词 "quantum measurement observer effect disturbance"；§1.1、§5.3 仅作类比来源）。
12. Harnad, S. (1990). *The symbol grounding problem.* Physica D: Nonlinear Phenomena, 42(1–3), 335–346. DOI: 10.1016/0167-2789(90)90087-6 `[verified: crossref]` — 符号接地问题（原检索词 "symbol grounding problem sensor discretization"；§5.3、C-P3-05 相关）。

## 表示学习与重整化

13. Bengio, Y., Courville, A., & Vincent, P. (2013). *Representation learning: A review and new perspectives.* IEEE Transactions on Pattern Analysis and Machine Intelligence, 35(8), 1798–1828. DOI: 10.1109/TPAMI.2013.50 `[verified: openalex]` — 表示学习/特征学习综述（原检索词 "feature learning representation learning survey"；§5.4）。
14. Mehta, P., & Schwab, D. J. (2014). *An exact mapping between the variational renormalization group and deep learning.* arXiv:1410.3831 `[verified: arxiv]` — 重整化/粗粒化与深度学习（原检索词 "renormalization group coarse-graining deep learning"；§5.4、§2.3）。
15. Hospedales, T., Antoniou, A., Micaelli, P., & Storkey, A. (2021). *Meta-learning in neural networks: A survey.* IEEE Transactions on Pattern Analysis and Machine Intelligence. DOI: 10.1109/TPAMI.2021.3079209 `[verified: openalex]` — 元学习综述（原检索词 "meta-learning structure discovery"；§5.4、C-P1-03 对照）。

## 自指、逻辑与可计算性边界

16. Gödel, K. (1931). *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I.* Monatshefte für Mathematik und Physik, 38, 173–198. DOI: 10.1007/BF01700692 `[verified: crossref]` — 不完备性定理（原检索词 "Gödel incompleteness theorems 1931"；§5.5）。
17. Tarski, A. (1936). *Der Wahrheitsbegriff in den formalisierten Sprachen.* Studia Philosophica, 1, 261–405（年份异说见 Milne 2024, DOI: 10.1080/01445340.2024.2334173）；英译 in *Logic, Semantics, Metamathematics* (pp. 152–278), Oxford: Clarendon Press, 1956. `[verified: crossref(书评 10.2307/2270985); zbmath]` — 真不可定义性定理（原检索词 "Tarski undefinability theorem truth 1936"；§5.5、§2.4）。
18. Feferman, S. (1962). *Transfinite recursive progressions of axiomatic theories.* Journal of Symbolic Logic, 27(3), 259–316. DOI: 10.2307/2964649 `[verified: crossref]` — 反射原则（原检索词 "reflection principles formal systems proof theory"；§5.5、C-P4-04）。
19. Beklemishev, L. (2014). *Positive provability logic for uniform reflection principles.* Annals of Pure and Applied Logic, 165(1), 82–105. DOI: 10.1016/j.apal.2013.07.006 `[verified: crossref]` — 反射原则的证明论逻辑（同上方向；§5.5）。
20. Russell, B. (1908). *Mathematical logic as based on the theory of types.* American Journal of Mathematics, 30(3), 222–262. DOI: 10.2307/2369948 `[verified: crossref]` — 分层类型论/避免悖论（原检索词 "stratified self-reference typed objects paradox"；§5.5、C-P4-01）。
21. Russell, B., & Whitehead, A. N. (1910). *Principia Mathematica*, Vol. I. Cambridge University Press（第 1 版 1910–1913）. `[verified: crossref(Grattan-Guinness 2005, DOI: 10.1016/B978-044450871-3/50142-X)]` — 类型论分层（同上方向）。
22. Turing, A. M. (1936/1937). *On computable numbers, with an application to the Entscheidungsproblem.* Proceedings of the London Mathematical Society, s2-42(1), 230–265. DOI: 10.1112/plms/s2-42.1.230 `[verified: crossref]` — 停机问题（原检索词 "halting problem bounded computation resource-bounded verification"；§5.5、§2.4 $\Pi$ 相关）。
23. Arora, S., & Barak, B. (2009). *Computational Complexity: A Modern Approach.* Cambridge University Press. DOI: 10.1017/CBO9780511804090 `[verified: crossref]` — 资源有界计算/复杂度（同上方向；§5.5）。

## 本系列的公共文档（不作为学术引用，仅内部规范）

- `COMMON/brief.md`、`COMMON/axioms.md`、`COMMON/claims-ledger.md`、`COMMON/writing-guide.md`
- `experiments/p5-synthesis-matrix.md`
