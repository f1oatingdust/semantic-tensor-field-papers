# P1 参考文献（refs.md）

> 纪律：**禁止编造**。下列条目只写能核对的字段（作者/年份/标题/出版方或期刊/卷期）；对不完全确定的条目用 `[待核实: 检索词 "..."]` 标注，不给虚构的卷期页码。本稿引用按 `COMMON/axioms.md` §3 分为"真正相关 / 表面相似须区分 / 本文新颖点"。

## A. 真正相关且已有

### A.1 测量论与标度类型（支撑相变 I）

1. Stevens, S. S. (1946). On the theory of scales of measurement. *Science*, 103(2684), 677–680.
2. Krantz, D. H., Luce, R. D., Suppes, P., & Tversky, A. (1971). *Foundations of Measurement, Vol. I: Additive and Polynomial Representations*. Academic Press.
3. Suppes, P., & Zinnes, J. L. (1963). Basic measurement theory. In R. D. Luce, R. R. Bush, & E. Galanter (Eds.), *Handbook of Mathematical Psychology*, Vol. I. Wiley. 条目存在性经 *Journal of Symbolic Logic* 36(2), 322–323 书评核实（DOI: 10.2307/2270274）；页码以原书为准。

### A.2 分割细化、同余商、互模拟、自动机最小化（支撑相变 II 与判据）

4. Paige, R., & Tarjan, R. E. (1987). Three partition refinement algorithms. *SIAM Journal on Computing*, 16(6), 973–989.
5. Milner, R. (1980). *A Calculus of Communicating Systems*. Lecture Notes in Computer Science 92, Springer.
6. Park, D. (1981). Concurrency and automata on infinite sequences. In *Theoretical Computer Science* (Lecture Notes in Computer Science 104), pp. 167–183, Springer. DOI: 10.1007/BFb0017309
7. Kanellakis, P. C., & Smolka, S. A. (1990). CCS expressions, finite state processes, and three problems of equivalence. *Information and Computation*, 86(1), 43–68. DOI: 10.1016/0890-5401(90)90025-D（会议版：POPL 1983, pp. 228–240, DOI: 10.1145/800221.806724）
8. Hopcroft, J. E., & Ullman, J. D. (1979). *Introduction to Automata Theory, Languages, and Computation*. Addison-Wesley.
9. Kozen, D. C. (1997). *Automata and Computability*. Springer. DOI: 10.1007/978-1-4612-1844-9（第 20 章：Myhill–Nerode 定理）。最小化/最粗同余的经典来源另见 Myhill (1957)、Nerode (1958) 原始论文（未联网核实原文条目，故不列卷期）。

### A.3 格论与不动点（支撑命题 4.5）

10. Tarski, A. (1955). A lattice-theoretical fixpoint theorem and its applications. *Pacific Journal of Mathematics*, 5(2), 285–309.
11. Birkhoff, G. (1967). *Lattice Theory* (3rd ed.). American Mathematical Society Colloquium Publications 25.

### A.4 重整化群与粗粒化（对照与区分对象）

12. Kadanoff, L. P. (1966). Scaling laws for Ising models near $T_c$. *Physics Physique Fizika*, 2(6), 263–272.
13. Wilson, K. G. (1971). Renormalization group and critical phenomena. I. Renormalization group and the Kadanoff scaling picture. *Physical Review B*, 4(9), 3174–3183. DOI: 10.1103/PhysRevB.4.3174
14. Mehta, P., & Schwab, D. J. (2014). An exact mapping between the variational renormalization group and deep learning. arXiv:1410.3831.
15. Lin, H. W., Tegmark, M., & Rolnick, D. (2017). Why does deep and cheap learning work so well? *Journal of Statistical Physics*, 168(6), 1223–1247. DOI: 10.1007/s10955-017-1836-5

### A.5 本体学习、形式概念分析（对照）

