#!/usr/bin/env python3
"""
Merge a French + English TeX section pair into a single bilingual content file.

Splits both inputs at \\section / \\subsection / \\subsubsection / \\topic
boundaries (which match 1-to-1 between the two languages in this corpus) and
emits a file of the form:

    \\frchunk{% French chunk 1 %}%
    \\enchunk{% English chunk 1 %}%

    \\frchunk{% French chunk 2 %}%
    \\enchunk{% English chunk 2 %}%
    ...

The chunks include their boundary heading and all content up to the next
boundary (or end of file). Equations are not extracted at this stage; wide
equations can be lifted into \\bilingualeq{} calls afterwards if needed.

Usage:
    python3 scripts/merge_bilingual.py tex/fr/Section.tex tex/en/Section.tex tex/Section-content.tex
"""
import re
import sys

BOUNDARY_RE = re.compile(r'^\\(?:sub)*section\*?\{|^\\topic\{')


def split_at_boundaries(text):
    lines = text.split('\n')
    sections = []
    current = []
    for line in lines:
        if BOUNDARY_RE.match(line):
            sections.append(current)
            current = [line]
        else:
            current.append(line)
    sections.append(current)
    return sections[0], sections[1:]


def render_chunk(fr_lines, en_lines):
    fr_text = '\n'.join(fr_lines).rstrip()
    en_text = '\n'.join(en_lines).rstrip()
    return f"\\frchunk{{%\n{fr_text}\n}}%\n\\enchunk{{%\n{en_text}\n}}%\n"


def merge(fr_path, en_path):
    with open(fr_path) as f:
        fr_text = f.read()
    with open(en_path) as f:
        en_text = f.read()

    fr_pre, fr_chunks = split_at_boundaries(fr_text)
    en_pre, en_chunks = split_at_boundaries(en_text)

    if len(fr_chunks) != len(en_chunks):
        sys.stderr.write(
            f"ERROR: boundary count mismatch.\n"
            f"  FR ({fr_path}): {len(fr_chunks)} chunks\n"
            f"  EN ({en_path}): {len(en_chunks)} chunks\n"
        )
        sys.stderr.write("\nFR boundaries:\n")
        for i, c in enumerate(fr_chunks):
            sys.stderr.write(f"  [{i}] {c[0][:90]}\n")
        sys.stderr.write("\nEN boundaries:\n")
        for i, c in enumerate(en_chunks):
            sys.stderr.write(f"  [{i}] {c[0][:90]}\n")
        sys.exit(1)

    out_parts = []
    fr_pre_text = '\n'.join(fr_pre).rstrip()
    en_pre_text = '\n'.join(en_pre).rstrip()
    if fr_pre_text.strip() or en_pre_text.strip():
        out_parts.append(render_chunk(fr_pre, en_pre))

    for fr_chunk, en_chunk in zip(fr_chunks, en_chunks):
        out_parts.append(render_chunk(fr_chunk, en_chunk))

    return '\n'.join(out_parts)


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.stderr.write(__doc__)
        sys.exit(2)
    result = merge(sys.argv[1], sys.argv[2])
    with open(sys.argv[3], 'w') as f:
        f.write(result)
    sys.stderr.write(f"wrote {sys.argv[3]}\n")
