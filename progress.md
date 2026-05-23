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
| Ch. II: Stochastic Convergences | 259–292 | ✅ | ❌ | ⚠️ | ⚠️ |
| Ch. III | 293–? | ❌ | ❌ | ❌ | ❌ |
| Note additionnelle | ?–329 | ❌ | ❌ | ❌ | ❌ |

## Column definitions

- **Digitized (FR)** — French content exists in `tex/*-content.tex` (real content, not a stub)
- **Translated (EN)** — English translation exists alongside FR in `tex/*-content.tex`
- **Cross-refs** — all raw original page numbers replaced with `\pageref{}` where applicable; all `\eqref{}` labels verified
- **QC** — equations verified against original PDF; FR/EN structural parity confirmed; notation consistent

## Known gaps to resolve before Ch. II QC

- ~~Equations (68), (69) are missing from the early Ch. II digitization~~ (resolved 2026-05-22: inserted with labels eqn:fr:typposdistsplit and eqn:fr:typposdiffvanish)
- Equation (79) is still missing (between eqs 78 and 80) — no margin number visible in hi-res scan; needs archival check
- ~~Four Fréchet typos corrected in FR digitization (2026-05-23): `U_p(b,Z)` → `U_p(b,X)` (eq 81 context); `(c,X)` → `(c,X)^r` in Application I uniform-summability definition; eq~(86) → eq~(84) in Kolmogorov proof (increasing union, not decreasing intersection); `Γ_{n,n+r}(ε_q)` → `Γ_{n,n+r}(2ε_q)` in convergence presque certaine. Each correction carries a French footnote noting Fréchet's original wording.~~
- ~~One `\text{Prob}` in a multline display~~ (resolved: replaced with new `\Probbig{}` macro)
- ⚠️ 7 overfull \hbox warnings around line 921 (italic block with `\Prob{}` inside `\emph{}`) — Opus typography decision pending

## Next actions (in order)

1. Translate Ch. II into EN (placeholder `[EN translation pending]` in all enchunks)
2. Investigate and fill missing eqs (68), (69), (79) in Ch. II
3. Digitize Ch. III (pp. 293–?) into a new `tex/StochasticConvergences3.tex` or similar
4. Digitize Note additionnelle
5. Cross-reference pass for all chapters
6. QC all chapters (Opus)
7. Final whole-paper synthesis pass (Opus)
