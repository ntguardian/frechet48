# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A French→English translation of Maurice Fréchet's 1948 paper *Les éléments aléatoires de nature quelconque dans un espace distancié* (the founding paper of metric statistics / Fréchet means), rendered as a LaTeX article. The source material is `frechet48_original.pdf` (97 pages, NUMDAM scan, original journal pagination ≈ pp. 215–329). The output is `frechet48.pdf`.

This is a translation project, not just a LaTeX document — the workflow is as important as the build.

## Build

```bash
latexmk -pdf frechet48.tex   # build (uses biber for bibliography)
latexmk -C                   # clean all generated files
```

The `frechet48.pdf` output is gitignored; `frechet48_original.pdf` (the input) is tracked.

## File layout

```
frechet48.tex               — main file; \subfile{} includes each section wrapper
tex/<Section>.tex           — wrapper only: bilingual switch, \ifcsname ifmainfile logic
tex/en/<Section>.tex        — English translation content (no preamble, \input-only)
tex/fr/<Section>.tex        — French digitization content (no preamble, \input-only)
paperstyle.sty              — style: geometry, fonts, biblatex, all project macros
references.bib              — bibliography
progress.md                 — per-section completion tracking (update as you work)
notation.md                 — notation delta map (Fréchet original vs. translation)
figures/                    — figures extracted from the original (currently empty)
```

Section files are named by content, not number (e.g., `TypicalPositions.tex`, not `Chapter1.tex`). Exception: `Introduction.tex` and `Preface.tex` are fine as-is.

## Non-obvious dependency

`probmath.sty` lives **outside** this repo at `~/texmf/tex/latex/local/probmath.sty` and is loaded via `\usepackage{probmath}` in `paperstyle.sty`. It defines standard probability/math macros (`\R`, `\PP`, `\E{}`, `\Var{}`, `\Prob{}`, `\indic{}`, `\asto`, `\pto`, `\dto`, `\defeq`, etc.). `paperstyle.sty` overrides several of these to match Fréchet's notation — check `paperstyle.sty` before reaching for raw `\mathbb{}` or `\operatorname{}`.

## Translation workflow

**Strict sequencing — do not skip steps or reorder.**

Per-section loop, repeated for every section of the original:

1. **Digitize → FR chunks** (Sonnet)
   Transcribe the French prose and math from `frechet48_original.pdf` into LaTeX. The OCR layer is unreliable for math; read the PDF pages directly. Correct clear Fréchet errors and add French `\footnote{}` noting the original (see style rules). One sentence per line.

2. **FR QC + cross-reference pass** (Opus + Sonnet)
   - (Opus) Verify transcribed equations match the original PDF. Flag notation decisions; correct any remaining errors with footnotes.
   - (Sonnet) Replace raw original-paper page numbers that refer to already-translated sections with `\pageref{label}`. Verify all `\eqref{}` labels resolve.
   **Do not begin translation until the FR is QC-clean.**

3. **⛔ Human checkpoint — user reviews completed FR.**
   Stop and present the FR as ready for review. Do not begin translation until the user explicitly approves.

4. **Translate → EN chunks** (Sonnet)
   Translate chunk by chunk, writing the file to disk after each chunk. Once all chunks are done, give the complete EN a review pass for consistency and accuracy. Apply notation conventions from `notation.md` and `paperstyle.sty`. One sentence per line.

5. **EN QC** (Opus)
   Verify the translation is accurate and complete against the FR. Check notation consistency with `notation.md` and existing translated sections. Translate or paraphrase any FR editorial footnotes.

6. **⛔ Human checkpoint — user reviews completed EN.**
   Stop and present the EN as ready for review. Do not begin the next chapter until the user explicitly approves.

7. **Add wrapper** — create or update `tex/<Section>.tex` and `frechet48.tex`.

8. **Build and commit.**

After all sections are done, do a **final whole-paper synthesis pass** (Opus) that checks cross-section notation consistency, all internal references resolve, terminology is stable, and narrative flow is intact. This step is not optional.

## Model routing

Choose the model that matches the task. Burning Opus on mechanical work depletes quota before high-leverage moments arrive.

| Task | Model |
|---|---|
| French digitization (PDF → `tex/fr/`) | Sonnet |
| French → English translation, paragraph by paragraph | Sonnet |
| LaTeX equation transcription from PDF | Sonnet |
| Build / grep / git plumbing | Sonnet or Haiku |
| Mechanical macro refactors (pattern → macro sweeps) | Haiku |
| Cross-reference pass (page numbers, `\eqref`, `\pageref`) | Haiku |
| Pure sed/awk/regex substitutions | Haiku |
| Notation/convention decisions ("should we do X?") | Opus |
| Math QC (does transcribed equation match original?) | Opus |
| Final whole-paper synthesis pass | Opus |

**Session-level switching (primary):** start digitization/translation sessions with `/model sonnet`. Reserve Opus sessions for QC and design decisions.

**Within-session delegation (secondary):** if already in Sonnet/Opus and a Haiku-level task surfaces, spawn an `Agent` with `model: "haiku"` rather than doing it yourself.

**Escalation heuristic:** if the answer is "follow the established pattern," stay in the current model or go lower. If the answer is "establish a new pattern," escalate to Opus.

## What "convention" means here

