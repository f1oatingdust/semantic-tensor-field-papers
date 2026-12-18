# P7 高阶离散关系几何：超图上的约束传播与变分

> 状态：成稿（≥6000 汉字，11 章 + 附录 A/B + Rev.2 修订日志）。串联承接 `papers/p6-intrinsic-geometry/` 的 Q3 否定结果，给出正理论。必读 `COMMON/brief-intrinsic-geometry.md`、`COMMON/corrigenda.md`、`COMMON/axioms.md`、`COMMON/writing-guide.md`。
> **Rev.2（本轮）**：把「$(\kappa,w)$ 联合刻画」这一开放问题证否（命题 6.8：两个实例 $\kappa(\mathcal I)=4$、$w=3$ 逐项相同，而 $\kappa(T)=4$ 与 $2$），补上 $\kappa(T)\le\kappa(\mathcal I)$（定理 5.6）、袋--join 定理（定理 6.6）、$\kappa$ 与 $tw$/$ghw$ 的单向控制（引理 6.5、命题 6.7）；并**修正**首版两处断言（推论 6.2 的「$w'\ge w$」作废；注 5.6 的「必要组合」改为「互不替代」）。结论：$(\kappa,w)$ 是**代价**参数对，不是**充分性**判据。新增 E4 判据实验与 4 条文献（[36]–[39]，已 Crossref 核实）。

## 稿件文件

- `paper.md` — 主稿（11 章 + 附录 A/B + Rev.2 修订日志，约 1.4 万汉字）
- `paper.tex` — LaTeX 稿（`ctexart`，xelatex；导言区照抄 P6 `paper.tex` 前 15 行；已由 `latex/build.sh` 用 tectonic 0.17.0 实际编译（运行 `bash latex/build.sh` 生成 `latex/out/`；仓库不预放 PDF）；以下为静态自检记录：括号/环境配对、无 Markdown 残留）
- `claims.md` — Q7-1..Q7-5 与 C-P7-01..20 声称—证据对照表（C-P7-15..20 为 Rev.2 新增）
- `refs.md` — 参考文献（禁止编造；逐条 DOI + `[verified: ...]`；Rev.2 新增 [36]–[39]）
- `outline.md` — 章节论证链（含 Rev.2 新增条目）

## 实验

- `experiments/p7-e1-hyperpath-sharing.md` — 树语义（Knuth）vs 共享语义（P6 状态 Bellman）
- `experiments/p7-e2-arity-topology.md` — $\kappa$ 阶数（parity 投影不可约）与 $\alpha$-无环性（四格见证）
- `experiments/p7-e3-width-elimination.md` — 桶消去与诱导宽度读数
- `experiments/p7-e4-width-measured.md` — **Rev.2 新增**：$\kappa$-分解的代价账、$ghw$/$tw$ 上界估计、$\kappa(T)$ 界检验与 $(\kappa,w)$ 反例
- `experiments/p7_proto/` — 零依赖 Rust 原型（`CARGO_TARGET_DIR=$HOME/build/p7-target cargo build --release --offline`）；子命令式分组为 XP1–XP4
- `experiments/p7_proto/results-实验数据/p7_proto_output.txt` — 全量原始读数（XP1–XP4）
- `experiments/p7_proto/results-实验数据/p7_proto_output_e123_baseline.txt` — 第一轮 XP1–XP3 原始读数（冻结基线，用于逐位核对；墙钟耗时字段每次运行不同，其余读数逐位相同）

## 未做（诚实清单，详见 `paper.md` §8.4 与 §10）

- $ghw$ 的**精确**值（只给消元式上界估计）；$ghw$ 的精确复杂度指数 `[待核实: 检索词 "hypertree width CSP complexity exponent"]`；
- 「比 $(\kappa,w)$ 更细的可算语法不变量」（候选：残差化的逐分量 $\kappa$）——Q7-2 的完整刻画仍为 `[缺口]`，但已证不可能由 $(\kappa,w)$ 闭合；
- 连续化（§7.3）、概率语义、共享语义的近似算法、状态相关代价的树语义。
