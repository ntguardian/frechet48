# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A French→English translation of Maurice Fréchet's 1948 paper *Les éléments aléatoires de nature quelconque dans un espace distancié* (the founding paper of metric statistics / Fréchet means), rendered as a LaTeX article. The source material is `frechet48_original.pdf` (97 pages, NUMDAM scan, original journal pagination ≈ pp. 233–329). The output is `frechet48.pdf`.

This is a translation project, not just a LaTeX document — the workflow is as important as the build.

## Build

```bash
latexmk -pdf frechet48.tex   # build (uses biber for bibliography)
latexmk -C                   # clean all generated files
```

The `frechet48.pdf` output is gitignored; `frechet48_original.pdf` (the input) is tracked.

## File layout

- `frechet48.tex` — main file; includes section files via `\subfile{}`.
- `tex/<Section>.tex` — one file per section of Fréchet's paper. New sections go here, named after the section. Use `tex/copyme.tex` as the template (it sets up the `subfiles` boilerplate and `refsection`).
- `paperstyle.sty` — project style: geometry, fonts (ebgaramond), biblatex (biber, authoryear), pulls in `probmath`.
- `references.bib` — bibliography.
- `figures/` — figures extracted from the original (currently empty).

## Non-obvious dependency

`probmath.sty` lives **outside** this repo at `~/texmf/tex/latex/local/probmath.sty` and is loaded via `\usepackage{probmath}` in `paperstyle.sty`. It defines the project's standard probability/math macros (`\R`, `\PP`, `\E{}`, `\Var{}`, `\Prob{}`, `\indic{}`, `\asto`, `\pto`, `\dto`, `\defeq`, etc.). Read it before reaching for raw `\mathbb{}` or `\operatorname{}` — the macro is probably already there.

## Translation workflow

Per-section end-to-end loop, repeated for each section of the original:
1. **Digitize** — transcribe the section (French prose + math) into LaTeX in its own `tex/<Section>.tex` file. Read pages of `frechet48_original.pdf` directly; the OCR text layer is unreliable for math and worth verifying for prose. Don't crop equations and feed them to a separate im2latex tool — context disambiguates Fréchet's archaic notation better than isolated crops.
2. **Modernize math notation** — match the conventions already established in the existing translated `.tex` files. Some of Fréchet's notation is preserved (e.g., binomial coefficients $C_{2r}^{s}$); some is replaced (e.g., $\mathscr{M}$ for the mean/expectation operator). The full set of "preserved vs. modernized" choices lives implicitly in the existing tex files — extract a notation map by side-by-side reading rather than guessing.
3. **Translate French → English paragraph by paragraph.** Whole-section bulk passes degrade quality on this paper. Small units, slow feed.
4. **QC the section.**

After all sections are done, do a **final whole-paper synthesis pass** that mimics the per-section pipeline at paper scale: cross-section notation consistency, internal references resolve, terminology stable, narrative flow intact. This step is not optional.

## What "convention" means here

The project's notation conventions are not fully captured by `paperstyle.sty` and `probmath.sty` (those only list available macros). They are the choices already baked into the existing English `.tex` files — i.e., the deltas between Fréchet's symbols and the symbols now appearing in the translation. When unsure on a new symbol, check whether the existing translation has handled it before; follow that. If not, ask before inventing.
