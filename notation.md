# Notation conventions

Tracks the implicit notation deltas between Fréchet's 1948 original and the English translation in this repo. Built incrementally, section by section, by reading existing translated `tex/` files side-by-side with the corresponding pages of `frechet48_original.pdf`.

**Coverage so far:** Preface, Introduction (pp. 215–229).

## Math notation

### Preserved from Fréchet

| Concept | Notation | Notes |
|---|---|---|
| Distance / deviation between two elements | `(a, b)` | Kept as-is — *not* replaced with `d(a, b)`. |
| Random vs. certain (non-random) elements | Uppercase `X, Y, ...` (random) vs. lowercase `a, b, ...` (certain) | Distinction is load-bearing throughout the paper; preserve it. |
| Mean / equiprobable position | `\overline{X}` | Used for both, distinguished by which lower bound is being minimized. |
| k-th root of k-th moment | `\sqrt[k]{\mathscr{M}(X, a)^k}` | Nested radical kept; not rewritten as `^{1/k}`. |
| Binomial coefficient | `C_{2r}^{s}` | *Not* modernized to `\binom{2r}{s}`. |
| Probability of a probabilizable set | `p(e)` | Kept. |
| Distribution function (real case) | `F(x)` | Standard. |

### Modernized — font/glyph changed, concept preserved

Fréchet writes several letters in Fraktur (`\mathfrak{}`). The translation systematically substitutes script (`\mathscr{}`). The letter is preserved; the typeface is modernized.

| Concept | Fréchet | Translation | LaTeX |
|---|---|---|---|
| Mean (expectation) operator | `𝔐` (`\mathfrak{M}`) | `\mathscr{M}` | `\mathscr{M}(X, a)` |
| Underlying set of elements | `𝔈` (`\mathfrak{E}`) | `\mathscr{E}` | `\mathscr{E}` |
| Metric space (*espace distancié*) | `𝔇` (`\mathfrak{D}`) | `\mathscr{D}` | `\mathscr{D}` |
| Family of probabilizable sets | `𝔏` (`\mathfrak{L}`) | `\mathscr{L}` | `\mathscr{L}` |

The mean operator is intentionally **not** rewritten as `\mathbb{E}` or the `\E{}` macro from `probmath.sty`. Fréchet's `M` carries the paper's specific generalization of the mean — keep it, just lighten the typeface.

### Probability statements

Fréchet writes `Pr.{...}` or `Pr{...}`. The translation uses literal `\text{Prob}\{...\}` (or `\text{Prob}\left\{...\right\}` for sized braces).

`probmath.sty` defines `\Prob{...}` rendering as `\mathbb{P}(...)`. The translation does **not** currently use this macro. See Open Questions §1.

## Vocabulary (French → English)

Established by the existing tex files; verified pp. 215–229.

| French | English |
|---|---|
| espace distancié | metric space |
| élément aléatoire | random element |
| écart | deviation |
| écart moyen | mean deviation |
| écart quadratique moyen | mean square deviation |
| valeur moyenne | mean value |
| valeur équiprobable | equiprobable value |
| position typique | typical position |
| élément typique | typical element |
| loi de probabilité | probability law |
| fonction de distribution | distribution function |
| ensemble probabilisable | probabilizable set |
| dispersion | dispersion |
| borne inférieure | lower bound |
| ordre *k* | order *k* |
| borné en moyenne d'ordre *k* | bounded in mean of order *k* |
| inégalité triangulaire | triangular inequality |
| inégalité de Schwarz | Schwarz's inequality |
| convergence stochastique | stochastic convergence |
| convergence en probabilité | convergence in probability |
| convergence presque certaine | almost sure convergence |
| presque certainement | almost surely |

Convergence-related terms appear in Chapter II (p. 259+); re-verify when translating that chapter.

## Structural conventions

