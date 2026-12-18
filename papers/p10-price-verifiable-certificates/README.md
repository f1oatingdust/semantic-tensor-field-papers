# P10 可验证的最优性：price 夹逼、切割下界与最优性证书

> 系列论文 P10（承 P6 §7）。定位：把"三问"与上下界证书发展成正式论文——形式化、证书与三值验证器、判定层与证书长度、**分支限界的精确翻译**、长度下界层次与失效边界、实验、最强反驳的显式回应。
> **修订**：第 2 轮已关闭原 §4.6 缺口 2（B&B→cert 翻译），新增 §3.4/§4.6/§4.7/§4.8、实验 `p10-e3`/`p10-e4`、claims C-P10-13..18，并按新文献把"可验证最优性证书"这一想法记为已有工作（见 C-P10-10(b)）。
> **第 3 轮修订**：新增 §3.5（定义 3.10–3.11 GRA 族）、§4.10（命题 4.24–4.27）、§7.7（E6）、实验 `p10-e5-cut-and-potential.md`、claims C-P10-19..21；**撤回** §4.2/§8.3 的"CUT 族验证实为 $2^n$ 重算"（命题 4.24、4.25 给出闭式与瓶颈等价）；§4.9 之 3（删除下的完备族）与 §4.10 之 4（CUT 重算）关闭；新增引用 [47,48]。
> 上游依赖：`COMMON/brief-intrinsic-geometry.md` §7–§9、`COMMON/corrigenda.md`（修正 6）、`COMMON/axioms.md`（A4/$\mathcal L_0$/$\Pi$）、`papers/p6-intrinsic-geometry/paper.md` §7 与 §12、`papers/p4-stratified-self-reference/paper.md`（$\mathcal L_0$ 与三/四值判定）、`experiments/p6-e4-bounds.md`。

## 稿件文件

- `paper.md` — 主稿（汉字总数约 19.2k，摘要约 649 字）
- `paper.tex` — LaTeX 版（`ctexart`；由 `md2tex.py` 机械生成，导言区照抄 P6 `paper.tex` 前 15 行，标题/摘要按同体例替换为 P10 的）；`static-check.py` 输出 `static-check.md`（环境配对、括号平衡、无 markdown 残留、10 张 longtable 宽度、交叉引用 41/41 可解析），已由 `latex/build.sh` 用 tectonic 0.17.0 实际编译（运行 `bash latex/build.sh` 生成 `latex/out/`；仓库不预放 PDF）；本行以下为静态自检记录
- `claims.md` — C-P10-01..C-P10-21 声称—证据对照表（状态含"条件已证"；C-P10-11 为"大部分关闭"，C-P10-18 为"部分关闭"；第 3 轮新增 C-P10-19..21）
- `refs.md` — 参考文献 1–48（Crossref 核实；含 `[待核实]` 登记 5 条；第 3 轮新增 [47,48]）
- `outline.md` — 结构大纲、命题清单、写作决策与复现命令
- `md2tex.py` / `static-check.py` / `static-check.md` — 第三轮新增的转换与静态自检脚本及其输出（`python3 md2tex.py && python3 static-check.py`）
- 实验（跨目录）：`experiments/p10-e0-bounds-ladder.md`、`p10-e1-verifier-controls.md`、`p10-e2-certificate-tradeoff.md`、**`p10-e3-bb-cert-translation.md`、`p10-e4-negcost-nonmonotone.md`、`p10-e5-cut-and-potential.md`**；原型 `experiments/p10_proto/`；读数 `experiments/p10_proto/results-实验数据/p10_proto_output.txt`（77 行）

## 一句话结论

夹逼的数学内核是已有基础；本篇的增量是：可检查接口（三值验证器）、三问的见证类型分离、"**分支限界树→证书**"的翻译定理（长度 $O(|\mathfrak T|(\ell_{\max}+n))$，单节点树即四族证书）、证书长度与完备性的量化——**短证书（LP 对偶）不完备，完备证书（DP 势函数）长 $2^{|N|}$，"对所有实例都短又完备" $\Rightarrow\mathrm{NP}=\mathrm{coNP}$**——以及负代价/删除规则的失效边界。第二轮新增：树形证书在 200 实例上 200/200 闭合（单节点 LP/DP 各 30/200），加性族间隙 $1-O(1/\log|J|)$ 的显式实例族，以及在 $|J|=20$ 的实例上树形证书 3107 字段即可闭合而 DP 要 $2^{20}$ 字段。 **第 3 轮新增**：CUT 族的层级版有闭式（$O(|\mathcal R|n)$）、一般 sup 版等于瓶颈值（$O(|\mathcal R|^2+|\mathcal R|n)$）——故第二轮"CUT 需枚举 $2^n$"已撤回，但两族结构性不完备（相对间隙 $\to1$）；删除/非单调情形有了**完备**的可验证证书族 GRA（状态图势函数 + 反向闭性，长度 $2^{|J|}$，随机删除族 200/200 闭合 vs 删除松弛 35/200），且多项式长度版等价于 $\mathrm{NP}=\mathrm{coNP}$。
