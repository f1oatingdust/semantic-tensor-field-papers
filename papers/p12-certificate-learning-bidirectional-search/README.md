# P12 可验证的证书学习与双向知识搜索

> 状态：成稿（定理 + 开放问题）。必读 `COMMON/axioms.md`、`COMMON/corrigenda.md`、`COMMON/writing-guide.md`、`applications/combinatorial-explosion/feasibility-check.md`（引理 A–F、命题 G、定理 H、命题 I/J/K、缺口 G1–G7）、`papers/p10-price-verifiable-certificates/paper.md`（定义 3.1、3.8–3.9、推论 4.7、定理 4.15）、`papers/p6-intrinsic-geometry/paper.md` §6、`papers/p9-geometry-economics-learning-forgetting/paper.md` §3。
>
> **定位**：把可行性检查稿的方向 3（证书导向 nogood）与方向 5（单调逆规则 + 双向）合并为一篇，统一叙事落在"下闭集"这一共同货币上（定理 5.2）。**不称首创、不写"新范式"**；早停（G4，第三轮**部分闭合**：两条判据已证、渐近速度未证）、$Q$ 空间规模（G5）等七条缺口逐条登记并写成研究票。
>
> **不修改** `README.md`、`SERIES.md`、`COMMON/`、其它论文与 `experiments/`；不使用 git；全文命名中性。

## 稿件文件

- `paper.md` — 主稿（8 节 + 附录 A/B/C/D；正文约 2.2 万汉字；第二轮修订新增备注 3.4′ 与 §5.5 的 E1b/E1c 读数；**第三轮修订新增 §5.4 的定义 5.11/5.12、命题 5.13、定理 5.14/5.15、命题 5.16、备注 5.17/5.18，§5.5 的 J8/J9 与 G4 读数，附录 C.4**）
- `paper.tex` — 同一内容的 `ctexart` 版（导言区照抄 `papers/p6-intrinsic-geometry/paper.tex` 前 15 行；由 `md2tex.py` 机械转换；已由 `latex/build.sh` 用 tectonic 0.17.0 实际编译（运行 `bash latex/build.sh` 生成 `latex/out/`；仓库不预放 PDF）；下列自检只覆盖静态结构，只做静态自检）
- `md2tex.py` / `static-check.py` / `static-check.md` — 机械转换器、静态自检脚本与自检记录（照 P8 的两个脚本改写：路径与标题按本篇替换）
- `claims.md` — C-P12-01..21 声称—证据对照表（含与可行性检查稿的映射、状态分布、不虚升声明；C-P12-18 与 C-P12-21 是**读数行**、非定理；C-P12-16 第三轮从"开放"改为"已证（条件化 (H)）/ 开放（渐近）"）
- `refs.md` — 33 条文献 + 5 条系列内部文档（31 条 Crossref 核实并回填 DOI；2 条 `[待核实]`；每条写"与本文差异"）
- `outline.md` — 章节—论证链—审稿预演—写作纪律自查—与相邻论文分工

## 主要结果（一句话版）

**§2–§3（学习侧）**：引理 A（$S\subseteq S'\Rightarrow V_G(S')\le V_G(S)$，M0）＋定理 B（合法引理 $\lambda=(S_\lambda,L_\lambda,\mathfrak P_\lambda)$ 对一切 $S\subseteq S_\lambda$ 给 $V_G(S)\ge L_\lambda$，即把单状态下界免费传播到 $\downarrow S_\lambda$）＋推论 C（$L=+\infty$ 即经典 nogood）＋定理 3.8（引理增强搜索：剪枝不丢最优解、终止即最优、证书组装 JL1–JL3——检查位置由 $T_{S_v}$ 移到 $T_{S_\lambda}$，同一引理只查一次）＋命题 3.11（支配 = 乘积序 Pareto 前沿，修正了原稿"覆盖更大且下界更大才算支配"的正确形式）＋命题 3.12（前沿规模的 Sperner 型上界）。

**§4（对偶侧）**：命题 4.2（弱前置等价）＋定理 4.5（$V_G(S)=\min_{Q\subseteq S}\widehat V(Q)$，双向等式）＋命题 4.7（最优路径处处紧 meet）＋命题 4.10/定理 4.11/命题 4.12（meet soundness / 穷尽最优 / 支配）＋命题 4.16、4.17（CUT 族 = 二值势 $h_X$；COVER 族 = 忽略前置的松弛回归图上的对偶值，并顺带把 $\operatorname{price}\ge L_{\mathrm{cover}}$ 由定理 4.5 导出）。

