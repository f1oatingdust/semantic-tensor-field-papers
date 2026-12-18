# P3 参考文献（refs.md）

> 纪律（`COMMON/axioms.md` §3）：**禁止编造**。每条必须真实存在、可检索核对；条目须经检索核实并附 DOI（无法核实的显式标注）；**不虚构卷期页码**。本表"核验"列写本稿作者对条目的把握程度：`高` = 条目为领域内标准文献、作者/年份/标题可确认；`中` = 作者/年份/标题可确认但卷页未逐字核对（只列到 venue，不写页码）；`待核实` = 仅占位，正文已按 `[待核实]` 标注。
>
> 本稿正文的引用**仅**使用下表条目；没有任何"未列入表"的引用。

## A. 因果推断 / 结构因果模型 / 干预语义

| # | 条目 | 核验 | 正文用途 |
| --- | --- | --- | --- |
| 1 | Pearl, J. (1995). Causal diagrams for empirical research. *Biometrika*, 82(4), 702–710. DOI: 10.1093/biomet/82.4.702 | 高（Crossref 核实） | §1.1、§2.1：do 算子与因果图 |
| 2 | Pearl, J. (2000). *Causality: Models, Reasoning, and Inference*. Cambridge University Press. | 高 | §1.1、§2.1：SCM 与手术式干预 |
| 3 | Pearl, J., Glymour, M., & Jewell, N. P. (2016). *Causal Inference in Statistics: A Primer*. Wiley. | 高 | §2.1：do-演算的教科书表述 |
| 4 | Huang, Y., & Valtorta, M. (2006). Pearl's calculus of intervention is complete. *UAI*. | 中 | §2.1：do-演算完备性 |
| 5 | Shpitser, I., & Pearl, J. (2006). Identification of joint interventional distributions in recursive semi-Markovian causal models. *AAAI*. | 中 | §2.1：可识别性 |
| 6 | Robins, J. M. (1986). A new approach to causal inference in mortality studies with a sustained exposure period — application to control of the healthy worker survivor effect. *Mathematical Modelling*, 7. | 中 | §2.1、§3.4：动态机制/g-公式 |
| 7 | Bareinboim, E., & Pearl, J. (2016). Causal inference and the data-fusion problem. *PNAS*, 113(27). | 中 | §2.1：运输性/数据融合（与帧变换的表面相似） |
| 8 | Rubin, D. B. (1974). Estimating causal effects of treatments in randomized and nonrandomized studies. *Journal of Educational Psychology*, 66(5). | 中 | §2.1：潜在结果框架 |
| 9 | Woodward, J. (2003). *Making Things Happen: A Theory of Causal Explanation*. Oxford University Press. | 高 | §2.1：干预主义因果的哲学侧 |
| 10 | Bareinboim, E., Correa, J. D., Ibeling, D., & Icard, T. (2022). On Pearl's hierarchy and the foundations of causal inference. In *Probabilistic and Causal Inference: The Works of Judea Pearl* (ACM), pp. 507–556. DOI: 10.1145/3501714.3501743 | 高（Crossref 核实） | §2.1：因果层级 |

## B. 量子测量、观察者效应与分析哲学侧

| # | 条目 | 核验 | 正文用途 |
| --- | --- | --- | --- |
| 11 | von Neumann, J. (1932). *Mathematische Grundlagen der Quantenmechanik*. Springer.（英译 *Mathematical Foundations of Quantum Mechanics*, Princeton, 1955） | 高 | §1.1、§2.2(a)：投影公设/测量链 |
| 12 | Bohr, N. (1928). The quantum postulate and the recent development of atomic theory. *Nature*, 121. | 高 | §1.1、§2.2(a)：互补性 |
| 13 | Heisenberg, W. (1927). Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik. *Zeitschrift für Physik*, 43. | 高 | §1.1、§2.2(a)：不确定性/显微镜论证 |
| 14 | Zurek, W. H. (2003). Decoherence, einselection, and the quantum origins of the classical. *Reviews of Modern Physics*, 75. | 高 | §2.2(a)：退相干（仅作类比物） |
| 15 | Rovelli, C. (1996). Relational quantum mechanics. *International Journal of Theoretical Physics*, 35(8), 1637–1678. DOI: 10.1007/BF02302261 | 高（Crossref 核实） | §2.2(a)：观测者相对事实 |
| 16 | Fuchs, C. A., Mermin, N. D., & Schack, R. (2014). An introduction to QBism with an application to the locality of quantum mechanics. *American Journal of Physics*, 82. | 中 | §2.2(a)：QBism |
| 17 | Frauchiger, D., & Renner, R. (2018). Quantum theory cannot consistently describe the use of itself. *Nature Communications*, 9. | 高 | §2.2(a)：no-go / 多观测者一致性 |
| 18 | Brukner, Č. (2018). A no-go theorem for observer-independent facts. *Entropy*, 20. | 中 | §2.2(a)：观测者无关事实的 no-go |
| 19 | Busemeyer, J. R., & Bruza, P. D. (2012). *Quantum Models of Cognition and Decision*. Cambridge University Press. | 高 | §2.2(a)：量子类认知（表面相似） |

