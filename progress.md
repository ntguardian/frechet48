# Translation progress

Tracks per-section completion. Update each column as work is done.

Journal pagination: original paper runs pp. 215–329 (NUMDAM scan).

Note: content lives in `tex/*-content.tex` files (chunked bilingual architecture),
not in the old `tex/en/` and `tex/fr/` directories.

| Section | Pages | Digitized (FR) | Translated (EN) | Cross-refs | QC |
|---|---|---|---|---|---|
| Preface | 215 | ✅ | ✅ | ✅ | ✅ |
| Introduction | 215–232 | ✅ | ✅ | ✅ | ✅ |
| Ch. I: Typical Positions | 233–258 | ✅ | ✅ | ✅ | ✅ |
| Ch. II: Stochastic Convergences | 259–? | ❌ | ❌ | ❌ | ❌ |
| Ch. III | ?–? | ❌ | ❌ | ❌ | ❌ |
| Note additionnelle | ?–329 | ❌ | ❌ | ❌ | ❌ |

## Column definitions

- **Digitized (FR)** — French content exists in `tex/*-content.tex` (real content, not a stub)
- **Translated (EN)** — English translation exists alongside FR in `tex/*-content.tex`
- **Cross-refs** — all raw original page numbers replaced with `\pageref{}` where applicable; all `\eqref{}` labels verified
- **QC** — equations verified against original PDF; FR/EN structural parity confirmed; notation consistent

## Next actions (in order)

1. Preface QC
2. Digitize Ch. II (pp. 259–?) into `tex/StochasticConvergences-content.tex`
3. Translate Ch. II
4. Continue with Ch. III and Note additionnelle
5. Final whole-paper synthesis pass (Opus)
