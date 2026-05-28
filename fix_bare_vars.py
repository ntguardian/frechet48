#!/usr/bin/env python3
"""Wrap bare math variables (X Y Z T U V W) that appear unwrapped in prose.

Strategy: only touch the exact lines that qc_check.py CHECK 4 flags (prose lines
with a bare variable, display math already blanked out).  On each such line, work
on the text *between* inline-math segments so variables already inside $...$ /
\\(...\\) are never altered.  Two transforms:
  (a) MERGE   "X$(t)$"  -> "$X(t)$"   (bare var immediately followed by inline math)
  (b) WRAP    "X,"      -> "$X$,"      (standalone bare var)
Run:  python3 fix_bare_vars.py        (edits files in place; prints a summary)
"""
import re

FILES = ['tex/Introduction-content.tex', 'tex/TypicalPositions-content.tex']

# --- replicate CHECK 4 flagging so we only transform the flagged lines --------
DISPLAY_ENVS = 'equation|align|multline|gather|flalign|eqnarray|cases|split|array'
TOK = re.compile(r'(?<![A-Za-z])([XYZTUVW])(_\{?\w+\}?)?(?![A-Za-z])')

def blank_display_math(text):
    def repl(m): return re.sub(r'[^\n]', '', m.group(0))
    text = re.sub(r'\\\[.*?\\\]', repl, text, flags=re.DOTALL)
    text = re.sub(r'\\begin\{(' + DISPLAY_ENVS + r')\*?\}.*?\\end\{\1\*?\}',
                  repl, text, flags=re.DOTALL)
    return text

def flagged_lines(text):
    out = set()
    blanked = blank_display_math(text)
    for i, ln in enumerate(blanked.split('\n')):
        if ln.lstrip().startswith('%'):
            continue
        prose = re.sub(r'\$[^$]*\$', '', ln)
        prose = re.sub(r'\\\(.*?\\\)', '', prose)
        prose = re.sub(r'\\[A-Za-z@]+\s*(\{[^{}]*\})?', '', prose)
        prose = re.sub(r'\\[,;:!]', '', prose)
        for m in TOK.finditer(prose):
            if re.search(r'R\.\s*~?\s*$', prose[:m.start()]):
                continue
            out.add(i)
            break
    return out

# --- the in-place transform ---------------------------------------------------
SEG = re.compile(r'(\$[^$]*\$|\\\(.*?\\\))')          # inline-math segment
TRAILVAR = re.compile(r'(?<![A-Za-z\\])([XYZTUVW](?:_\{?\w+\}?)?)$')

def wrap_standalone(text):
    return re.sub(r'(?<![A-Za-z\\$])([XYZTUVW])(?![A-Za-z$])', r'$\1$', text)

def transform(line):
    parts = SEG.split(line)
    out, i = [], 0
    while i < len(parts):
        seg = parts[i]
        if seg.startswith('$') or seg.startswith('\\('):     # math segment: keep
            out.append(seg)
            i += 1
            continue
        nxt = parts[i + 1] if i + 1 < len(parts) else ''
        m = TRAILVAR.search(seg)
        if m and nxt.startswith('$') and nxt.endswith('$') and len(nxt) >= 2:
            var = m.group(1)
            out.append(wrap_standalone(seg[:m.start()]))
            out.append('$' + var + nxt[1:-1] + '$')          # merge into one math
            i += 2
            continue
        out.append(wrap_standalone(seg))
        i += 1
    return ''.join(out)

def main():
    total = 0
    for path in FILES:
        text = open(path, encoding='utf-8').read()
        flags = flagged_lines(text)
        src = text.split('\n')
        changed = 0
        for i in flags:
            new = transform(src[i])
            if new != src[i]:
                src[i] = new
                changed += 1
        open(path, 'w', encoding='utf-8').write('\n'.join(src))
        print(f'{path}: {changed} line(s) changed (of {len(flags)} flagged)')
        total += changed
    print(f'TOTAL: {total} line(s) changed')

if __name__ == '__main__':
    main()
