# Translation progress

Tracks per-section completion. Update each column as work is done.

Journal pagination: the NUMDAM scan is 97 pages = journal pp. 215–308 of content
(orig page = PDF page + 213), followed by the Table of Contents on PDF pp. 96–97
(out of scope). The body therefore ends with the Note additionnelle on journal p. 308;
the "329" figure in earlier notes/CLAUDE.md is incorrect for this scan.

Note: content lives in `tex/*-content.tex` files (chunked bilingual architecture),
not in the old `tex/en/` and `tex/fr/` directories.

| Section | Pages | Digitized (FR) | FR QC | FR Cross-refs | Translated (EN) | EN QC |
|---|---|---|---|---|---|---|
| Preface | 215 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Introduction | 215–232 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Ch. I: Typical Positions | 233–258 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Ch. II: Stochastic Convergences | 259–292 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Ch. III: Random Functions | 293–306 | ✅ | ✅* | ✅ | ✅ | ✅* |
| Note additionnelle | 306–308 | ✅ | ✅* | ✅* | ✅ | ✅* |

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

## Ch. III FR QC — done 2026-05-24 (`✅*` = QC complete, items flagged for author)

Earlier session wrote FR+EN simultaneously, bypassing the FR checkpoint. EN has been
stripped back to `[EN translation pending]` stubs. All `digitization_notes.md` items
resolved and verified against the original PDF (pp. 293–306) with a page-by-page render:

- ~~Missing chapter-opening paragraph~~ (added)
- ~~Sloppy I–IV list~~ (now `enumerate[label=\Roman*.]`)
- ~~`1°`/`2°`/`I`/`II`/`I bis` as raw text~~ (new `fredegre` env in `paperstyle.sty`, with `\ref`)
- ~~Hallucinated `½` in (105)~~ (removed; matches Ch. II distance form)
- ~~Hard ref `(105)`~~ (now `\eqref`); in-chapter `\eqref` for (101)(102)(103)(105)
- ~~Bare `|...|`~~ (now `\left|...\right|`); ~~spurious `\cdot` (p.300 multline)~~ (removed)
- ~~Roman-font `\mathrm{E}`/`\mathrm{P}`/`\mathrm{Z}`~~ (plain italic, matching Ch. II)
- ~~`\textit`~~ → `\emph`; structural labels → `fredegre`
- ~~Overlong eqs (106)(112)(114)(116)(537) and union ineq~~ (broken to fit half-column)
- ~~Wrong inequality p.302: `(X_0^{(n)},ξ)` → `(X_0,X_0^{(n)})`~~ (fixed vs PDF)
- ~~`\frac` spurious bar in (112)/(114)~~ (now `\substack`)
- ~~Missing sentence after (115)~~ (added: "C'est une généralisation… page 277")
- ~~Footnote `(1)` anomaly p.301~~ (editorial FR footnote documenting the duplicate call)

**Flagged for author verification at checkpoint (hard-to-read scans / judgment calls):**
- (113) set to `(X(t),ξ)` (convergence to ξ) vs (113 bis) `(X(t),X(t_0))` — were identical before
- (114) — structure rebuilt; relation symbols `< / ≤` hard to read in original
- p.298 "fonction aléatoire $Z(t)$" — almost certainly a typo for `X(t)`; left as `Z(t)`
- p.304 inequality "Prob{$X_0 \in E$ et …}" — original glyph may be interior `i`, not `E`