**§5（合并）**：定理 5.2（共同货币定理：合法引理 ⟺ $\downarrow S_\lambda$ 上的下界 ⟺ $\widehat V$ 在该下闭集上的下界）＋定理 5.7（CG-BS 的正确性完全来自两侧各自，合并只提供速度）＋命题 5.9（朴素早停判据被 $J=\{a,b,c\}$ 的小实例反证：$U=4$ 触发而 $\operatorname{price}=3$）。

**§5.4（第三轮，G4 部分闭合）**：停机数据与可接受判据的形式化（定义 5.11/5.12）；gap 引理与最优链三情形（命题 5.13）；**两条 sound 早停判据**——$C_{\mathrm{cut}}$：$G_f+B_b\ge U$（定理 5.14）；$C_{\mathrm{cov}}$：$\forall S\in C_f,\ g(S)+\ell^\ast(S)\ge U$，$\ell\le\widehat V$ 可计算（定理 5.15，取 $\ell=\widehat V^{-}$ 即 P10 的 $L_{\mathrm{cover}}$ 封口）；成对型判据恒真因此无信息（备注 5.17）；覆盖口径在可行实例上做不到"两侧各半"（命题 5.16）。前提 (H)：M0、Dijkstra 序、**完整 meet 检测**。**只证"停对了"，未证"停得早"**（渐近仍属 G5）。

**七条缺口**：G1 状态相关代价（已给反例与恢复条件 (R1)/(R2)，M1 下的 J1 改判未做）；G2 求和族跨树相容（给了充分条件 (N1)，未证可维护）；G3 novelty 边界；G4 早停（**部分闭合**：判据两条已证、反例族与退化命题已证；非平凡性的渐近陈述开放）；G5 $Q$ 空间规模与 meet 检测成本；G6 常数代价；G7 与 P10 下界族接口（部分闭合）。

## 配套实验

- 实验读数见 `experiments/p12-e1-certificate-lemmas.md`、`experiments/p12-e2-dual-bidirectional.md`、`experiments/p12-e3-early-stop.md` 与 `experiments/p12_proto/results-实验数据/p12_proto_output.txt`（零依赖 Rust 实跑，J1–J9 已回填 `paper.md` §5.5）。
- **第三轮修订新增**（`p12_proto` 的 G4/G4sim 两段）：对齐停机数据扫描（6 组族 88,338 点：$C_{\mathrm{cut}}$/$C_{\mathrm{cov}}$/`K0` 误停 0，`K2` 误停 3,787 例，`K3` 恒真型 94 例）与平衡交替仿真（$n=8$：穷尽 65.10 次弹出 vs $C_{\mathrm{cut}}$ 15.57 vs 纯前向 27.42）。E1/E1b/E1c/E2/J7 的 143 行旧读数**逐位不变**（只有单次计时行变化）。
- **第二轮修订新增**（`p12_proto` 的 E1b/E1c 两段）：
  - **四族独立验证器**（`cover`/`cut`/`lp`/`dead`，**不读精确值表 $V$**）在 2×5120 个 (seed, 状态) 上接受 5120/5120、对"更强声明"变异拒绝 5120/5120、重算下界从不超过 $V_G$；
  - **在线引理学习**（空库起步、搜索中生成、乘积序 Pareto 维护、跨运行重跑）= **读数行、无定理**：可行族节点数 408→387（−5.1%，逐例 4/20 提升、16/20 持平），重跑 372（7/20 提升、1/20 变差）；不可行族 530→244→20；生成成本 `gen_ops` 与节点数必须一起读（`cover` 约 740 倍于基线搜索本身）。
  - E2（J1/J2/J7）与 G1 边界读数本轮**未变**（只有单次计时行随运行波动）。
  - E2/J7 的复现口径说明：命题 5.9 的 $U=4$ 只在"meet 检测只比前沿对"时出现；完整检测下该数据点 $U=3$（§5.4 的口径修正），同一实例的误停落到另一个数据点（弹出 2 次，$U=4$）。
- 附录 C 的两个小算例是**作者自校验**（枚举状态、按 P10 命题 4.14 求 $V_G$、按定义 4.4 求 $\widehat V$、穷尽 meet 核对定理 4.5/4.11/5.2），**不计为 experiments 读数**；与落盘读数冲突时以落盘为准。

## 纪律

不改 `README.md`/`SERIES.md`/`COMMON/`/其它论文/`experiments/`；不使用 git；不伪称编译；正文不出现旧项目名与绝对路径；`[待核实]` 条目不作论证支柱。
