#!/usr/bin/env python3
"""Deep QC checks for the Frechet bilingual translation.

Run:  python3 qc_check.py
QC is considered complete only when every check reports 0 findings.
Each finding is printed as  file:line  with context, so it can be acted on.
"""
import glob, re, os

CONTENT = sorted(glob.glob('tex/*-content.tex'))
def lines(p): return open(p, encoding='utf-8').read().split('\n')

# ---------------------------------------------------------------- helpers
def chunks(fname):
    """Yield (kind, start_line, list_of_(lineno,text)) for each fr/en chunk."""
    mode = None; buf = []; start = 0
    for i, ln in enumerate(lines(fname), 1):
        s = ln.strip()
        if s.startswith('\\frchunk{'):
            if mode: yield (mode, start, buf)
            mode, buf, start = 'fr', [], i; continue
        if s.startswith('\\enchunk{'):
            if mode: yield (mode, start, buf)
            mode, buf, start = 'en', [], i; continue
        if s == '}%':
            if mode: yield (mode, start, buf); mode, buf = None, []
            continue
        if mode: buf.append((i, ln))
    if mode: yield (mode, start, buf)

MATH_ENV = r'(equation\*?|align\*?|multline\*?|gather\*?)'
def display_blocks(buf):
    """Return list of (lineno, normalized_math) for display math in a chunk buffer."""
    text = '\n'.join(t for _, t in buf)
    linemap = []  # char offset -> lineno
    blocks = []
    # \[ ... \]
    for m in re.finditer(r'\\\[(.*?)\\\]', text, re.DOTALL):
        blocks.append((m.start(), m.group(1)))
    for m in re.finditer(r'\\begin\{'+MATH_ENV+r'\}(.*?)\\end\{'+MATH_ENV+r'\}', text, re.DOTALL):
        blocks.append((m.start(), m.group(2)))
    # map char offset to line number within the chunk
    out = []
    for off, body in sorted(blocks):
        lineno = buf[text[:off].count('\n')][0] if buf else 0
        out.append((lineno, normalize_math(body)))
    return out

def normalize_math(s):
    s = re.sub(r'\\tag\{[^}]*\}', '', s)
    s = re.sub(r'\\label\{[^}]*\}', '', s)
    s = re.sub(r'\\notag', '', s)
    s = re.sub(r'\\text\{[^}]*\}', '', s)      # FR/EN words legitimately differ
    s = re.sub(r'\\(pour|for|et|and|ou|or|au cas contraire|otherwise)\b', '', s)
    s = re.sub(r'\s+', '', s)
    return s

# ---------------------------------------------------------------- check 1
def check_hard_eq_refs():
    tagnum = set()
    for p in CONTENT:
        for m in re.finditer(r'\\tag\{(\d+)', '\n'.join(lines(p))):
            tagnum.add(int(m.group(1)))
    found = []
    ref = re.compile(r'\((\d+)(?:\\,\\textit\{(?:bis|ter)\})?\)')
    for p in CONTENT:
        for i, ln in enumerate(lines(p), 1):
            for m in ref.finditer(ln):
                if int(m.group(1)) in tagnum:
                    found.append((os.path.basename(p), i, m.group(0), ln.strip()[:90]))
    return found

# ---------------------------------------------------------------- check 2
def check_raw_page_numbers():
    found = []
    pat = re.compile(r'(pages?|pp?\.)~?\s*\d+', re.IGNORECASE)
    for p in CONTENT:
        for i, ln in enumerate(lines(p), 1):
            for m in pat.finditer(ln):
                found.append((os.path.basename(p), i, m.group(0), ln.strip()[:90]))
    return found

# ---------------------------------------------------------------- check 3
def check_fr_en_math():
    found = []
    for p in CONTENT:
        cks = list(chunks(p))
        # pair consecutive fr,en
        j = 0
        while j < len(cks)-1:
            if cks[j][0]=='fr' and cks[j+1][0]=='en':
                fr = display_blocks(cks[j][2]); en = display_blocks(cks[j+1][2])
                for k in range(min(len(fr), len(en))):
                    if fr[k][1] != en[k][1]:
                        found.append((os.path.basename(p), fr[k][0], en[k][0], fr[k][1][:70], en[k][1][:70]))
                if len(fr) != len(en):
                    found.append((os.path.basename(p), cks[j][1], cks[j+1][1], f'#FR-blocks={len(fr)}', f'#EN-blocks={len(en)}'))
                j += 2
            else:
                j += 1
    return found

# ---------------------------------------------------------------- check 4
def check_unwrapped_math():
    """Heuristic: a single capital math letter or subscripted var sitting in prose."""
    found = []
    tok = re.compile(r'(?<![\\$A-Za-z])([XYZTUVW])(_\{?\w+\}?)?(?![\$A-Za-z])')
    for p in CONTENT:
        for i, ln in enumerate(lines(p), 1):
            # strip inline + escaped math, keep prose
            prose = re.sub(r'\$[^$]*\$', '', ln)
            prose = re.sub(r'\\[A-Za-z]+', '', prose)   # drop control words
            if prose.lstrip().startswith('%'): continue
            for m in tok.finditer(prose):
                seg = prose[max(0,m.start()-2):m.end()+2]
                found.append((os.path.basename(p), i, m.group(0), ln.strip()[:90]))
    return found

# ---------------------------------------------------------------- run
def banner(t): print('\n'+'='*72+'\n'+t+'\n'+'='*72)

banner('CHECK 1  Hard equation references  (literal (N) -> should be \\eqref)')
h = check_hard_eq_refs()
for f,i,r,c in h: print(f'  {f}:{i}  {r:14s} | {c}')
print(f'  ==> {len(h)} finding(s)')

banner('CHECK 2  Raw page numbers  (page N / p. N -> should be \\pageref)')
g = check_raw_page_numbers()
for f,i,r,c in g: print(f'  {f}:{i}  {r:14s} | {c}')
print(f'  ==> {len(g)} finding(s)')

banner('CHECK 3  FR/EN display-math mismatches  (transcription/meaning drift)')
m = check_fr_en_math()
for rec in m: print(f'  {rec[0]}  FR L{rec[1]} vs EN L{rec[2]}\n      FR: {rec[3]}\n      EN: {rec[4]}')
print(f'  ==> {len(m)} finding(s)')

banner('CHECK 4  Possible unwrapped math variables in prose  (heuristic)')
u = check_unwrapped_math()
for f,i,r,c in u[:60]: print(f'  {f}:{i}  {r:8s} | {c}')
print(f'  ==> {len(u)} finding(s)' + (' (showing first 60)' if len(u)>60 else ''))
