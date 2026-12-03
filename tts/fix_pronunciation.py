#!/usr/bin/env python3
"""Round-2 TTS pronunciation fixes across body transcripts.

Applied:
  * ordinals  k-th -> kayth, r-th -> arth   (simple forms only; compound
    radical indices were rephrased by hand in intro-useful-inequality)
  * the certain-element symbol  a -> eigh  (NOT the English article)

Conservative symbol-`a` rule: a standalone lowercase token `a` is the math
symbol when it is immediately followed by punctuation, or by a "math
continuation" word, or when it is immediately preceded by a naming noun
(number/element/value/point/position/vector/constant).  The article `a` is
always followed by a noun/adjective and is therefore left untouched.

The two files already edited by hand are skipped.
"""
import re, sys, glob, os

SKIP = {"intro-useful-inequality-body.txt", "note-coordinates-body.txt"}

# words that, following a standalone `a`, mark it as the math symbol
CONT = (r"of|and|to|is|in|plus|minus|squared|equals|equal|over|times|"
        r"as|has|such|belongs|belonging|exists|does|varies|reaches|"
        r"coincides|ranges|tends|describes|attains|takes|plays|"
        r"represents|denotes|remains|becomes")
# nouns that, preceding `a`, mark it as the math symbol
PRE = r"number|element|value|point|position|vector|constant"

SUB = r"(zero|one|two|three|four|five|n|r|k|i|j|m|p|q|h|s)"

def fix(text):
    n = {"ord": 0, "asym": 0}
    def cnt(key):
        def f(m):
            n[key] += 1
            return None
        return f
    # ordinals
    text, c = re.subn(r"\bk-th\b", "kayth", text); n["ord"] += c
    text, c = re.subn(r"\br-th\b", "arth", text);  n["ord"] += c
    # subscripted certain element  a-k -> eigh-k
    text, c = re.subn(rf"\ba-{SUB}\b", r"eigh-\1", text); n["asym"] += c
    # a before punctuation
    text, c = re.subn(r"(?<= )a(?=[,.;:])", "eigh", text); n["asym"] += c
    # a before a continuation word
    text, c = re.subn(rf"(?<= )a(?= (?:{CONT})\b)", "eigh", text); n["asym"] += c
    # a after a naming noun
    text, c = re.subn(rf"\b({PRE}) a\b(?!-)", r"\1 eigh", text); n["asym"] += c
    return text, n

def main():
    files = sorted(glob.glob(os.path.join(os.path.dirname(__file__),
                                          "transcripts", "*-body.txt")))
    total = {"ord": 0, "asym": 0}
    for path in files:
        base = os.path.basename(path)
        if base in SKIP:
            continue
        src = open(path, encoding="utf-8").read()
        out, n = fix(src)
        if out != src:
            open(path, "w", encoding="utf-8").write(out)
            print(f"{base:50s} ord={n['ord']:3d} a->eigh={n['asym']:3d}")
        total["ord"] += n["ord"]; total["asym"] += n["asym"]
    print(f"\nTOTAL ordinals={total['ord']}  a->eigh={total['asym']}")

if __name__ == "__main__":
    main()
