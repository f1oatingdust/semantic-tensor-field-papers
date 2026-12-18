# P8 紧凑内生几何表示：可递推压缩与不可压缩边界

> 状态：成稿 + Rev.2（第二轮修订：把 Q6-H1′ 的规模版否证/定死、描述版在 $w=O(1)$ 证成；新增命题 6.5′、定理 8.3、8.7、推论 8.4、8.8、命题 8.9、8.10）+ Rev.3（第三轮修订：O1 闭合——饱和阈值 $\Theta(n/\log n)$，定理 6.7/推论 6.8/命题 6.9；O3 否定闭合——命题 8.13 + 构造 8.14；O5 图型单目标类闭式——命题 8.14；原型 E9）。必读 `COMMON/brief-intrinsic-geometry.md` §8–§9、`COMMON/axioms.md`、`COMMON/corrigenda.md`、`COMMON/writing-guide.md`、`papers/p6-intrinsic-geometry/{paper.md,q6-exploration.md,claims.md}`、`experiments/q6-compression.md`、`experiments/q6_proto/results-实验数据/`。

## 稿件文件

- `paper.md` — 主稿（12 节 + 2 附录 + Rev 对齐注记，约 19.4k 汉字，`static-check.md` 读数 19396）
- `paper.tex` — 同一内容的 `ctexart` 版（导言区照抄 P6 `paper.tex` 第 1–15 行；已由 `latex/build.sh` 用 tectonic 0.17.0 实际编译（运行 `bash latex/build.sh` 生成 `latex/out/`；仓库不预放 PDF）；下列自检只覆盖静态结构）
- `md2tex.py` / `static-check.py` / `static-check.md` — 机械转换器、静态自检脚本与自检记录
- `claims.md` — C-P8-01..26 声称—证据对照表（含与 C-P6-13..19 的映射、不虚升声明；16..22 为 Rev.2 新增，23..26 为 Rev.3 新增）
- `refs.md` — 41 条参考文献（35 条 Crossref 核实并给 DOI，2 条 `[待核实]`，4 条仓库内文档；[41] 为 Rev.2 新增；Rev.3 未新增文献：引理 6.6 与 Paley–Zygmund 均为自包含/标准工具）
- `outline.md` — 章节—论证链—审稿问答—写作纪律自查

## 配套实验

- `experiments/p8-compression-formal.md` — 实验设计（H1–H6、判据 J1–J7、规格、证伪条件、运行前预期）
- `experiments/p8-e9-open-problems.md` — E9 设计/判据与读数（H9–H12、J10–J13；O1 两种阈值、与 E2 饱和率对照、图型类闭式、引理 6.6 校验）
- `experiments/p8-results.md` — 读数报告（E1–E9 表、与 P6 读数的交叉复现、局限清单）
- `experiments/p8_proto/` — 零依赖 Rust 原型（`src/main.rs`，`results-实验数据/{p8_output.txt,p8_results.json,p8_tables.tsv}`；Rev.2 新增 E7/E8，Rev.3 新增 E9a–E9d；第一/第二轮读数存档为 `results-实验数据/round1_p8_*`、`results-实验数据/round2_p8_*`）
  复跑：`CARGO_TARGET_DIR=$HOME/build/p8b-target cargo build --release --offline` 后执行
  `$HOME/build/p8b-target/release/p8_proto > results/p8_output.txt`（单次 ≈1.4 s，含 E1–E9；仅 E1–E8 的等价版本 ≈1.1 s）

## 主要结果（一句话版）

最粗精确压缩恒为值剖面商（定理 3.1，含唯一到双射）；答案信息预算 $\log_2c\le|\mathcal G|\log_2(nC_{\max}+2)$ ⇒ 三条指数通道（定理 3.2、推论 3.3）；查表下界不约束结构化描述（命题 3.5）；结构商可递推但"最粗商可递推 $\iff$ 行为商=双模拟商"（定理 4.4），相异代价族上指数级失败（定理 5.1）；$k=3n$ 随机目标饱和（定理 6.3）；$\varepsilon$-商上下界只差常数因子（定理 6.5）且例 B 上最优类数恰为 $\lceil2^n/(2\varepsilon+1)\rceil$（命题 6.5′）；投影商 poly 可算（定理 7.2）而最粗商构造 NP-困难（定理 7.3，SETH 下 $2^{\varepsilon|\mathcal R|}$、SCC 下 $2^{(1-\varepsilon)|J|}$，命题 8.10）；由此得到三难（定理 7.6）。

**Rev.2 的 Q6-struct 结论**：规模版（H1′-S）是**命题**——向量瓶颈在 $(|\mathcal G|,\log C_{\max})$ 而非树宽：路径族 $w=1$、$C_{\max}=1$、$d\le2$、$g=n$ 而 $c=2^n$（定理 8.3），而 $g=O(w)$ 时 $\exp(O(w\log n))$ 由定理 3.2 平凡成立（推论 8.4）；描述/编译版（H1′-D）在 $w=O(1)$ 时**已证**——分层证书（引理 8.6）+ 好树分解分桶消元（定理 8.7）给出 $V_G$ 的 poly 求值、$K_{\mathcal L}(V_G)=n^{O(w)}$ 与 poly 编译，**不需要规则度或权重的有界性**；副产品：定理 7.3 的困难性必靠无界树宽（推论 8.8），候选剖面的 $\le$-可实现性与 Pareto 前沿可 poly 判定（命题 8.9）。

**Rev.3 的 O1/O3/O5 结论**：**O1 闭合**——核向量联合界（定理 6.7）把饱和阈值定到 $\Theta(n/\log n)$（推论 6.8：$n/\log_2(n+1)\le k^*(n)\le\lceil9n/\log_2n\rceil+1$，E9a 读数常数 $\approx3.2$），P6 的 Q6-H2 猜想成立；失败概率的两区段见命题 6.9（$1-2^{-n}$ 级阈值 $=n+2\log_2n+\Theta(1)$）。**O3 否定闭合**——命题 8.13：相对误差 $\delta<1/(2(n+1))$ 的 poly 时间商蕴含 $\mathrm P=\mathrm{NP}$；构造 8.14（例 D）把树宽推到 $\Theta(n)$ 而不改 $c$，故树宽不是 $\varepsilon$-压缩的驱动参数。**O5 受限类闭合**——命题 8.14：$|A_r|\le1$、$|B_r|=1$、单目标时 $c=|\{d(\bot)\}\cup\{\min(d(\bot),d(a))\}|\le n+1$，$O(n^2+|\mathcal R|)$ 可算。仍开放：$w$ 无界时的编译（O2）、双模拟载体的指数下界（O4）、精确 $c$ 的一般情形（O5）、O1 的常数与非单位代价族、O3 的绝对 $\varepsilon\ge1$ 读法。

## 纪律

不改 `README.md`/`SERIES.md`/`COMMON/`/其它论文；不使用 git；全文命名中性；不伪称编译。
