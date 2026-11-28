#!/usr/bin/env python3
"""Build paperm.tex (LaTeX article, the style of the other AFM papers) from PAPER.md.

Pipeline: PAPER.md --(strip title/provenance, split abstract)--> pandoc -t latex --> post-process
(heading levels/numbers, `File:line` -> linked \\src, Unicode -> math outside code, tables, verbatim)
--> paperm.tex --> xelatex twice.

The markdown stays the working source; paperm.tex is the typeset artifact of record.
"""
import re
import subprocess

SRC = 'PAPER.md'
OUT = 'paperm.tex'
COMMIT = '4a66462'
REPO = 'https://github.com/jpbald93/paperm_plane_curves'

PREAMBLE = r"""\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{fontspec}
\setmainfont{Latin Modern Roman}
\setsansfont{Latin Modern Sans}
\setmonofont{DejaVu Sans Mono}[Scale=0.86]
\usepackage{xcolor}
\usepackage{booktabs}
\usepackage{array}
\usepackage{calc}
\usepackage{longtable}
\usepackage{seqsplit}
\usepackage{fancyvrb}
\usepackage{fvextra}
\fvset{breaklines=true,breakanywhere=true,fontsize=\small}
\usepackage[hidelinks]{hyperref}
\usepackage{url}

\providecommand{\textquotesingle}{'}
\providecommand{\textquotedbl}{"}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}

\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}

% A declaration of the development; the anchors resolve against the pinned tree.
\newcommand{\src}[2]{\href{__REPO__/blob/__COMMIT__/#1\#L#2}{\texttt{\seqsplit{#1}}:#2}}

\title{Max Noether's AF+BG theorem and the general\\ Cayley--Bacharach theorem in Lean~4}
\author{Josh Bald\\ \small Independent researcher, Ontario, Canada\\ \small\texttt{jpbald93@gmail.com}\\
\small ORCID: \texttt{0009-0002-1317-6489}
\thanks{\copyright~2026 Josh Bald. Licensed under CC BY 4.0
(\url{https://creativecommons.org/licenses/by/4.0/}). The accompanying Lean code is licensed under
the Apache License 2.0.}}
\date{28 November 2026}
\emergencystretch=3em
\begin{document}
\sloppy
\maketitle

"""

UNICODE = [
    ('ℂ', r'$\mathbb{C}$'), ('ℕ', r'$\mathbb{N}$'), ('ℚ', r'$\mathbb{Q}$'), ('ℝ', r'$\mathbb{R}$'),
    ('ℙ', r'$\mathbb{P}$'), ('⇄', r'$\rightleftarrows$'), ('↔', r'$\leftrightarrow$'),
    ('⇒', r'$\Rightarrow$'), ('→', r'$\to$'), ('←', r'$\leftarrow$'), ('↑', r'$\uparrow$'),
    ('⊤', r'$\top$'), ('⊆', r'$\subseteq$'), ('⊂', r'$\subset$'), ('∪', r'$\cup$'), ('∩', r'$\cap$'),
    ('∀', r'$\forall$'), ('∃', r'$\exists$'), ('∧', r'$\land$'), ('∨', r'$\lor$'), ('¬', r'$\neg$'),
    ('∈', r'$\in$'), ('≤', r'$\le$'), ('≥', r'$\ge$'), ('≠', r'$\ne$'), ('≡', r'$\equiv$'),
    ('∘', r'$\circ$'), ('·', r'$\cdot$'), ('•', r'$\bullet$'), ('−', r'$-$'), ('×', r'$\times$'),
    ('∞', r'$\infty$'), ('⟨', r'$\langle$'), ('⟩', r'$\rangle$'), ('‖', r'$\|$'), ('≈', r'$\approx$'),
    ('√', r'$\surd$'), ('²', r'$^2$'), ('³', r'$^3$'), ('⁴', r'$^4$'), ('¹', r'$^1$'),
    ('₀', r'$_0$'), ('₁', r'$_1$'), ('₂', r'$_2$'), ('₃', r'$_3$'), ('₄', r'$_4$'),
    ('₅', r'$_5$'), ('₆', r'$_6$'), ('′', r"$'$"), ('″', r"$''$"),
    ('—', '---'), ('–', '--'), ('…', r'\ldots{}'), ('§', r'\S{}'), ('ε', r'$\varepsilon$'),
    ('α', r'$\alpha$'), ('β', r'$\beta$'), ('γ', r'$\gamma$'), ('δ', r'$\delta$'),
    ('ℓ', r'$\ell$'), ('𝔭', r'$\mathfrak{p}$'), ('ι', r'$\iota$'),
]


