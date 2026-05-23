---
title: "Digitization Notes"
author: "Curtis Miller"
---

# Digitization Notes

## ``StochasticConvergences.tex``
* I have made manual edits to the tex file; examine them and consider what could be done to reduce the number of manual edits needed.

## Resolved in session (2026-05-22)
* Lines 261–292 hallucination: fixed — wrong e_p definition replaced with correct consecutive-pair definition and its consequence.
* Y/Z Roman vs italic (global): fixed — \mathrm{Y} and \mathrm{Z} replaced with plain italic throughout.
* \mathfrak{B}_k on line 447: fixed — replaced with \frfont{B}_k.
* Line 413 long equation: fixed — split with multline*.
* Line 498 sloppy multline: fixed — converted to align* for proper alignment.
* Lines 737, 792, 801, 809, 822, 830, 895, 1097, 1118, 1137: long equations fixed.
* Lines 902–913 large italic block: refactored — the display equation removed from italic scope; \emph used instead of \textit.
* Application macro: added \papplication[label] to paperstyle.sty; all Application occurrences updated.
* Pr vs Prob consistency (line 1035+): fixed — \Pr \Gamma etc. replaced with plain \Gamma (scalar probability values need no prefix).
* \varpi → \bar{\omega}: fixed globally.
* Remarks environment (lines 1205+): fixed — \medskip\noindent\textit{Remarque I.} replaced with \begin{fremarque}[I]...\end{fremarque}; fremarque environment updated to accept optional label.

## Open
* "Command \small invalid in math mode" warnings persist across many lines
  in the bilingual output. Source is paracol column re-rendering of
  \emph{}/\textit{} content that contains \text{} from \Prob{} macros.
  Splitting individual blocks (e.g., line 921 theorem statement) reduces
  but does not eliminate the warnings. Build succeeds; warnings are benign
  but noisy. Long-term fix would require a math-mode-safe Prob variant or
  global \emph{} → \textbf{} substitution.

## Resolved in math QC pass (2026-05-23, Opus)

* **Eq (79) confirmed absent in original.** Rendered PDF p. 58 (journal 271)
  at 200 dpi and inspected. No equation number (79) appears in any margin
  anywhere on the page; the sequence of displays in the Paul Lévy lemma
  proof goes (78) → unnumbered chain → (80). Fréchet skipped (79). FR
  file already had no (79); no change needed.

* **Eq (71) corrected.** Original is `Prob[(X_m, X_n) < ε]` (strict `<`,
  subscripts m,n). FR had `\Prob{(X_n, X_m) \leq \varepsilon}` — both the
  order and the relation symbol were wrong. Fixed at line 236.

* **Eq (71) Slutsky footnote: page reference fixed.** Footnote on line 600
  pointed at `sub:legal_convergence` (self-reference to its own section).
  Corrected to `sub:prob_implies_legal`, which is what the original's
  "page 277, note (2)" actually references.

* **R.T. citation footnote text restored.** Line 232 footnote had "; Nous"
  joining sentences with a semicolon and was missing the "1\textsuperscript{er}"
  designation. Restored to match the original's punctuation and "R.~T., 1\textsuperscript{er}.".

* **Legal-convergence theorem footnote double-negation fixed.** Line 693
  footnote had "n'imposant pas la convergence" — extra "pas" was a
  digitization typo creating a double negation. Removed "pas".

* **Line 807 multline subscripts fixed.** FR had `[X ∈ U_r^q et X_n ∈ U_r^q]
  ou ... ou [X ∈ U_p^q et X_n ∈ U_p^q]` (using r and p indices); original
  starts at 1 and ends at r. Corrected to `[X ∈ U_1^q ...] ou ... ou
  [X ∈ U_r^q ...]`.

* **Line 1097 ε_X relation symbol fixed.** Original on PDF p. 76 has
  `Prob[ε_X < ε] < η` (strict `<` inside Prob). FR had `\leq`. Corrected
  to strict `<` to match.

