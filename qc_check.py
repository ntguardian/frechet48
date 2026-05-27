#!/usr/bin/env python3
"""Deep QC checks for the Frechet bilingual translation.  Run: python3 qc_check.py
QC is complete only when every check reports 0 findings.
"""
import glob, re, os

CONTENT = sorted(glob.glob('tex/*-content.tex'))
def lines(p): return open(p, encoding='utf-8').read().split('\n')

# ---- equation tag numbers (for hard-ref detection) ----
TAGNUM = set()
for p in CONTENT:
    for m in re.finditer(r'\\tag\{(\d+)', '\n'.join(lines(p))):
        TAGNUM.add(int(m.group(1)))

# whitelist phrases: lines describing Fréchet's ORIGINAL numbering legitimately use raw (N)
WL = ['renumérot', 'renumbered', "passe de l'équation", 'passes from equation',
      'texte original de Fréchet cite', "Fréchet's original cites equation"]

def check1_hard_refs():
    out = []
    ref = re.compile(r'(?<!\^)(?<!\^\{)\((\d+)(?:\\,\\textit\{(?:bis|ter)\})?\)')
    for p in CONTENT:
        for i, ln in enumerate(lines(p), 1):
            if any(w in ln for w in WL):           # intentional original-numbering note
                continue
            for m in ref.finditer(ln):
                if int(m.group(1)) not in TAGNUM:
                    continue
                pre = ln[:m.start()]
                if re.search(r'(?:^|\s)[Nn]ote~?\s*$', pre):   # footnote marker "note (N)"
                    continue
                if re.search(r'\^\{?\($', pre):                # superscript X^{(N)}
                    continue
                out.append((os.path.basename(p), i, m.group(0), ln.strip()[:95]))
    return out

def check2_page_numbers():
    out = []
    pat = re.compile(r'(pages?|pp?\.)~?\s*(\d+)', re.IGNORECASE)
    for p in CONTENT:
        for i, ln in enumerate(lines(p), 1):
            if ln.lstrip().startswith('%'):                    # comment
                continue
            # remove \parencite[...]/\cite[...] optional args (citation locators are legit raw)
            stripped = re.sub(r'\\(parencite|cite|footcite)\[[^\]]*\]', '', ln)
            for m in pat.finditer(stripped):
                out.append((os.path.basename(p), i, m.group(0), ln.strip()[:95]))
    return out

# ---- FR/EN math parity, paired by \tag ----
MATH_ENV = r'(equation\*?|align\*?|multline\*?|gather\*?)'
def norm(s):
    s = re.sub(r'\\(tag|label)\{[^}]*\}', '', s)
    s = re.sub(r'\\text\{[^}]*\}', '', s)
    s = re.sub(r'\\(left|right|bigl|bigr|Bigl|Bigr|biggl|biggr|big|Big|bigg|Bigg)\b', '', s)
    s = s.replace(r'\(', '').replace(r'\)', '')
    s = re.sub(r'\\[,;:!]', '', s)
    s = re.sub(r'\\q?quad', '', s)
    s = s.replace('\\\\', '')
    s = re.sub(r'\\(leq|le)\b', 'LEQ', s);  s = re.sub(r'\\(geq|ge)\b', 'GEQ', s)
    s = re.sub(r'\\(ldots|dots|dotsc|cdots|dotsb)\b', 'D', s)
    s = re.sub(r'\\notag\b', '', s)
    s = re.sub(r'[{}~\s]', '', s)
    return s

def tagged_blocks(text):
    """Return {tag: (lineno, normalized)} for tagged display blocks."""
    res = {}
    pats = [r'\\\[(.*?)\\\]', r'\\begin\{'+MATH_ENV+r'\}(.*?)\\end\{'+MATH_ENV+r'\}']
    for pat in pats:
        for m in re.finditer(pat, text, re.DOTALL):
            body = m.group(1) if pat.startswith(r'\\\[') else m.group(2)
            t = re.search(r'\\tag\{([^}]*)\}', body)
            if t:
                lineno = text[:m.start()].count('\n') + 1
                res[t.group(1)] = (lineno, norm(body))
    return res

def check3_fr_en_math():
    out = []
    for p in CONTENT:
        text = '\n'.join(lines(p))
        # split into fr / en regions by chunk markers, keep concatenated per language
        fr_txt, en_txt, mode = [], [], None
        for ln in text.split('\n'):
            s = ln.strip()
            if s.startswith('\\frchunk{'): mode='fr'; continue
            if s.startswith('\\enchunk{'): mode='en'; continue
            if s == '}%': mode=None; continue
            if mode=='fr': fr_txt.append(ln)
            elif mode=='en': en_txt.append(ln)
        frb = tagged_blocks('\n'.join(fr_txt)); enb = tagged_blocks('\n'.join(en_txt))
        for tag in sorted(set(frb)&set(enb)):
            if frb[tag][1] != enb[tag][1]:
                out.append((os.path.basename(p), tag, frb[tag][1], enb[tag][1]))
        only_fr = set(frb)-set(enb); only_en = set(enb)-set(frb)
        for t in only_fr: out.append((os.path.basename(p), t+' (FR-only tag)', frb[t][0], '-'))
        for t in only_en: out.append((os.path.basename(p), t+' (EN-only tag)', '-', enb[t][0]))
    return out

def check4_unwrapped_math():
    out = []
    tok = re.compile(r'(?<![A-Za-z])([XYZTUVW])(_\{?\w+\}?)?(?![A-Za-z])')
    for p in CONTENT:
        for i, ln in enumerate(lines(p), 1):
            if ln.lstrip().startswith('%'): continue
            prose = re.sub(r'\$[^$]*\$', '', ln)               # inline $...$
            prose = re.sub(r'\\\((.*?)\\\)', '', prose)         # \( ... \)
            prose = re.sub(r'\\[A-Za-z@]+\s*(\{[^{}]*\})?', '', prose)  # control words + 1 arg
            prose = re.sub(r'\\[,;:!]', '', prose)
            for m in tok.finditer(prose):
                out.append((os.path.basename(p), i, m.group(0), ln.strip()[:95]))
    return out

def banner(t): print('\n'+'='*74+'\n'+t+'\n'+'='*74)
banner('CHECK 1  Hard equation references  (literal (N) -> should be \\eqref)')
a=check1_hard_refs()
for f,i,r,c in a: print(f'  {f}:{i}  {r:14s} | {c}')
print(f'  ==> {len(a)} finding(s)')
banner('CHECK 2  Raw page numbers  (page N -> should be \\pageref, except citations)')
b=check2_page_numbers()
for f,i,r,c in b: print(f'  {f}:{i}  {r:12s} | {c}')
print(f'  ==> {len(b)} finding(s)')
banner('CHECK 3  FR/EN math mismatches  (paired by \\tag)')
c3=check3_fr_en_math()
for rec in c3: print(f'  {rec[0]}  tag ({rec[1]})  FR L{rec[2]}  EN L{rec[3]}')
print(f'  ==> {len(c3)} finding(s)')
banner('CHECK 4  Unwrapped math variables in prose')
d=check4_unwrapped_math()
for f,i,r,c in d: print(f'  {f}:{i}  {r:8s} | {c}')
print(f'  ==> {len(d)} finding(s)')