def strip_source(text):
    text = re.sub(r'\A# .*?\n', '', text, count=1)
    # drop the provenance line that opens the markdown (it names commits, not mathematics)
    text = re.sub(r'\n\*Final version,[^*]*\*\n', '\n', text, count=1)
    m = re.search(r'\n## Abstract\n\n(.*?)\n\n##', text, flags=re.S)
    abstract = m.group(1) if m else None
    moon = text.find('\n## Abstract\n')
    if moon >= 0:
        # remove the abstract section but reopen the rest at "## 1."
        text = text[:moon] + text[m.end():]
    return text, abstract


def convert(text):
    body = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'latex', '--wrap=preserve',
                           '--no-highlight'], input=text, capture_output=True, text=True,
                          check=True).stdout
    body = body.replace('\\subsubsection{', '\\PAPERMSUB{')
    body = body.replace('\\subsection{', '\\section{')
    body = body.replace('\\PAPERMSUB{', '\\subsection{')
    body = re.sub(r'\\(section|subsection)\{(\d+(?:\.\d+)?)[. ]+\s*', r'\\\1{', body)
    body = body.replace('\\section{References}', '\\section*{References}')
    body = body.replace('\\begin{center}\\rule{0.5\\linewidth}{0.5pt}\\end{center}\n', '')
    body = body.replace('\\textasciitilde{}', '\\textasciitilde')
    body = body.replace('\\begin{verbatim}', '\\begin{Verbatim}')
    body = body.replace('\\end{verbatim}', '\\end{Verbatim}')
    body = body.replace('\\begin{longtable}', '{\\scriptsize\\begin{longtable}')
    body = body.replace('\\end{longtable}', '\\end{longtable}}')
    # `PaperM/Noether.lean : 640` -> linked \src
    pat = r'\\texttt\{((?:PaperM/[A-Za-z0-9]+\.lean|checks/[A-Za-z0-9]+\.lean|PaperM\.lean))\s*:\s*(\d+)\}'
    body = re.sub(pat, r'\\src{\1}{\2}', body)
    # module names -> links into the pinned tree (library modules live in PaperM/)
    def link_module(m):
        name = m.group(1)
        path = name if name.startswith('checks/') else 'PaperM/' + name
        return ('\\href{' + REPO + '/blob/' + COMMIT + '/' + path + '}'
                '{\\texttt{' + name + '}}')
    mods = ('Anchor|Bridge|CBFull|CBGeneral|Defs|DefsBridge|Graded|Layer9Bridge|Mult|MultBridge|'
            'Noether|Reduced|checks/[A-Za-z0-9]+')
    body = re.sub(r'\\texttt\{((?:' + mods + r')\.lean)\}', link_module, body)
    def chunk_hash(m):
        h = m.group(1)
        return '\\texttt{' + '\\allowbreak '.join(h[i:i + 8] for i in range(0, len(h), 8)) + '}'
    body = re.sub(r'\\texttt\{([0-9a-f]{64})\}', chunk_hash, body)
    return body


def breakable_texttt(text):
    def repl(m):
        body = m.group(1)
        if '\\seqsplit' in body:
            return m.group(0)
        body = body.replace('\\_', '\\_\\allowbreak ').replace('.', '.\\allowbreak ')
        body = body.replace('/', '/\\allowbreak ').replace(':', '\\allowbreak :')
        return '\\texttt{' + body + '}'
    return re.sub(r'\\texttt\{([^{}]*)\}', repl, text)


def latexify_unicode(text):
    parts = re.split(r'(\\begin\{Verbatim\}.*?\\end\{Verbatim\}|\\texttt\{[^{}]*\})', text, flags=re.S)
    out = []
    for part in parts:
        if part.startswith('\\begin{Verbatim}') or part.startswith('\\texttt{'):
            out.append(part)
            continue
        for ch, rep in UNICODE:
            part = part.replace(ch, rep)
        out.append(part)
    return ''.join(out)


def main():
    text, abstract = strip_source(open(SRC, encoding='utf-8').read())
    body = latexify_unicode(breakable_texttt(convert(text)))
    abstract_tex = ''
    if abstract:
        a = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'latex', '--wrap=preserve'],
                           input=latexify_unicode(abstract), capture_output=True, text=True,
                           check=True).stdout
        abstract_tex = a.strip()
    head = PREAMBLE.replace('__COMMIT__', COMMIT).replace('__REPO__', REPO)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(head)
        if abstract_tex:
            f.write('\\begin{abstract}\n' + abstract_tex + '\n\\end{abstract}\n\n')
        f.write(body)
        f.write('\n\\end{document}\n')
    print(f'wrote {OUT}')


if __name__ == '__main__':
    main()