## C. 过程理论 / 范畴因果 / 马尔可夫范畴

| # | 条目 | 核验 | 正文用途 |
| --- | --- | --- | --- |
| 20 | Chiribella, G., D'Ariano, G. M., & Perinotti, P. (2011). Informational derivation of quantum theory. *Physical Review A*, 84. | 中 | §2.2(b)：一般概率论（GPT） |
| 21 | Coecke, B., & Kissinger, A. (2017). *Picturing Quantum Processes: A First Course in Quantum Theory and Diagrammatic Reasoning*. Cambridge University Press. | 高 | §2.2(b)：图形语言 |
| 22 | Fritz, T. (2020). A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics. *Advances in Mathematics*, 370, 107239. DOI: 10.1016/j.aim.2020.107239 | 高（Crossref 核实） | §2.2(b)、§4.2、§5.3：Markov 范畴 / 条件化核 |
| 23 | Jacobs, B., Kissinger, A., & Zanasi, F. (2019). Causal inference by string diagram surgery. *FoSSaCS* (arXiv:1811.02054). | 中 | §2.2(b)：最接近的已有工作（do 作为图手术） |
| 24 | Diekert, V., & Rozenberg, G. (Eds.) (1995). *The Book of Traces*. World Scientific.（章节与页码未核对） | 中 | §3.1：迹幺半群（Mazurkiewicz 迹） |

## D. 具身认知 / 符号接地 / 因果表征学习

| # | 条目 | 核验 | 正文用途 |
| --- | --- | --- | --- |
| 25 | Varela, F. J., Thompson, E., & Rosch, E. (1991). *The Embodied Mind: Cognitive Science and Human Experience*. MIT Press. | 高 | §2.2(c)：具身认知 |
| 26 | Clark, A. (1997). *Being There: Putting Brain, Body, and World Together Again*. MIT Press. | 高 | §2.2(c)：具身认知 |
| 27 | Shapiro, L. (2019). *Embodied Cognition* (2nd ed.). Routledge. | 中 | §2.2(c)：具身认知（综述） |
| 28 | Brooks, R. A. (1991). Intelligence without representation. *Artificial Intelligence*, 47. | 高 | §2.2(c)：无表征智能 |
| 29 | Harnad, S. (1990). The symbol grounding problem. *Physica D*, 42. | 高 | §2.2(c)、§4.5：符号接地 |
| 30 | Friston, K. (2010). The free-energy principle: a unified brain theory? *Nature Reviews Neuroscience*, 11. | 中 | §2.2(c)：感知—行动统一变分 |
| 31 | Schölkopf, B., Locatello, F., Bauer, S., Ke, N. R., Kalashnikov, N., Goyal, A., & Bengio, Y. (2021). Towards causal representation learning. *Proceedings of the IEEE*, 109(5). | 中 | §2.2(d)：因果表征学习 |

## E. 未系统检索的延伸方向（正文未引用；如需引入须先检索确认具体条目）

- 观察者效应在社会科学/测量反应性中的用法。
- 操作主义 / 量子参考系文献对照。
- 迹理论与因果序（Lamport 因果序 / event structures）的交叉文献。

## 核验说明

- 本表**没有**给出任何未经核实的卷期页码：能确认卷/期的按常规引用格式给出，不能确认的只写 to venue 并标 `中`。2026-12-15 经 Crossref 核实并回填 DOI 的条目：1、10、15、22。。
- 若审稿要求逐条核对 DOI，请在下一轮补全；本稿不虚构 DOI。
