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
* Line 433 Roman font inconsistency — check whether any \mathrm{} usages remain in non-Y/Z contexts.
* Equation overflow scan on lines 1054, 1071, 1077, 1111 — confirm visually in next review session.

