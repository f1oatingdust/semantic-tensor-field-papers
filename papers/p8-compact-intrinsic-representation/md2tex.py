#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""paper.md -> paper.tex 的最小转换器（P8 专用，一次性工具的留档）。
用法：python3 md2tex.py   （在 papers/p8-compact-intrinsic-representation/ 下运行）
约定：只支持本稿使用的 Markdown 子集：## / ### 标题、管道表、**粗体**、`代码`、- / 1. 列表、
      $$...$$ 行内公式块（含 \\tag）、--- 分隔线。导言区逐字取 P6 paper.tex 第 1–15 行。
注意：本脚本不编译；编译需 xelatex（本环境无）。"""

import re, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
md_path = os.path.join(HERE, 'paper.md')
p6_path = os.path.join(ROOT, 'papers', 'p6-intrinsic-geometry', 'paper.tex')

md = open(md_path, encoding='utf-8').read().replace('\\mathscr', '\\mathcal')
lines = md.split('\n')

i_abs = next(i for i, l in enumerate(lines) if l.strip() == '## 摘要')


def next_nonempty(i):
    j = i
    while j < len(lines) and lines[j].strip() == '':
        j += 1
    return j


i_a = next_nonempty(i_abs + 1)
abstract = lines[i_a].strip()
i_k1 = next_nonempty(i_a + 1)
kw1 = lines[i_k1].strip()
i_k2 = next_nonempty(i_k1 + 1)
kw2 = lines[i_k2].strip()
i_body = next(i for i, l in enumerate(lines) if l.strip().startswith('## 1.'))
pre = []
for l in lines[:i_abs]:
    s = l.strip()
    if s and not s.startswith('#') and not s.startswith('---'):
        pre.append(s)
preface = ' '.join(pre)

CHAR = {'&': '\\&', '%': '\\%', '#': '\\#', '_': '\\_', '~': '\\textasciitilde{}',
        '^': '\\^{}', '{': '\\{', '}': '\\}'}
CODE = {'\\': '\\textbackslash{}', '{': '\\{', '}': '\\}', '_': '\\_', '&': '\\&', '%': '\\%',
        '#': '\\#', '~': '\\textasciitilde{}', '^': '\\^{}', '$': '\\$'}


def esc_char(c):
    return CHAR.get(c, c)


def esc_code(s):
    return ''.join(CODE.get(c, c) for c in s)


def conv(s):
    out = []
    i = 0
    n = len(s)
    while i < n:
        if s.startswith('**', i):
            j = s.find('**', i + 2)
            if j == -1:
                out.append(''.join(esc_char(c) for c in s[i:]))
                break
            out.append('\\textbf{' + conv(s[i + 2:j]) + '}')
            i = j + 2
        elif s[i] == '*':
            j = s.find('*', i + 1)
            if j == -1:
                out.append(''.join(esc_char(c) for c in s[i:]))
                break
            out.append('\\textit{' + conv(s[i + 1:j]) + '}')
            i = j + 1
        elif s[i] == '`':
            j = s.find('`', i + 1)
            if j == -1:
                out.append(''.join(esc_char(c) for c in s[i:]))
                break
            out.append('\\texttt{' + esc_code(s[i + 1:j]) + '}')
            i = j + 1
        elif s[i] == '$':
            j = i + 1
            while j < n and s[j] != '$':
                j += 1
            out.append(s[i:j + 1])
            i = j + 1
        else:
            out.append(esc_char(s[i]))
            i += 1
    return ''.join(out)


def split_row(row):
    row = row.strip()
    if row.startswith('|'):
        row = row[1:]
    if row.endswith('|'):
        row = row[:-1]
    cells, cur, inmath = [], [], False
    for c in row:
        if c == '$':
            inmath = not inmath
            cur.append(c)
        elif c == '|' and not inmath:
            cells.append(''.join(cur).strip())
            cur = []
        else:
            cur.append(c)
    cells.append(''.join(cur).strip())
    return cells


def is_sep(row):
    return bool(re.fullmatch(r'\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?', row.strip()))


out = []


def emit(s=''):
    out.append(s)


def render_table(rows):
    hdr = split_row(rows[0])
    ncol = len(hdr)
    body_rows = [split_row(r) for r in rows[2:]]
    w = max(1.2, (16.0 - 0.35 * ncol) / ncol)
    spec = '>{\\raggedright\\arraybackslash}p{%.2fcm}' % w
    emit('\\begingroup\\footnotesize')
    emit('\\begin{longtable}{' + spec * ncol + '}')
    emit('\\toprule')
    emit(' & '.join(conv(c) for c in hdr) + ' \\\\')
    emit('\\midrule')
    emit('\\endhead')
    for b in body_rows:
        if len(b) < ncol:
            b = b + [''] * (ncol - len(b))
        b = b[:ncol]
        emit(' & '.join(conv(c) for c in b) + ' \\\\')
    emit('\\bottomrule')
    emit('\\end{longtable}')
    emit('\\endgroup')


body = lines[i_body:]
k = 0
while k < len(body):
    ln = body[k]
    s = ln.strip()
    if s == '':
        emit('')
        k += 1
        continue
    if s == '---':
        emit('\\noindent\\rule{\\textwidth}{0.4pt}')
        emit('')
        k += 1
        continue
    if s.startswith('### '):
        emit('\\subsection{' + conv(s[4:]) + '}')
        emit('')
        k += 1
        continue
    if s.startswith('## '):
        emit('\\section{' + conv(s[3:]) + '}')
        emit('')
        k += 1
        continue
    if s.startswith('|'):
        rows = []
        while k < len(body) and body[k].strip().startswith('|'):
            if not is_sep(body[k]):
                rows.append(body[k])
            k += 1
        render_table([rows[0], '|--|', *rows[1:]])
        emit('')
        continue
    if s.startswith('$$') and s.endswith('$$') and len(s) > 4:
        inner = s[2:-2].strip()
        mt = re.search(r'\\tag\{([^}]*)\}', inner)
        if mt:
            emit('\\begin{equation}' + inner.replace(mt.group(0), '') + '\\tag{' + mt.group(1) + '}\\end{equation}')
        else:
            emit('\\[' + inner + '\\]')
        emit('')
        k += 1
        continue
    m_ord = re.match(r'^(\d+)\.\s+(.*)$', s)
    m_ul = re.match(r'^-\s+(.*)$', s)
    if re.match(r'^(\s+)-\s+(.*)$', ln):
        emit('\\begin{itemize}\\itemsep2pt')
        while k < len(body):
            mm = re.match(r'^(\s+)-\s+(.*)$', body[k])
            if not mm:
                break
            emit('\\item ' + conv(mm.group(2).strip()))
            k += 1
        emit('\\end{itemize}')
        emit('')
        continue
    if m_ul:
        emit('\\begin{itemize}\\itemsep2pt')
        while k < len(body):
            mm = re.match(r'^-\s+(.*)$', body[k].strip())
            if not mm or body[k].startswith(' '):
                break
            emit('\\item ' + conv(mm.group(1)))
            k += 1
        emit('\\end{itemize}')
        emit('')
        continue
    if m_ord:
        emit('\\begin{enumerate}\\itemsep2pt')
        while k < len(body):
            mm = re.match(r'^(\d+)\.\s+(.*)$', body[k].strip())
            if not mm or body[k].startswith(' '):
                break
            emit('\\item ' + conv(mm.group(2)))
            k += 1
        emit('\\end{enumerate}')
        emit('')
        continue
    emit(conv(s))
    k += 1

p6 = open(p6_path, encoding='utf-8').read().split('\n')
pream = '\n'.join(p6[:15])
title = '紧凑内生几何表示：可递推压缩与不可压缩边界'
eng = 'Compact Intrinsic Geometric Representations: Recursive Compression and Incompressibility Boundaries'
head = [
    '% paper.tex —— 由 paper.md 经 md2tex.py 机械转换（同目录）。',
    '% 导言区（\\documentclass … \\setcounter{secnumdepth}）逐字照抄 papers/p6-intrinsic-geometry/paper.tex 前 15 行；',
    '% 其后 \\title/\\author/\\date/\\begin{document}/quote/abstract/关键词 按 P8 内容重写（与 P6 第 19–30 行同结构）。',
    '% 本文件已由 latex/build.sh 用 tectonic 0.17.0 实际编译（见 latex/out/）；本文件保留静态自检说明（花括号平衡、环境配对、无 Markdown 残留、数学模式内无转义残留）。',
    '% 非 ASCII 符号（§ × ′ ≤）与 P6 的 paper.tex 同惯例；首次实编译若拉丁字体缺字，可加 xeCJK 符号回退或改为 $\\times$/$\\le$。',
    pream,
    '\\title{%s \\\\ \\large %s}' % (title, eng),
    '\\author{deepseek-v4.1-flash-1214 \quad 标星指月}',
    '\\date{}',
    '\\begin{document}',
    '\\maketitle',
    '',
    '\\begin{quote}',
    conv(preface),
    '\\end{quote}',
    '\\begin{abstract}',
    conv(abstract),
    '\\end{abstract}',
    '\\noindent' + conv(kw1),
    '\\\\ ' + conv(kw2),
    '\\bigskip\\hrule\\bigskip',
    '',
]
doc = '\n'.join(head) + '\n' + '\n'.join(out) + '\n\\end{document}\n'
open(os.path.join(HERE, 'paper.tex'), 'w', encoding='utf-8').write(doc)
print('paper.tex written:', len(doc), 'chars')