* **Eq (86)/(84) Fréchet typo flagged.** Added `%QC: FRÉCHET TYPO` comment
  at line 829 (the "en vertu de~\eqref{eqn:fr:limitintersect}" citation).
  Original cites (86) but the limit of a nested-union is (84). EN
  translator should add an editorial footnote.

* **Eq (501) Fréchet typo flagged.** Line 501 LHS `\E{U_p(b, Z)}` is the
  faithful original; analogy with the previous unaveraged inequality
  shows the intended argument is `(b, X)`. Restored to `(b, Z)` and
  flagged. (Earlier QC had silently "corrected" to `(b, X)`.)

* **U_p definition Fréchet typo flagged.** Application I (line 532)
  defines `U_p(c, X) = (c, X) pour (c, X) > p` without the `^r` exponent.
  Original (PDF p. 60) confirms the typo — `(c, X)` is missing `^r`. The
  later identity `W_n^r = (c, X)^r = U_p(c, X)` requires `^r`. Restored
  to faithful `(c, X)` and added typo flag.

* **Second Fréchet typo in convergence proof flagged.** Line 1168
  argument `Γ_{n,n+r}(ε_q)` should be `Γ_{n,n+r}(2ε_q)` to match the
  previous line. Faithful to the original with a QC flag.

* **One-sentence-per-line fix (line 227–228).** "Dans un espace
  distancié...critère de Cauchy" was split across two source lines.
  Joined into a single line per style convention.

* **\mathcal{S} and \mathcal{G} replaced with \frfont{S} and \frfont{G}.**
  Project convention uses \mathscr (via \frfont) consistently; the
  three \mathcal occurrences (lines 304, 310, 1202) were inherited from
  pre-convention drafting.

* **Line 921 typography refactored.** The legal-convergence theorem
  statement had \Prob{...\text{...}} inside \emph{}, generating "small
  invalid in math mode" warnings. Refactored to close the \emph{} block
  around the \Prob{...} call and reopen it after. Warnings reduced but
  not eliminated globally (see Open).

## Resolved in QC pass (2026-05-22, Opus)
* Eqs (68) and (69) added on journal p. 261 — labels eqn:fr:typposdistsplit
  and eqn:fr:typposdiffvanish. Margin numbers are not visible in the original
  scan but the displays themselves match Fréchet's sequential pattern.
* \mathrm{D}, \mathrm{N}, \mathrm{N}' replaced with plain D, N, N' in the
  dispersion section and égale sommabilité application — Ch. I convention
  is plain italic for thresholds and scalar constants.
* Three \bar{X}_n instances on lines 50-69 replaced with \hat{X}_n to match
  Fréchet's original (which uses hat for typical positions in this section).
* $p_n$ in the Bernoulli paragraph (line 118) corrected to $p$ — transcription
  typo (original prints italic p).
* \text{Prob} violation in the Kolmogorov spell-out (line 1031) replaced
  with the new \Probbig{} macro (\bigl\{...\bigr\} delimiters, splittable
  across multline rows).
* eqn:fr:phibound label collision with Ch. I resolved by renaming Ch. II's
  to eqn:fr:phidefbound.
* \label{sub:separable} added at first definition of separable space.
* Nine other section labels added (sub:dispersion_limit,
  sub:convergence_in_probability, sub:equal_summability,
  sub:legal_convergence, sub:prob_implies_legal,
  sub:condition_prob_conv_to_X, sub:condition_prob_conv_xn,
  sub:almost_sure_convergence, sub:intervention_limite).
* All raw "page~NNN" references to in-document content (journal pp. 261,
  262, 266, 272, 276, 277, 279, 282, 284, 287) converted to \pageref{}.
* Cartesian-coords align* (line 98) reformatted; 81pt overfull eliminated.
* Eq (93) spelled-out form converted from single-line \Prob{} to
  multline*+\Probbig{} (1.9pt residual is cosmetic).
* eq (86) reference in Kolmogorov section verified against PDF p. 281:
  Fréchet writes "en vertu de (86)" in the original, even though the
  context (increasing-union limit) calls for (84). Apparent typo is in
  the original source; FR file faithfully reproduces it. Flag for the
  EN translator to add a footnote.

