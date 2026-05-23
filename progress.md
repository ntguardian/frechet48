# Translation progress

Tracks per-section completion. Update each column as work is done.

Journal pagination: original paper runs pp. 215–329 (NUMDAM scan).

Note: content lives in `tex/*-content.tex` files (chunked bilingual architecture),
not in the old `tex/en/` and `tex/fr/` directories.

| Section | Pages | Digitized (FR) | FR QC | FR Cross-refs | Translated (EN) | EN QC |
|---|---|---|---|---|---|---|
| Preface | 215 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Introduction | 215–232 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Ch. I: Typical Positions | 233–258 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Ch. II: Stochastic Convergences | 259–292 | ✅ | ✅ | ❌ | ❌ | ❌ |
| Ch. III | 293–? | ❌ | ❌ | ❌ | ❌ | ❌ |
| Note additionnelle | ?–329 | ❌ | ❌ | ❌ | ❌ | ❌ |

## Column definitions

- **Digitized (FR)** — French content exists in `tex/*-content.tex` (real content, not a stub)
- **FR QC** — equations verified against original PDF; Fréchet errors corrected with footnotes; notation consistent
- **FR Cross-refs** — raw original page numbers replaced with `\pageref{}` where applicable; all `\eqref{}` labels verified
- **Translated (EN)** — English translation exists alongside FR in `tex/*-content.tex`
- **EN QC** — translation accurate and complete against FR; notation consistent with `notation.md` and existing chapters; FR editorial footnotes translated

## Ch. II FR QC — resolved items

- ~~Equations (68), (69) missing~~ (resolved 2026-05-22)
- ~~Equation (79) missing~~ (confirmed numbering gap in Fréchet's original, never cited; a renumbering pass is deferred to the final QC — see note on step 10 below)
- ~~Four Fréchet typos~~ (resolved 2026-05-23: corrected with FR footnotes)
- ~~`\text{Prob}` in multline~~ (resolved: replaced with `\Probbig{}`)
- ~~Roman-font math variables throughout FR~~ (resolved 2026-05-23: 111-line Opus fix pass)
- ~~`\small invalid in math mode` warnings near line 921~~ (resolved: eliminated by Roman-font fix pass)
- ~~Overflows at lines 1054, 1071, 1077, 1111~~ (resolved per author verification)

## Next actions (in order)

1. FR cross-reference pass for Ch. II (Haiku)
3. Translate Ch. II into EN (Sonnet, paragraph by paragraph)
4. EN QC for Ch. II (Opus)
5. Digitize Ch. III (pp. 293–?)
6. FR QC + cross-reference pass for Ch. III
7. Translate Ch. III into EN
8. EN QC for Ch. III
9. Digitize Note additionnelle; repeat steps 6–8
10. Final whole-paper synthesis pass (Opus)
    - Cross-section notation consistency; all references resolve; terminology stable; narrative flow
    - **Equation renumbering pass:** close the gap left by missing eq (79) in Ch. II. Assign (79) to the equation that currently follows (78), renumber all subsequent equations in Ch. II accordingly, and update every `\eqref{}` and `\tag{}` that references the shifted numbers. The first equation to receive a new number (currently labelled (80)) should carry a footnote: *Fréchet's original numbering skips (79); we have renumbered from this point to close the gap.*
