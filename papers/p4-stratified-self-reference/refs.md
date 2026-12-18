# P4 参考文献（refs）

> 纪律：禁止编造。只列作者/年份/标题等可核对信息。已联网核实（Crossref / OpenAlex / zbMATH）者注明 DOI 与 `[verified: ...]`；确实无法核实者保留 `[待核实: 原因]`，不填虚假卷期页码。本稿未在正文使用任何未列出的文献。

## 已列条目（元数据已核实）

1. Gödel, K. (1931). *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I.* Monatshefte für Mathematik und Physik, 38, 173–198. DOI: 10.1007/BF01700692 `[verified: crossref]`
2. Tarski, A. (1936). *Der Wahrheitsbegriff in den formalisierten Sprachen.* Studia Philosophica, 1, 261–405（年份/卷页在文献中有 1935/1936 异说，见 Milne 2024, History and Philosophy of Logic 46:273–286, DOI: 10.1080/01445340.2024.2334173；zbMATH 评论记为 1935, 261–401）；英译 *The concept of truth in formalized languages*, in *Logic, Semantics, Metamathematics* (pp. 152–278), Oxford: Clarendon Press, 1956. `[verified: crossref(书评 10.2307/2270985); zbmath; crossref(Milne 2024)]`
3. Feferman, S. (1962). *Transfinite recursive progressions of axiomatic theories.* Journal of Symbolic Logic, 27(3), 259–316. DOI: 10.2307/2964649 `[verified: crossref]`
4. Russell, B., & Whitehead, A. N. (1910). *Principia Mathematica*, Vol. I. Cambridge: Cambridge University Press（第 1 版 1910–1913，三卷；据 Grattan-Guinness 2005, DOI: 10.1016/B978-044450871-3/50142-X）. `[verified: crossref(书评/Grattan-Guinness 2005)]`
5. Coquand, T., & Huet, G. (1988). *The Calculus of Constructions.* Information and Computation, 76(2–3), 95–120. DOI: 10.1016/0890-5401(88)90005-3 `[verified: crossref]`
6. Girard, J.-Y. (1972). *Interprétation fonctionnelle et élimination des coupures de l'arithmétique d'ordre supérieur.* Thèse de doctorat, Université Paris VII. `[待核实: Crossref、OpenAlex、zbMATH、theses.fr 均未检得该 1972 年法国国家博士论文的权威记录（无 DOI）；作者/年份/题名按通行著录保留，未编造卷期页码]`
7. McCarthy, J. (1960). *Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I.* Communications of the ACM, 3(4), 184–195. DOI: 10.1145/367177.367199 `[verified: crossref]`
8. Smith, B. C. (1984). *Reflection and semantics in Lisp.* In Proceedings of POPL '84 (pp. 23–35). ACM. DOI: 10.1145/800017.800513 `[verified: crossref]`
9. Taha, W., & Sheard, T. (2000). *MetaML and multi-stage programming with explicit annotations.* Theoretical Computer Science, 248(1–2), 211–242. DOI: 10.1016/S0304-3975(00)00053-0 `[verified: crossref]`
10. Davies, R., & Pfenning, F. (2001). *A modal analysis of staged computation.* Journal of the ACM, 48(3), 555–604. DOI: 10.1145/382780.382785 `[verified: crossref]`

## 新增条目（原"仅作概念/检索方向提及"项经核实）

11. Barendregt, H. P. (1997). *The impact of the lambda calculus in logic and computer science.* Bulletin of Symbolic Logic, 3(2), 181–215. DOI: 10.2307/421013 `[verified: crossref/openalex]`（de Bruijn criterion / 小内核证明检查器传统的标准出处）
12. Maes, P. (1987). *Concepts and experiments in computational reflection.* In Proceedings of OOPSLA '87 (pp. 147–155). ACM. DOI: 10.1145/38765.38821 `[verified: crossref]`（反射架构综述方向）
13. Beklemishev, L. (2014). *Positive provability logic for uniform reflection principles.* Annals of Pure and Applied Logic, 165(1), 82–105. DOI: 10.1016/j.apal.2013.07.006 `[verified: crossref]`（反射原则/证明论逻辑方向；另见 [3]）
14. Palmgren, E. (1998). *On universes in type theory.* In Twenty Five Years of Constructive Type Theory (pp. 191–204). Oxford University Press. DOI: 10.1093/oso/9780198501275.003.0012 `[verified: openalex]`（依赖类型论宇宙层级与 Girard 悖论方向；另见 [5]）

## 引用纪律自查

- 未虚构任何期刊卷期页码、DOI、接收率、审稿周期或期刊政策。
- 第 1–5、7–14 条的作者/年份/标题/卷期页与 DOI 均经 Crossref/OpenAlex/zbMATH API 核实；仅第 6 条（Girard 1972 博士论文）保留 `[待核实]` 并写明原因。
- 实验读数来自本仓 `experiments/p4-minimal-reflection/` 实测输出，未引用外部读数。

## 新增条目（Rev.16，方向 2 技术附件）

15. Kripke, S. (1975). Outline of a theory of truth. *The Journal of Philosophy*, 72(19), 690–716. DOI: 10.2307/2024634 `[verified: crossref]`
16. Fitting, M. (1985). A Kripke–Kleene semantics for logic programs. *The Journal of Logic Programming*, 2(4), 295–312. DOI: 10.1016/S0743-1066(85)80005-4 `[verified: crossref]`
