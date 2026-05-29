#!/usr/bin/env python3
"""List every \\glob{...} whose braced content contains a minus sign.
These are candidates for FALSE POSITIVES: grouping brackets around a
difference (e.g. [X(t)-Z(t)]) rather than a global random element [X]."""
import glob, re, os

for p in sorted(glob.glob('tex/*-content.tex')):
    for i, ln in enumerate(open(p, encoding='utf-8').read().split('\n'), 1):
        for m in re.finditer(r'\\glob\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', ln):
            if '-' in m.group(1):
                print(f'{os.path.basename(p)}:{i}  \\glob{{{m.group(1)}}}')
