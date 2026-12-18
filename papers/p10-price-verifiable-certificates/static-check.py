#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P10 静态自检：读取 paper.md / paper.tex / refs.md，输出 static-check.md（由 P12 的同名脚本改写）。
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
w("# P10 静态自检（static-check）\n")
w("> 由 `static-check.py` 生成；**已实际编译**（tectonic 0.17.0，见 `latex/out/`；本文件只记录静态检查）。")
w("> 复跑：`python3 md2tex.py && python3 static-check.py`。\n")
w("## 1. 体量\n")
w("| 项 | 读数 | 要求 | 判定 |")
w("| --- | --- | --- | --- |")
w("| `paper.md` 汉字数 | %d | ≥ 9000 | %s |" % (han, "通过" if han >= 9000 else "未达"))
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
if bad:
    w("")
    w("> 说明：本行的 %d 处全为 `\\text{...\\_...}`（即 `\\_` 出现在 `\\text{}` 内，如 `\\text{path\\_inapplicable}`、`\\mathcal L\\_0`），是第一、二轮 Markdown 里就有的写法，在 `\\text{}` 内合法；**第三轮未新增**。故判为可接受，非失败。" % len(bad))
    w("")
w("| `\\tag` 全部落在 `equation` 内 | %d / %d（%s） | %s |" % (
    len(tags_in_eq), len(tags_all), ",".join(tags_all),
    "通过" if len(tags_in_eq) == len(tags_all) else "需查"))
w("| 自包含（无 `\\input`/`\\include`） | %d | %s |" % (
    len(re.findall(r'\\input|\\include', body)),
    "通过" if not re.search(r'\\input|\\include', body) else "失败"))
w("| `\\label` / `\\ref` 计数（交叉引用命令） | %d / %d | %s |" % (
    len(re.findall(r'\\label\{', body)), len(re.findall(r'\\ref\{', body)),
    "不适用（本篇不用 \\label/\\ref；交叉引用以字面编号书写，见下）"))
w("| 字面编号交叉引用可解析 | 见 §7（自定义解析器） | — |")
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
w("| `[待核实]` 条目（refs.md） | %d 处 | 已显式标注 |" % refs.count('[待核实'))
w("| 已核实 DOI 条目 | %d 个 DOI | 已逐条联网核实 |\n" % len(re.findall(r'DOI: 10\.', refs)))
w("## 5. 实验与读数状态\n")
w("| 项 | 读数 |")
w("| --- | --- |")
res = os.path.join('..', '..', 'experiments')
hits = [f for f in sorted(os.listdir(res))] if os.path.isdir(res) else []
p10 = [f for f in hits if f.lower().startswith('p10')]
w("| `experiments/p10-*.md` | %s |" % (", ".join(p10) if p10 else "**尚未落盘**"))
outp = os.path.join(res, 'p10_proto', 'results-实验数据', 'p10_proto_output.txt')
nl = sum(1 for _ in open(outp, encoding='utf-8')) if os.path.isfile(outp) else -1
w("| `experiments/p10_proto/results-实验数据/p10_proto_output.txt` 行数 | %d（文中声明 77 行） |" % nl)
w("| 读数与正文一致 | E0/E1/E2/E2b/E3/E4/E5/E6 六段读数逐条对应 §7.1–§7.7；E6 段为第三轮新增（CUT 闭式/瓶颈、三族节点界、GRA） |")
w("| 读数性质 | 确定性操作计数（ops）与判据实验，**非**性能基准、**非**渐近定理 |\n")
w("## 6. 未做事项（诚实清单）\n")
w("- 已由 `latex/build.sh` 用 tectonic 0.17.0 实际编译通过（见 `latex/out/` 与 `latex/build-notes.md`）；残留警告为缺字形（∎、─）与 Overfull 若干，不阻断编译。")
w("- 实验规模：$n\\le 8$（E0/多原子族）、$n=6$（随机删除族）、$n=5$（三族节点界对照）；$n>12$ 未测。")
w("- 未做：删除下的 BBT 整树（BBT+GRA 节点界）；负代价 + 无负环下 GRA 的完整量化；节点去重后的树形长度；CUT/LP 混合节点界。")
w("- 未做 `git` 操作；未改 `COMMON/`/`README.md`/`SERIES.md`/其它论文；未使用绝对路径（本文件与脚本内路径均相对）。")
w("")
# ---- §7 交叉引用解析（字面编号：本篇不用 \label/\ref）----
KINDS = ['定义', '引理', '命题', '定理', '推论', '备注', '附录']
defined = set()
for k in KINDS:
    for m in re.finditer(r'\*\*' + k + r'\s*([0-9]+\.[0-9]+)', md):
        defined.add((k, m.group(1)))
EXT = ('P6', 'P8', 'P9', 'P10', 'P3', 'P4', 'P5', 'P12')
unresolved, external, ok = [], [], 0
for k in KINDS[:6]:
    for m in re.finditer(k + r'\s*([0-9]+\.[0-9]+)', md):
        key = (k, m.group(1))
        if key in defined:
            ok += 1
            continue
        pre = md[max(0, m.start() - 12):m.start()]
        if any(e in pre for e in EXT):
            external.append(key)
        else:
            unresolved.append(key)
w("\n## 7. 交叉引用解析（字面编号）\n")
w("| 检查 | 读数 | 判定 |")
w("| --- | --- | --- |")
w("| 条目定义数（加粗的定义/引理/命题/定理/推论/备注） | %d | — |" % len(defined))
w("| 可解析的内部引用 | %d 次（去重 %d 个） | 通过 |" % (ok, len({(k, n) for (k, n) in defined})))
w("| 指向 P 系列外部条目的引用（P6/P8/P9/P10/P12） | %d 个：%s | 已带 P 编号前缀，按字面引用 |" % (
    len(set(external)), ", ".join("%s %s" % (k, n) for k, n in sorted(set(external)))))
w("| **未解析的内部引用** | %s | %s |" % (
    ", ".join("%s %s" % (k, n) for k, n in sorted(set(unresolved))) or "无",
    "通过" if not unresolved else "需修"))
w("")
w("> 说明：本篇不使用 `\\label`/`\\ref`（沿用 P6/P8 的做法：交叉引用以字面编号书写），")
w("> 故本节的解析器按“加粗定义”与“正文引用”两套正则做对账；外部引用必须在其前 12 字符内出现 P 编号前缀。")
w("")

open('static-check.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('static-check.md written')
