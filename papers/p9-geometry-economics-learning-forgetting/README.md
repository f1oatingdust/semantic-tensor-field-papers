# P9 学习与遗忘的几何经济学：计算几何的动态重构

> 状态：成稿（初版）。定位：把 P6 §8–§9 的骨架发展为正式理论论文。必读 `COMMON/axioms.md`、`COMMON/corrigenda.md`、`COMMON/writing-guide.md`、`COMMON/brief-intrinsic-geometry.md` §6–§9。

## 稿件文件

- `paper.md` — 主稿（10 章 + 附录 A/B，约 1.0 万汉字）
- `claims.md` — `C-P9-01..10` 声称—证据对照表（含缺口 G-P9-1..9、证伪判据 F1–F7、对 COMMON 的建议）
- `refs.md` — 参考文献（[ref 1–31]，逐条 Crossref/arXiv 核实，无 `[待核实]` 残留）
- `outline.md` — 章节论证链与实验对应
- `paper.tex` — LaTeX 版（`ctexart`；导言区照抄 P6 `paper.tex` 前 30 行；静态自检通过，**未在本机编译**，见文件头说明）

## 关联实验与原型

- `experiments/p9-e1-jm-structure.md` — E1：$\mathcal J$ 的组合结构（穷举 vs 前缀 vs 边际贪心、次模性、单宏命中）
- `experiments/p9-e2-lambda-phase-transition.md` — E2：$\lambda$ 相变（argmin 单调性、折点、跨宏跳跃）
- `experiments/p9-e3-invalidation-and-drift.md` — E3：失效（过时记录、不可靠宏）、漂移遗忘阈值、互补反例
- `experiments/p9_proto/` — 零依赖 Rust 原型（`src/main.rs`、`Cargo.toml`、`results-实验数据/p9_proto_output.txt`、`results-实验数据/run_meta.txt`）

## 三条最需要读者检查的地方

1. 命题 3.2（选项单调性）与命题 3.3（不可靠宏仍降 $V$）能否被接受为"Q5 必须拆成两条"的理由。
2. 命题 5.2 的单调性只在**嵌套链**上成立；跨宏跳跃（E2）是否足以支撑"单宏阈值不可用"的结论。
3. 命题 5.4 的互补反例是否削弱了整个"几何经济学"纲领（我们的回答是：它把贪心从定理降级为受条件约束的启发式，并给出可检验的条件 (OS)）。
