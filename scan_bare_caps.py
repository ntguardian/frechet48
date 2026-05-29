#!/usr/bin/env python3
"""Find bare single capital letters in prose (outside math) that may be unwrapped
math variables, and pair each French finding with its English translation for
review.  Writes bare_caps_review.md and bare_caps_review.csv.

Detection strips comments, display math, inline math, *balanced* brace groups
(so \\E{\\dist{X}{a}} vanishes entirely) and control words; word boundaries are
Unicode-aware so "Dès", "Mémoire", "Réciproquement" do NOT trip.  XYZTUVW are
skipped (already wrapped).  English sentences are matched to French by shared
anchors (math fragments, proper nouns) rather than by line index."""
import re, os

FILES = ['tex/Introduction-content.tex', 'tex/TypicalPositions-content.tex',
         'tex/StochasticConvergences-content.tex', 'tex/RandomFunctions-content.tex',
         'tex/NoteAdditionnelle-content.tex']

DISPLAY_ENVS = 'equation|align|multline|gather|flalign|eqnarray|cases|split|array'
SKIP = set('XYZTUVW')

def blank_display_math(text):
    def repl(m): return re.sub(r'[^\n]', '', m.group(0))
    text = re.sub(r'\\\[.*?\\\]', repl, text, flags=re.DOTALL)
    text = re.sub(r'\\begin\{(' + DISPLAY_ENVS + r')\*?\}.*?\\end\{\1\*?\}',
                  repl, text, flags=re.DOTALL)
    return text

def strip_braces(s):
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r'\{[^{}]*\}', '', s)
    return s

def prose_of(line):
    s = re.sub(r'(?<!\\)%.*$', '', line)
    s = re.sub(r'\$[^$]*\$', '', s)
    s = re.sub(r'\\\(.*?\\\)', '', s)
    s = strip_braces(s)
    s = re.sub(r'\\[A-Za-z@]+\*?', '', s)
    s = re.sub(r'\\[,;:!]', '', s)
    return s

def findings_in(prose):
    res = []
    for i, ch in enumerate(prose):
        if not ('A' <= ch <= 'Z') or ch in SKIP:
            continue
        before = prose[i-1] if i > 0 else ''
        after = prose[i+1] if i+1 < len(prose) else ''
        if before.isalpha() or after.isalpha():           # inside a word (Unicode)
            continue
        if after in ("'", "’"):                       # French elision
            continue
        if ch == 'R' and re.match(r'\.\s*~?\s*T', prose[i+1:]):   # "R.~T." book abbrev
            continue
        res.append((ch, i))
    return res

def parse_chunks(raw):
    chunks, cur, lang = [], None, None
    for i, ln in enumerate(raw):
        s = ln.strip()
        if s.startswith('\\frchunk{'):
            if cur is not None: chunks.append((lang, cur))
            lang, cur = 'fr', []; continue
        if s.startswith('\\enchunk{'):
            if cur is not None: chunks.append((lang, cur))
            lang, cur = 'en', []; continue
        if s == '}%':
            if cur is not None: chunks.append((lang, cur)); cur, lang = None, None
            continue
        if cur is not None:
            cur.append((i, ln))
    if cur is not None: chunks.append((lang, cur))
    return chunks

def anchors(line):
    a = set(re.findall(r'\$[^$]{3,}?\$', line))                 # distinctive math fragments
    a |= set(re.findall(r'\\\([^)]{3,}?\\\)', line))
    a |= set(re.findall(r'\b[A-Z][a-zA-Zéèêàï  ]*[a-z]{2,}\b', line))  # Capitalised names
    return {x.strip() for x in a if len(x.strip()) > 3}

def sentence_like(ln):
    return len(re.findall(r'[A-Za-zàâçéèêëîïôûùüÿ]{3,}', prose_of(ln))) >= 2

def best_en(fr_line, en_content, k, n_fr):
    fa = anchors(fr_line)
    best, score = None, 0
    for (ln_no, ln) in en_content:
        s = len(fa & anchors(ln))
        if s > score:
            best, score = (ln_no, ln), s
    if best and score > 0:
        return best[0] + 1, best[1].strip(), True
    en_sent = [(no, ln) for (no, ln) in en_content if sentence_like(ln)]   # proportional fallback
    if en_sent:
        j = min(len(en_sent) - 1, round(k * len(en_sent) / max(1, n_fr)))
        return en_sent[j][0] + 1, en_sent[j][1].strip(), False
    return '', '', False

def window(line, pos, w=60):
    a, b = max(0, pos - w), pos + w
    return ('…' if a else '') + line[a:b].strip() + ('…' if b < len(line) else '')

def content_lines(chunk):
    return [(i, ln) for (i, ln) in chunk if ln.strip()]

rows = []
for path in FILES:
    raw = open(path, encoding='utf-8').read().split('\n')
    blanked = blank_display_math('\n'.join(raw)).split('\n')
    chunks = parse_chunks(raw)
    for ci, (lang, ch) in enumerate(chunks):
        if lang != 'fr':
            continue
        en = chunks[ci+1][1] if ci+1 < len(chunks) and chunks[ci+1][0] == 'en' else []
        fr_content = content_lines(ch)
        en_content = content_lines(en)
        for k, (lineno, rawline) in enumerate(fr_content):
            fnds = findings_in(prose_of(blanked[lineno]))
            if not fnds:
                continue
            en_no, en_txt, exact = best_en(rawline, en_content, k, len(fr_content))
            for (c, pos) in fnds:
                rows.append({'letter': c, 'fr_loc': f'{os.path.basename(path)}:{lineno+1}',
                             'french': window(rawline.strip(), pos),
                             'en_loc': str(en_no), 'en_exact': exact,
                             'english': en_txt[:120]})

from collections import Counter
print('Findings per letter:', dict(Counter(r['letter'] for r in rows).most_common()))
print('TOTAL:', len(rows))

def render_table(headers, data):
    """Render a GitHub-flavoured markdown table with every column padded to a
    uniform width so it lines up when viewed as plain text."""
    widths = [len(h) for h in headers]
    for row in data:
        widths = [max(w, len(str(c))) for w, c in zip(widths, row)]
    def fmt(cells): return '| ' + ' | '.join(str(c).ljust(w) for c, w in zip(cells, widths)) + ' |'
    sep = '|' + '|'.join('-' * (w + 2) for w in widths) + '|'
    return '\n'.join([fmt(headers), sep] + [fmt(r) for r in data])

headers = ['Math?', '#', 'Letter', 'FR loc', 'French context', 'EN loc', 'English context']
data = []
for n, r in enumerate(rows, 1):
    fr = r['french'].replace('|', '\\|')
    en = r['english'].replace('|', '\\|')
    loc = r['en_loc'] + ('' if r['en_exact'] else ' ~')      # ~ = approximate match
    data.append(['', n, r['letter'], r['fr_loc'], fr, loc, en])

with open('bare_caps_review.md', 'w', encoding='utf-8') as f:
    f.write('# Bare capital letters in prose — review\n\n')
    f.write('Candidate unwrapped math variables (single capitals outside math, '
            'excluding X Y Z T U V W which are already wrapped, and French elisions).\n')
    f.write('Mark the first column **Math?** with `y` (wrap in `$…$`) or `n` (leave as text). '
            'A `~` after the EN location means the translation was matched approximately.\n\n')
    f.write(render_table(headers, data) + '\n')
print('wrote bare_caps_review.md')
