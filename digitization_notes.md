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
* Eq (79) location not yet identified. Between (78) and (80) on journal p. 271
  (PDF p. 58), no equation number is visible in any margin (hi-res render
  inspected). Multiple unnumbered displays appear in the Paul Lévy lemma
  proof; the most likely candidate per sequential numbering is the final
  inequality `\liminf_{p \to \infty} \E{(U_p, V)^k} \geq A` (line 440), but
  this needs visual confirmation from someone who can compare with the
  Centre Borel or other archival copies. Currently tagged as missing.
* Line 921 italic block: 7 overfull \hbox warnings persist around the long
  emphasized statement of the legal-convergence theorem. Splitting the
  \emph{} block does not help — the warnings come paired with "Command
  \small invalid in math mode" font warnings about \Prob{...\text{...}\}
  inside the italic context. Needs an Opus-level decision: refactor the
  paragraph (split sentences out of emph), define a math-mode-only Prob
  variant, or accept the warnings as known typography quirks.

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

