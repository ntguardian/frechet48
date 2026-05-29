#!/usr/bin/env python3
"""Find every \\Prob{...} / \\Probbig{...} whose argument contains a \\text{...}.

These are the probability statements that splice prose connectives ("et", "ou",
"and", "or", "pour", "for", ...) into the math via \\text — the spots to review
when modernizing the notation (e.g. P(A_1 and A_2) -> P(A_1 \\cap A_2)).

Brace-matched (handles nested braces and arguments that span several lines, as
in \\Probbig inside multline), so it does not undercount the way a flat regex
would. Scans tex/*-content.tex.

Usage:  python3 find_prob_text.py
"""
import re, glob, sys

PROB_OPEN = re.compile(r'\\Prob(big)?\s*\{')
INNER_TEXT = re.compile(r'\\text\{([^{}]*)\}')


def prob_calls(s):
    """Yield (start, macro, argument-string) for each \\Prob / \\Probbig call."""
    for m in PROB_OPEN.finditer(s):
        macro = 'Probbig' if m.group(1) else 'Prob'
        depth, j, n = 1, m.end(), len(s)
        while j < n and depth:
            c = s[j]
            if c == '\\':            # skip an escaped token (\{ \} \\ \text ...)
                j += 2
                continue
            if c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
            j += 1
        yield m.start(), macro, s[m.end():j - 1]


def main(files):
    total = 0
    per_word = {}
    for f in sorted(files):
        s = open(f, encoding='utf-8').read()
        hits = []
        for start, macro, arg in prob_calls(s):
            words = INNER_TEXT.findall(arg)
            if not words:
                continue
            line = s.count('\n', 0, start) + 1
            call = re.sub(r'\s+', ' ', f'\\{macro}{{{arg}}}').strip()
            hits.append((line, [w.strip() for w in words], call))
            for w in words:
                per_word[w.strip()] = per_word.get(w.strip(), 0) + 1
        if hits:
            print(f'\n=== {f}  ({len(hits)} call(s)) ===')
            for line, words, call in hits:
                total += 1
                print(f'  {f}:{line}  [{" | ".join(words)}]')
                print(f'      {call}')
    print(f'\n{"="*60}\nTOTAL: {total} \\Prob/\\Probbig call(s) containing \\text')
    if per_word:
        print('By inner text:')
        for w, c in sorted(per_word.items(), key=lambda kv: -kv[1]):
            print(f'  {c:3d}  "{w}"')


if __name__ == '__main__':
    files = sys.argv[1:] or glob.glob('tex/*-content.tex')
    main(files)