The project's notation conventions are not fully captured by `paperstyle.sty` and `probmath.sty`. They are the choices baked into the existing `tex/en/` files — the deltas between Fréchet's symbols and the symbols in the translation. When unsure on a new symbol, check `notation.md` and the existing translated files. If not covered, escalate to Opus before inventing.

## Style rules (apply in all tex content files)

- **One sentence per line.** Each sentence in `tex/en/` and `tex/fr/` files occupies its own line, however long. No hard line wraps within a sentence.
- **LaTeX quotation marks.** Use `` ``...'' `` not `"..."`.
<<<<<<< HEAD
- **Probability macro.** Use `\Prob{...}` (defined in `paperstyle.sty`), never `\text{Prob}`. This macro is for *events* with an explicit argument. Scalar probability values (e.g., a variable already defined as a probability) are written as plain math variables — no prefix. For displays that must break across a `multline` row, use `\Probbig{...}` instead — it uses `\bigl(...\bigr)` (independent sized delimiters that can split across rows), unlike `\left(...\right)` which must balance within a single line. (On `master` these were brace forms `\bigl\{...\bigr\}`/`\left\{...\right\}`; the `modern-notation` branch switched them to parentheses.) Never put a math-mode `\text{}` inside `\emph{}` or `\textit{}` — including a `\Prob{}`/`\Probbig{}` whose argument contains one (e.g. `\text{ et }`) — as it interacts with the italic font switch and generates spurious "Command \small invalid in math mode" warnings.
=======
- **French punctuation spacing is automatic — never hardcode it.** `paperstyle.sty` loads `babel` (`main=english,french`) and `\frchunk` wraps the French in `\foreignlanguage{french}{}`, so babel-french inserts the thin space before `; : ! ?` (and around guillemets) automatically in FR content. Write French punctuation tight (`mot:`, `mot;`) — do **not** type `~:`, `~;`, `~?`, ` :`, etc. babel normalizes a stray preceding space anyway. The English column stays tight (English rules) automatically. Exception: punctuation *inside math mode* (e.g. `= 0\,;` ending a displayed formula) is not handled by babel — keep manual `\,` there. Requires the `texlive-langfrench` package (provides `french.ldf`).
- **Probability macro.** Use `\Prob{...}` (defined in `paperstyle.sty`), never `\text{Prob}`. This macro is for *events* with an explicit argument. Scalar probability values (e.g., a variable already defined as a probability) are written as plain math variables — no prefix. For displays that must break across a `multline` row, use `\Probbig{...}` instead — it uses `\bigl\{...\bigr\}` which can split, unlike `\left\{...\right\}`. Never put `\Prob{}` or `\Probbig{}` inside `\emph{}` or `\textit{}`; the `\text{Prob}` inside interacts with the italic font switch and generates spurious "Command \small invalid in math mode" warnings.
>>>>>>> master
- **Footnote-only citations.** If a footnote contains only a `\parencite{}`, move it inline; remove the footnote.
- **Page references.** Use `\pageref{label}` for cross-references to already-translated sections. Use raw page numbers only for content not yet translated or references to other works.
- **`\liminf` vs `\lim`.** In Fréchet's original, an underlined `lim` is `\liminf`. Check carefully in definitions — the distinction is mathematically meaningful.
- **Introduction structure.** The Introduction is `\section*{Introduction}` (unnumbered) with `\subsection*{}` headings. Chapter I is the first numbered section.
- **Equation width.** The bilingual layout gives each column roughly half the normal text width. Every display equation must be mentally pre-screened against this constraint during transcription — not caught in a later review pass. Use `multline*` or `align*` proactively for any chain of inequalities or equality that would be borderline in a full-width column.
- **Definitions require PDF verification, not just symbols.** A mathematically plausible definition can be hallucinated just as easily as a symbol. Verify every named definition (events, sets, functions) directly against the original PDF at the point where it is introduced. Also check that the consequences stated immediately after a definition match the original — these are equally at risk.
- **Establish constructs before repeating them.** If a new named environment or heading style is needed (e.g., numbered Remarques, Application headings with variants), add a macro or environment to `paperstyle.sty` on first occurrence rather than writing it ad-hoc. Ad-hoc patterns get copied and then require global sweeps to fix.
- **Add a `\label{sub:SLUG}` immediately after every `\topic{}` heading** at digitization time. These labels are needed for `\pageref{}` cross-references throughout the chapter. Adding them retroactively requires a separate pass and risks missing some. Use a short descriptive slug, e.g., `\label{sub:equal_summability}`.
- **Equation labels must be chapter-scoped.** Use a prefix that includes the chapter, e.g., `eqn:fr:chII:NAME` not `eqn:fr:NAME`, to avoid collisions with identically-named labels in other chapters.
- **Scalar thresholds and constants are plain italic.** Variables like N, D, p used as scalar thresholds or constants must be plain italic math (`N`, `D`, `p`), never `\mathrm{N}` or `\mathrm{D}`. The `\mathrm{}` wrapper is only appropriate for multi-letter operator names.
- **Fréchet's typos are corrected in the FR with a French footnote.** When the original contains a clear mathematical error, correct it in the FR digitization and add a `\footnote{}` (in French) noting what Fréchet originally wrote. Standard phrasing: ``Le texte original de Fréchet porte X~; il s'agit manifestement d'une coquille, [brief reason].'' The EN translation uses the corrected form and may translate or paraphrase the footnote.