16. Maedche, A., & Staab, S. (2001). Ontology learning for the Semantic Web. *IEEE Intelligent Systems*, 16(2), 72–79.
17. Cimiano, P. (2006). *Ontology Learning and Population from Text: Algorithms, Evaluation and Applications*. Springer.
18. Ganter, B., & Wille, R. (1999). *Formal Concept Analysis: Mathematical Foundations*. Springer.

### A.6 表示学习、流形假设、信息瓶颈（对照）

19. Bengio, Y., Courville, A., & Vincent, P. (2013). Representation learning: A review and new perspectives. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 35(8), 1798–1828.
20. Fefferman, C., Mitter, S., & Narayanan, H. (2016). Testing the manifold hypothesis. *Journal of the American Mathematical Society*, 29(4), 983–1049. DOI: 10.1090/jams/852
21. Tishby, N., Pereira, F. C., & Bialek, W. (1999). The information bottleneck method. *Proceedings of the 37th Allerton Conference on Communication, Control and Computing* (arXiv:physics/0004057).
22. Girard, A., & Pappas, G. J. (2007). Approximation metrics for discrete and continuous systems. *IEEE Transactions on Automatic Control*, 52(5), 782–798. DOI: 10.1109/TAC.2007.895849
23. Allman, E. S., Matias, C., & Rhodes, J. A. (2009). Identifiability of parameters in latent structure models with many observed variables. *The Annals of Statistics*, 37(5B), 3099–3132. DOI: 10.1214/09-AOS689

### A.7 可证伪性与认识论（定位）

24. Popper, K. R. (1963). *Conjectures and Refutations*. Routledge.

## B. 表面相似但须区分（对照表，正文 §2.2 已列）

| 文献组 | 与本文的差别 |
| --- | --- |
| 表示学习（19, 20） | 给定环境空间/固定内在维数；本文的轴随 $P$ 索引且严格扩容（命题 4.2/4.3） |
| RG（12, 13, 14, 15） | 块变量给定、流不可逆；本文把块变量合法性当检验对象（命题 4.7）并允许撤回 |
| 本体学习 / FCA（16, 17, 18） | 背景/上层本体固定；本文把标度与精度一起纳入（命题 4.4/4.1） |
| 分割细化/互模拟（4–9） | 迁移系统固定、无精度阶梯与规范群；本文的终止条件是探针上限 $P_{\max}$ |
| 信息瓶颈（21） | $\beta$ 在同分布上扫粗化；本文的 $P$ 改变单元界定与关系语汇 |

## C. 本文声称的新颖点（引用 ledger 编号，非文献）

- **C-P1-01**：轴是动力学产物而非先验容器（相对于表示学习/本体学习的"给定空间"）。
- **C-P1-02**：结构是 $f(P)$：精度决定 $\mathcal S(P)$（相对于"结构客观、与观测无关"）。
- **C-P1-03**：学习 $=$ 发现空间本身（相对于 feature learning 的"给定空间嵌入"）。
- **C-P1-04**：粗粒化合法性靠关系态射不变性判据（相对于 RG 的"给定空间压缩"）。

## D. 核实状态

- 上述条目中未标 `[待核实]` 者为本稿作者据记忆确认存在、但**卷期页码仍建议定稿前逐条核对**的条目（尤其 12、14、19、21、24 的出版细节）。
- 2026-12-15 文献核实：原 `[待核实]` 条目已通过 Crossref 核实并回填 DOI（第 3/6/7/9/13/15/20/22/23 项；第 9 项原文 Myhill 1957 / Nerode 1958 未联网核实，改引 Kozen 1997 并保留说明）。

## 新增条目（Rev.16，方向 1 技术附件）

25. Lovász, L. (1967). Operations with structures. *Acta Mathematica Academiae Scientiarum Hungaricae*, 18(3–4), 321–328. DOI: 10.1007/BF02280291 `[verified: crossref]`
26. Dell, H., Grohe, M., & Rattan, G. (2018). Lovász Meets Weisfeiler and Leman. In *Proceedings of the 45th International Colloquium on Automata, Languages, and Programming (ICALP 2018)*, LIPIcs 107. arXiv:1802.08876 `[verified: arXiv; Crossref/LIPIcs DOI 未检得]`
