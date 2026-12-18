# P8 静态自检（static-check）

> 由 `static-check.py` 生成；**已实际编译**（tectonic 0.17.0，见 `latex/out/`；本文件只记录静态检查）。
> 复跑：`python3 md2tex.py && python3 static-check.py`。

## 1. 体量

| 项 | 读数 | 要求 | 判定 |
| --- | --- | --- | --- |
| `paper.md` 汉字数 | 20336 | ≥ 6000 | 通过 |
| `paper.md` 总字符 | 79235 | — | — |
| `paper.md` 行数 | 722 | — | — |
| `paper.tex` 总字符 | 86909 | — | — |
## 2. LaTeX 结构检查（纸面）

| 检查 | 读数 | 判定 |
| --- | --- | --- |
| 花括号平衡（{ − }，去注释） | 0 | 通过 |
| `$` 数量（剔除 `\$` 后）为偶数 | 3806 | 通过 |
| 环境配对（begin/end 计数） | begin={'document': 1, 'quote': 1, 'abstract': 1, 'enumerate': 30, 'longtable': 5, 'equation': 19, 'itemize': 12} | 通过 |
| Markdown 残留（行首 # / 行首 \| / `**` / 反引号） | 0 / 0 / 0 / 0 | 通过 |
| 数学模式内无 `\_`/`\^` 转义残留 | 0 | 通过 |
| `\tag` 全部落在 `equation` 内 | 19 / 19（2.1,2.2,2.3,3.1,3.2,4.1,4.2,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,7.1,8.1,8.2,8.4） | 通过 |
| 自包含（无 `\input`/`\include`） | 0 | 通过 |

## 3. 表格与尺寸

| 检查 | 读数 | 判定 |
| --- | --- | --- |
| 第 1 个 longtable 列数 / 总宽 | 4 列 / 14.60 cm | 通过（≤16cm） |
| 第 2 个 longtable 列数 / 总宽 | 3 列 / 14.94 cm | 通过（≤16cm） |
| 第 3 个 longtable 列数 / 总宽 | 5 列 / 14.25 cm | 通过（≤16cm） |
| 第 4 个 longtable 列数 / 总宽 | 3 列 / 14.94 cm | 通过（≤16cm） |
| 第 5 个 longtable 列数 / 总宽 | 3 列 / 14.94 cm | 通过（≤16cm） |

## 4. 引用与文献

| 检查 | 读数 | 判定 |
| --- | --- | --- |
| 正文引用编号 | 1..41（41 个不同编号） | — |
| 每个编号在 refs.md 有条目 | 缺失 [] | 通过 |
| `[待核实]` 条目（refs.md） | 4 处（2 条：Kautz–Selman 1992、Garey–Johnson 1979） | 已显式标注 |
| 已核实 DOI 条目 | 33 个 DOI | 已逐条联网核实 |

## 5. 复现（原型读数）

| 项 | 读数 |
| --- | --- |
| `experiments/p8_proto/results-实验数据/` | p8_output.txt, p8_results.json, p8_tables.tsv, round1_p8_output.txt, round1_p8_results.json, round2_p8_output.txt, round2_p8_results.json, round2_p8_tables.tsv |
| 单次运行耗时 | 第一轮 926.7–1258.1 ms；第二轮 1060.4–1255.9 ms（E1–E8）；第三轮 1260.7–1440.9 ms（E1–E9，5 次运行）；见 `p8_output.txt` 末行 |

## 6. 未做事项（诚实清单）

- 已由 `latex/build.sh` 用 tectonic 0.17.0 实际编译通过（见 `latex/out/` 与 `latex/build-notes.md`）；残留警告为缺字形（∎、─）与 Overfull 若干，不阻断编译。
- 未与外部 BDD/规划器对照；树宽族已有 E7 读数（参数 + 商大小），但**未实现定理 8.7 的分桶消元 DP**，故定理 8.7 没有与 $c$ 的对账实验。Rev.3 的 E9 已对定理 6.7 的联合界与命题 8.14 的闭式对账（$n\le48$ 解析 / $n\le12$ 全状态），但未对命题 8.13 做（也不可能做）实验验证。
- 未做 `git` 操作；未改 `README.md`/`SERIES.md`/`COMMON/`/其它论文。
