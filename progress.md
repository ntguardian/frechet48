# Translation progress

Tracks per-section completion. Update each column as work is done.

Journal pagination: original paper runs pp. 215–329 (NUMDAM scan).

| Section | Pages | `tex/fr/` digitized | `tex/en/` translated | Cross-refs | QC |
|---|---|---|---|---|---|
| Preface | 215 | ❌ | ✅ | ❌ | ❌ |
| Introduction | 215–232 | ❌ | ✅ | partial | partial |
| Ch. I: Typical Positions | 233–258 | ❌ | partial (–240) | partial | ❌ |
| Ch. II: Stochastic Convergences | 259–? | ❌ | ❌ | ❌ | ❌ |
| Ch. III | ?–? | ❌ | ❌ | ❌ | ❌ |
| Note additionnelle | ?–329 | ❌ | ❌ | ❌ | ❌ |

## Column definitions

- **`tex/fr/` digitized** — French LaTeX exists in `tex/fr/<Name>.tex` (real content, not a stub)
- **`tex/en/` translated** — English translation exists in `tex/en/<Name>.tex`
- **Cross-refs** — all raw original page numbers replaced with `\pageref{}` where applicable; all `\eqref{}` labels verified
- **QC** — transcribed equations verified against PDF; notation consistent with `notation.md`

## Next actions (in order)

1. Digitize Preface and Introduction into `tex/fr/` (Sonnet)
2. Digitize Chapter I pp. 233–240 into `tex/fr/TypicalPositions.tex` (Sonnet)
3. Continue translating Chapter I pp. 240–258 into `tex/en/TypicalPositions.tex` (Sonnet) — after step 2
4. Cross-reference pass on Introduction and Chapter I (Haiku)
5. QC Introduction and Chapter I (Opus)