**`\pageref` cross-ref pass — done 2026-05-24.** Each raw page number to a translated
section was verified against the original PDF and mapped to the FR-side label of the
matching concept:
- p. 221 → `sub:statproblaw`; p. 255 → `sub:produit_scalaire` (label newly added in Ch. I)
- p. 263/264 → `sub:conv_prob_distance`; p. 272 → `sub:equal_summability`
- p. 277 → `sub:prob_implies_legal`; p. 279/280 → `sub:separable`
- p. 282 → `sub:condition_prob_conv_xn`; p. 286 → `sub:kolmogorov_formula`
- p. 287 → `sub:intervention_limite`; p. 288 → `sub:autre_forme`; p. 291/292 → `sub:condition_as_convergence`
- p. 296 (self-ref) → `par:chIII:mq_bound` (label newly added in Ch. III, chunk 5)
- Left raw (correctly): p. 317 (Note add., untranslated), p. 235 (external "R.T. I^er"),
  p. 301 (inside the editorial footnote, describes the *original's* physical layout)

All references resolve (no `??`); build is 88 pages clean.

## Ch. III EN translation + QC — done 2026-05-24

EN translated by a Sonnet agent (delegated), paragraph-by-paragraph within each chunk,
from the user-approved FR-only file. Opus QC pass performed against the full md-documented
scope (not just translation accuracy):
- **Translation:** all 15 chunks faithful and complete vs FR; formal register; one sentence
  per line; `\emph` (not `\textit`) for emphasis; equations copied verbatim with French
  inside `\text{}` translated (pour→for, et→and, ou→or). The user's edited (112)/(114)
  stacked-condition forms were correctly mirrored into EN.
- **Engineering fixes applied in QC:** EN footnote on (114) pointed at the FR-side label
  `eqn:fr:chIII:as_conv_II` → corrected to the EN label `eqn:chIII:as_conv_II`. Stale
  header-comment status refreshed. "introduced on (p…)" → "introduced (p…)".
- **Notation consistency:** FR "segment" was rendered "interval" in one chunk → unified to
  "segment" (Ch. I/II house term). "triangular inequality" already matches Ch. II.
- **Cross-refs:** EN uses EN equation labels for in-chapter `\eqref`, `_en` for headings/
  fredegre, and reuses FR-side labels for cross-chapter `\pageref` (matches Ch. I/II). Build
  clean: no undefined / multiply-defined references. Footnote counts match FR per chunk.

**Resolved on author review (2026-05-24):**
- Bibliographic: footnote "Voir page 235 de R.\,T.~I^{er}" (FR + EN) → `\parencite[p.~235]{frechet28}`
  in both columns; renders "(Fréchet 1928, p. 235)" via biber. (R.T. 1er = frechet28, per Ch. II.)
- (113 bis) tag `\tag{113\,\textit{bis}}` → `\tag{$113^{\mathrm{bis}}$}` (superscript), matching
  Ch. II's `$87^{\mathrm{bis}}$`. Footnote 41 (the (114) editorial note) EN verified faithful.

## Note additionnelle FR digitization + QC — done 2026-05-24

FR transcribed by a Sonnet agent (delegated; PDF pp. 93–95, the "NOTE ADDITIONNELLE"
heading onward), into `tex/NoteAdditionnelle-content.tex` (+ wrapper + frechet48.tex
include + section-heading chunk, which I scaffolded). FR-only: all `\enchunk{}` are stubs.
Opus FR QC against the original PDF caught several math errors the clean build masked:
- F_n / F: `\leq` → strict `<` (Fréchet's distribution functions use `X_k < x_k`); the F
  definition had also dropped the `…, X_n < x_n,` term — restored.
- F = lim F_n: argument `x_n, x_{n+1}` → `x_p, x_{p+1}` (matches original; avoids clash with
  the limit index n).
- G and the prismatoid display: right side `\leq y` → `< y` (semi-open `x_k ≤ X_k < y_k`,
  consistent with "semi-ouverts").
- "des prismatoïdes" → "des **sortes de** prismatoïdes" (dropped words restored).
- `F_n(…, X_n)` capital-X typo → `x_n`, with a French footnote per the typo convention.
Cross-reference pass: `(86)` → `\eqref{eqn:fr:limitintersect}`; "page 224" (the difficulty of
extending the mean to non-vector spaces) → `\pageref{sub:theoryaverages}` (resolves to p. 8);
Banach footnote "Pages 187–188 de la Théorie des opérations linéaires…" → `\parencite[pp.~187--188]{banach1932}`
(new bib entry added to references.bib). Build clean (91 pp.), no undefined refs/citations;
equations verified to fit the half-width column by page render.

**Second author-review pass — resolved 2026-05-24 (digitization_notes.md feedback):**
- Guillemets « … » → `` ``…'' `` (séparable, coordonnées, différence n^ième).
- Dense sequence `\frfont{N}` → plain italic `N` (matches Ch. II's `$N$`); universal space
  `\frfont{D}_\omega` → plain italic `$D_\omega$` (both: not script, per the original).
- Bare prose variables typeset as Roman text → math: `X`, `Y`, `F` wrapped in `$…$` throughout
  (the QC miss the author flagged). Removed a stray blank line before a display.
- F-definition realigned (was a right-aligned `multline*` tail) so the wrapped line aligns
  under `X_1`.
- Footnote "Voir note (¹), p. 283": kept Fréchet's reference and added an editorial note that
  the designated note is **not found in the digitized original** — unknown whether scan
  omission or a typo in the reference (author confirmed it is invisible in the original).
- Banach reference: kept as a footnote (author indifferent). "page 224" → `sub:theoryaverages`
  (author cannot verify the French; left to my judgement — it is the mean-extension passage).

Build clean (91 pp.); guillemets, `\frfont{N}`, `\frfont{D}` all eliminated; equations and the
editorial footnote verified by page render.

## Note additionnelle EN translation + QC — done 2026-05-25

EN translated by a Sonnet agent (delegated; paragraph-by-paragraph), then an Opus QC pass:
- All 5 chunks faithful and complete vs FR; one sentence per line; `\emph` not `\textit`;
  `` ``…'' `` quotes; equations mirror the FR (unnumbered, no `\tag`); fonts mirror the FR
  (`\frfont{S}`, `\frfont{C}`; plain `$N$`, `$D_\omega$`); no bare prose variables.
- Cross-refs: `\eqref{eqn:limitintersect}` (EN-side label for eq. 86), `\pageref{sub:theoryaverages}`
  (cross-chapter, reused), `\parencite{banach1932}` — all resolve. Footnote counts match (3 each).
- QC fixes to the EN: "Moreover" → "Lastly" ("Enfin"); "whose each element is" → "each element
  of which is"; "max as $n$ varies of" → "max over $n$ of"; refreshed the stale header comment.
- Build clean (91 pp.), no undefined/multiply-defined refs; EN column verified by page render.

**With this, the entire paper (Preface → Note additionnelle) is digitized and translated.**

## Next actions (in order)

1. ⛔ Human checkpoint — user reviews EN Note additionnelle
2. Final whole-paper synthesis pass (Opus)
    - Cross-section notation consistency; all references resolve; terminology stable; narrative flow
    - ✅ **Consistency pass — DONE (2026-05-27).** Done & committed: (84e8c0e) harmonized bis/ter equation tags to inline `N\,\textit{bis}` (was 4 formats); fixed 7 `m.o.~$k$` → `m.\,o.\,$k$`. Verified clean: no raw `\mathbb`/`\mathfrak`/`\operatorname` in content; `\Prob` used consistently (346×); "metric space" (70×, no variants); "mean of order" (36×, uniform). **Findings — resolved with user (fidelity to Fréchet's text):** (1) "presque certain(ement)" is Fréchet's term for the technical almost-sure / probability-1 concept (a.s. convergence section, a.s. equality, events holding w.p. 1). User chose the *technical meaning* → standardized all 51 instances to "almost surely"/"almost sure" (the predicate "it is almost certain that $X(t)$ is continuous" rephrased to "$X(t)$ is almost surely continuous"); FR keeps Fréchet's "presque certain(ement)". Done. (2) lone "random variable" — **kept** (faithful to Fréchet's one-off "variable aléatoire"; do not normalize). (3) "typical value/element" — **kept**; verified they match the FR ("valeur(s) typique(s)", "élément typique") and are faithful contextual variants of "position typique". **Targeted narrative-flow pass — DONE:** read all section openings/closings, the five inter-section transitions, and the overall arc (Preface → Intro → I → II → III → Note). Arc coherent and explicitly signposted (Ch III opens "In the preceding chapters… The idea naturally arises of extending…"); transitions smooth; English fluent; consistency fixes render correctly in context; boundary cross-refs resolve. No mechanical issues found at the boundaries. (Did NOT do a full line-by-line re-read, per agreed scope — that remains available if wanted.)
    - ✅ **Equation renumbering pass — DONE (commit cd6e03a, 2026-05-26).** Verified against the original (journal pp. 270–272) that Fréchet genuinely skips (79) at the "Égale sommabilité" boundary. User chose to renumber (vs. preserve). Shifted every `\tag` from (80) onward down by one (FR + EN); bis/ter variants track their base. Added a FR+EN translator's footnote at the first renumbered eq. Existing footnote's raw "(84)" → `\eqref{…limitunion}`; raw "(86)" kept as Fréchet's original number. *Open for user review:* the kept "(86)" mixes Fréchet's numbering with our renumbered "(83)" in the same footnote (StochasticConvergences ~L1461/1647) — visually confirmed renumbered eq (79) + footnote on p. 58, but did not eyeball the (86) footnote (build-clean + label-resolved only).
    - ✅ **English-side cross-reference targets — DONE (commits ad2690b + 0d602bf, 2026-05-26).** English text referenced French-side labels that go silent in monolingual mode (and gave the wrong page in bilingual since French runs longer). Fixed all 15 broken labels: (a) 5 `sub:` with no EN counterpart (dispersion_limit, convergence_in_probability, conv_prob_distance, equal_summability, produit_scalaire) — moved the `\label` from the FR `\topic` to the EN `\topic`; (b) `par:chIII:mq_bound` — added an EN-side `_en` label + repointed the English `\pageref`; (c) `eqn:fr:limitintersect` — repointed the English `\pageref` to `eqn:limitintersect`; (d) 8 `sub:` that already had an `_en` counterpart (separable, prob_implies_legal, condition_as_convergence, kolmogorov_formula, intervention_limite, condition_prob_conv_xn, autre_forme, almost_sure_convergence) — repointed 12 straggler English `\pageref`s to the `_en` labels. **Verified: converged mono build = 0 undefined refs; bilingual = 0 undefined.**
        - ⚠️ **Measuring undefined refs in the non-default build mode requires a *converged* build.** `latexmk -C` then a single-pass build reports *everything* undefined (no `.aux` yet); reusing the other mode's `.aux` *masks* real breakage. Reliable method used: `latexmk -C`, flip the flag, run `pdflatex` ×3, then grep `frechet48.log` for "Reference … undefined".