- **Files.** One `tex/<DescriptiveName>.tex` per chapter / top-level section of the original. Use a content-descriptive name, not a number (e.g., `TypicalPositions.tex`, not `ChapterI.tex`).
- **Body headings beyond the TOC.** Fréchet's body has more headings than his TOC lists — e.g., "Définition de l'écart dans un espace abstrait" (p. 226) is a body heading absent from the TOC. Translate body headings as `\subsection{...}` regardless of TOC presence.
- **Equation labels.** Descriptive `\label{eqn:descriptiveName}` (translator-added). Fréchet's `(1), (2), ...` are not preserved; internal cross-refs use `\eqref{eqn:...}`.
- **Footnotes.** LaTeX `\footnote{}`. Fréchet uses `(¹), (²), ...`.
- **Bibliography.** `\parencite{...}` (biblatex authoryear). Fréchet's self-references come out of the footnotes and into `references.bib`.
- **Page references.** Two patterns appear: (a) keeping the original journal page number when pointing the reader at the original, e.g., "see p. 309"; (b) `\pageref{...}` for cross-references within the translation. Pick contextually; default to `\pageref` for self-references, original page number for pointers into the original.

## Resolved decisions

Baked into `paperstyle.sty` as centralized macros, enabling single-point control over notation choices:

1. **`\E{...}` for mean operator.** Redefines `probmath.sty`'s `\E` to render as `\mathscr{M}`, preserving Fréchet's letter but modernizing the typeface from Fraktur. Caller writes argument delimiters explicitly: `\E{(X, a)}`, `\E{|X - a|}`, `\E{X^2}`, etc.
2. **`\dist{a}{b}` for distance notation.** Renders as `(a, b)`, preserving Fréchet's notation (not modernized to `d(a, b)`). All distance/deviation references use this macro.
3. **`\frfont{letter}` for script-modernization toggle.** Renders as `\mathscr{letter}` by default (Fréchet's Fraktur letters modernized to script). Change the definition to `\mathfrak` to revert entire paper to Fraktur instantly. Applied to `\mathscr{E}`, `\mathscr{D}`, `\mathscr{L}`.
4. **`\binomf{n}{k}` for binomial coefficients.** Renders as `C_n^k`, preserving Fréchet's notation (not modernized to `\binom{n}{k}`).
5. **`\typpos{X}` for typical/equiprobable position.** Renders as `\overline{X}`, centralizing the overline notation for the two contexts where it appears (mean position and equiprobable value).
6. **`\Prob{...}` vs. literal `\text{Prob}`.** Keep literal `\text{Prob}\{...\}` (current usage). The `\Prob{}` macro from `probmath.sty` renders as `\mathbb{P}(...)`, which diverges from Fréchet's style.
7. **Page-reference policy.** Standardize on `\pageref{...}` for cross-references within the translation. For pointers into the original journal, use raw page numbers (e.g., "see p. 309").
8. **Convergence symbols (Ch. II).** Use the macros from `probmath.sty` (`\asto`, `\pto`, `\dto`, `\peq`, `\deq`) when Chapter II is translated. Avoids hand-writing convergence notation repeatedly.

## Project macros

Defined in `paperstyle.sty`. Centralize notation decisions so changes (e.g., reverting Fraktur modernization) can be made in one place.

```latex
% Font for script letters (Fraktur → script modernization toggle)
\newcommand{\frfont}[1]{\mathscr{#1}}

% Mean/expectation operator: \mathscr{M} with caller-supplied delimiters
\renewcommand{\E}[1]{\frfont{M}#1}

% Distance / deviation between two elements
\newcommand{\dist}[2]{(#1, #2)}

% Fréchet binomial coefficient C_n^k
\newcommand{\binomf}[2]{C_{#1}^{#2}}

% Typical / equiprobable position (overline notation)
\newcommand{\typpos}[1]{\overline{#1}}
```

**Usage examples:**

- Mean: `\E{\dist{X}{a}}` → 𝓜(X, a)
- Distance: `\dist{a}{b}` → (a, b)
- Script letters: `\frfont{E}` → ℰ
- Binomial: `\binomf{2r}{s}` → C₂ᵣˢ
- Typical position: `\typpos{X}` → X̄
