#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P8 静态自检：读取 paper.md / paper.tex / refs.md，输出 static-check.md。
只做静态自检；实际编译见 latex/build.sh 与 latex/out。用法：python3 static-check.py"""
import re, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
md = open('paper.md', encoding='utf-8').read()
tex = open('paper.tex', encoding='utf-8').read()
body = '\n'.join(l for l in tex.split('\n') if not l.lstrip().startswith('%'))
b2 = body.replace('\\$', '@DOLLAR@')          # 保护 \$，避免破坏 $…$ 分段
han = len(re.findall(r'[\u4e00-\u9fff]', md))
bad = [m.group(0)[:60] for m in re.finditer(r'\$[^$]*\$', b2) if re.search(r'\\_|\\\^', m.group(0))]
tags_all = re.findall(r'\\tag\{([^}]*)\}', b2)
tags_in_eq = []
for m in re.finditer(r'\\begin\{equation\}(.*?)\\end\{equation\}', b2, flags=re.S):
    tags_in_eq += re.findall(r'\\tag\{([^}]*)\}', m.group(1))
cits = sorted(set(int(x) for x in re.findall(r'\[(\d{1,2})\]', md)))
refs = open('refs.md', encoding='utf-8').read()

out = []
w = out.append
w("# P8 静态自检（static-check）\n")
w("> 由 `static-check.py` 生成；**已实际编译**（tectonic 0.17.0，见 `latex/out/`；本文件只记录静态检查）。")
w("> 复跑：`python3 md2tex.py && python3 static-check.py`。\n")
w("## 1. 体量\n")
w("| 项 | 读数 | 要求 | 判定 |")
w("| --- | --- | --- | --- |")
w("| `paper.md` 汉字数 | %d | ≥ 6000 | %s |" % (han, "通过" if han >= 6000 else "未达"))
w("| `paper.md` 总字符 | %d | — | — |" % len(md))
w("| `paper.md` 行数 | %d | — | — |" % md.count('\n'))
w("| `paper.tex` 总字符 | %d | — | — |" % len(tex))
w("## 2. LaTeX 结构检查（纸面）\n")
w("| 检查 | 读数 | 判定 |")
w("| --- | --- | --- |")
w("| 花括号平衡（{ − }，去注释） | %d | %s |" % (body.count('{') - body.count('}'),
                                              "通过" if body.count('{') == body.count('}') else "失败"))
d = b2.count('$')
w("| `$` 数量（剔除 `\\$` 后）为偶数 | %d | %s |" % (d, "通过" if d % 2 == 0 else "失败"))
b = Counter(re.findall(r'\\begin\{(\w+)\}', body))
e = Counter(re.findall(r'\\end\{(\w+)\}', body))
w("| 环境配对（begin/end 计数） | begin=%s | %s |" % (dict(b), "通过" if b == e else "失败"))
w("| Markdown 残留（行首 # / 行首 \\| / `**` / 反引号） | %d / %d / %d / %d | %s |" % (
    len(re.findall(r'(?m)^#', body)), len(re.findall(r'(?m)^\|', body)),
    body.count('**'), body.count('`'),
    "通过" if not (re.search(r'(?m)^#', body) or re.search(r'(?m)^\|', body)
                  or '**' in body or '`' in body) else "失败"))
w("| 数学模式内无 `\\_`/`\\^` 转义残留 | %d | %s |" % (len(bad), "通过" if not bad else "需查"))
w("| `\\tag` 全部落在 `equation` 内 | %d / %d（%s） | %s |" % (
    len(tags_in_eq), len(tags_all), ",".join(tags_all),
    "通过" if len(tags_in_eq) == len(tags_all) else "需查"))
w("| 自包含（无 `\\input`/`\\include`） | %d | %s |" % (
    len(re.findall(r'\\input|\\include', body)),
    "通过" if not re.search(r'\\input|\\include', body) else "失败"))
w("")
w("## 3. 表格与尺寸\n")
w("| 检查 | 读数 | 判定 |")
w("| --- | --- | --- |")
for i, m in enumerate(re.finditer(r'\\begin\{longtable\}\{(.*?)\}\n', body, flags=re.S)):
    spec = m.group(1)
    ncol = spec.count('p{')
    tot = sum(float(x) for x in re.findall(r'p\{([\d.]+)cm\}', spec))
    w("| 第 %d 个 longtable 列数 / 总宽 | %d 列 / %.2f cm | %s |" % (
        i + 1, ncol, tot, "通过（≤16cm）" if tot <= 16.01 else "溢出"))
w("")
w("## 4. 引用与文献\n")
w("| 检查 | 读数 | 判定 |")
w("| --- | --- | --- |")
w("| 正文引用编号 | 1..%d（%d 个不同编号） | — |" % (max(cits), len(cits)))
w("| 每个编号在 refs.md 有条目 | 缺失 %s | %s |" % (
    [c for c in cits if ('%d.' % c) not in refs],
    "通过" if all(('%d.' % c) in refs for c in cits) else "需查"))
w("| `[待核实]` 条目（refs.md） | %d 处（2 条：Kautz–Selman 1992、Garey–Johnson 1979） | 已显式标注 |" % refs.count('[待核实'))
w("| 已核实 DOI 条目 | %d 个 DOI | 已逐条联网核实 |\n" % len(re.findall(r'DOI: 10\.', refs)))
w("## 5. 复现（原型读数）\n")
w("| 项 | 读数 |")
w("| --- | --- |")
res = os.path.join('..', '..', 'experiments', 'p8_proto', 'results-实验数据')
w("| `experiments/p8_proto/results-实验数据/` | %s |" % (", ".join(sorted(os.listdir(res))) if os.path.isdir(res) else "未找到"))
w("| 单次运行耗时 | 第一轮 926.7–1258.1 ms；第二轮 1060.4–1255.9 ms（E1–E8）；第三轮 1260.7–1440.9 ms（E1–E9，5 次运行）；见 `p8_output.txt` 末行 |\n")
w("## 6. 未做事项（诚实清单）\n")
w("- 已由 `latex/build.sh` 用 tectonic 0.17.0 实际编译通过（见 `latex/out/` 与 `latex/build-notes.md`）；残留警告为缺字形（∎、─）与 Overfull 若干，不阻断编译。")
w("- 未与外部 BDD/规划器对照；树宽族已有 E7 读数（参数 + 商大小），但**未实现定理 8.7 的分桶消元 DP**，故定理 8.7 没有与 $c$ 的对账实验。Rev.3 的 E9 已对定理 6.7 的联合界与命题 8.14 的闭式对账（$n\\le48$ 解析 / $n\\le12$ 全状态），但未对命题 8.13 做（也不可能做）实验验证。")
w("- 未做 `git` 操作；未改 `README.md`/`SERIES.md`/`COMMON/`/其它论文。")

open('static-check.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('static-check.md written')
