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

# Raw page numbers that legitimately stay raw (not dead internal cross-refs):
#   - "Saks": p. 262 of Saks's book "Théorie de l'intégrale" (an external work)
#   - "in the original"/"dans l'original": editorial footnote describing the
#     original document's physical layout (p. 301)
#   - "introuvable"/"cannot be found": Fréchet's ref to a note (p. 283) absent
#     from the digitized scan, reproduced verbatim
WL2 = ['Saks', "dans l'original", 'in the original', 'introuvable', 'cannot be found']
# This paper's content spans journal pp. 215-308; a page number outside that
# range cannot be an internal cross-reference (e.g. p. 512 of frechet44, p. 317).
PAGE_LO, PAGE_HI = 215, 308

def check2_page_numbers():
    out = []
    pat = re.compile(r'(pages?|pp?\.)~?\s*(\d+)', re.IGNORECASE)
    for p in CONTENT:
        for i, ln in enumerate(lines(p), 1):
            if ln.lstrip().startswith('%'):                    # comment
                continue
            if any(w in ln for w in WL2):                      # external work / original-doc layout
                continue
            # remove \parencite[...]/\cite[...] optional args (citation locators are legit raw)
            stripped = re.sub(r'\\(parencite|cite|footcite)\[[^\]]*\]', '', ln)
            for m in pat.finditer(stripped):
                if not (PAGE_LO <= int(m.group(2)) <= PAGE_HI):  # outside content -> external
                    continue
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
    s = s.replace('\\\\', '')                      # LaTeX line break (before control-space, else \\ \dist mangles)
    s = s.replace('\\ ', '')                       # forced inter-word space
    s = re.sub(r'\\q?quad', '', s)
    s = re.sub(r'\\(leq|le)\b', 'LEQ', s);  s = re.sub(r'\\(geq|ge)\b', 'GEQ', s)
    s = re.sub(r'\\(ldots|dots|dotsc|cdots|dotsb)\b', 'D', s)
    s = re.sub(r'\\notag\b', '', s)
    s = re.sub(r'[{}~\s]', '', s)
    s = re.sub(r'[.,;]+$', '', s)                  # trailing punctuation (sentence flow)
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

DISPLAY_ENVS = 'equation|align|multline|gather|flalign|eqnarray|cases|split|array'
def blank_display_math(text):
    """Blank out display-math regions (\\[..\\], \\begin{env}..\\end{env}) while
    preserving line count, so the prose-variable scan can stay line-addressed."""
    def repl(m): return re.sub(r'[^\n]', '', m.group(0))   # keep only newlines
    text = re.sub(r'\\\[.*?\\\]', repl, text, flags=re.DOTALL)
    text = re.sub(r'\\begin\{(' + DISPLAY_ENVS + r')\*?\}.*?\\end\{\1\*?\}',
                  repl, text, flags=re.DOTALL)
    return text

def check4_unwrapped_math():
    out = []
    tok = re.compile(r'(?<![A-Za-z])([XYZTUVW])(_\{?\w+\}?)?(?![A-Za-z])')
    for p in CONTENT:
        text = blank_display_math('\n'.join(lines(p)))
        for i, ln in enumerate(text.split('\n'), 1):
            if ln.lstrip().startswith('%'): continue
            prose = re.sub(r'\$[^$]*\$', '', ln)               # inline $...$
            prose = re.sub(r'\\\((.*?)\\\)', '', prose)         # \( ... \)
            prose = re.sub(r'\\[A-Za-z@]+\s*(\{[^{}]*\})?', '', prose)  # control words + 1 arg
            prose = re.sub(r'\\[,;:!]', '', prose)
            for m in tok.finditer(prose):
                if re.search(r'R\.\s*~?\s*$', prose[:m.start()]):   # "R.~T." book abbreviation
                    continue
                out.append((os.path.basename(p), i, m.group(0), ln.strip()[:95]))
    return out

def check5_literal_enum():
    """Enumeration numerals written as raw text at the start of a line
    (e.g. "I.", "II.", "1\\degsym") instead of via fredegre / enumerate / a
    sectioning command.  Roman labels inside \\begin{fredegre}[I] or \\item[I]
    sit in brackets, not at line start, so they are not flagged."""
    out = []
    rom = re.compile(r'^\s*(XIII|XII|XI|VIII|VII|VI|IV|IX|III|II|I|V|X)\.\s')
    deg = re.compile(r'^\s*\d+\s*(°|\\degsym|\\textsuperscript\{o\})')
    for p in CONTENT:
        for i, ln in enumerate(lines(p), 1):
            if ln.lstrip().startswith('%'):
                continue
            if rom.match(ln) or deg.match(ln):
                out.append((os.path.basename(p), i, ln.strip()[:80]))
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
banner('CHECK 5  Literal enumeration numerals  (I. / II. / 1\\degsym -> fredegre/enumerate)')
e=check5_literal_enum()
for f,i,c in e: print(f'  {f}:{i}  | {c}')
print(f'  ==> {len(e)} finding(s)')
