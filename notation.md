# Notation conventions

Tracks the implicit notation deltas between Fréchet's 1948 original and the English translation in this repo. Built incrementally, section by section, by reading existing translated `tex/` files side-by-side with the corresponding pages of `frechet48_original.pdf`.

**Coverage so far:** Preface, Introduction (pp. 215–232), Chapter I: Typical Positions (pp. 233–258).

## Math notation

### Preserved from Fréchet

| Concept | Notation | Notes |
|---|---|---|
| Distance / deviation between two elements | `(a, b)` | Kept as-is — *not* replaced with `d(a, b)`. Use `\dist{a}{b}` macro. |
| Random vs. certain (non-random) elements | Uppercase `X, Y, ...` (random) vs. lowercase `a, b, ...` (certain) | Distinction is load-bearing throughout the paper; preserve it. |
| k-th root of k-th moment | `\sqrt[k]{\mathscr{M}(X, a)^k}` | Nested radical kept; not rewritten as `^{1/k}`. |
| Binomial coefficient | `C_{2r}^{s}` | *Not* modernized to `\binom{2r}{s}`. Use `\binomf{}{}` macro. |
| Probability of a probabilizable set | `p(e)` | Kept. |
| Distribution function (real case) | `F(x)` | Standard. |
| Scalar product of two "vectors" | `\scalprod{YZ}{YT}` → `YZ \cdot YT` | Use the `\scalprod{a}{b}` macro (renders `a \cdot b`); centralizes the notation. *Not* bare `YZ \cdot YT`, `\text{YZ.YT}`, or `YZ.YT`. |
| Global random element | `\glob{X}` → `[X]` | The element viewed *globally* across all trials (in $\frfont{B}_k$/$\Delta$), distinct from `X` (its value in one trial). Use the `\glob{X}` macro; centralizes the bracket convention so it can be modernized. Candidate instances catalogued in `global_element_audit.md`. |

### Typical positions — two distinct symbols

Fréchet uses a **single overline** for the mean position (order 2) and a **double overline** for the equiprobable position (order 1). These are distinct macros:

| Concept | Order | Symbol | Macro |
|---|---|---|---|
| Mean position (*position moyenne*) | 2 | $\overline{X}$ | `\typpos{X}` |
| Equiprobable position (*position équiprobable*) | 1 | $\overline{\overline{X}}$ (close double overline) | `\eqipos{X}` |

`\typpos{}` also applies to coordinates $\overline{X}_k$, function means $\typpos{X(t)}$, etc. `\eqipos{}` applies wherever the equiprobable position symbol appears.

For the "typical position of Y" in the global-elements generalization (last section of Ch. I), the original uses $\hat{Y}$ — write `\hat{Y}` directly, not `\typpos{Y}`.

### Modernized — font/glyph changed, concept preserved

Fréchet writes several letters in Fraktur (`\mathfrak{}`). The translation systematically substitutes script (`\mathscr{}`). The letter is preserved; the typeface is modernized.

| Concept | Fréchet | Translation | LaTeX |
|---|---|---|---|
| Mean (expectation) operator | `𝔐` (`\mathfrak{M}`) | `\mathscr{M}` | `\E{arg}` macro |
| Underlying set of elements | `𝔈` (`\mathfrak{E}`) | `\mathscr{E}` | `\frfont{E}` |
| Metric space (*espace distancié*) | `𝔇` (`\mathfrak{D}`) | `\mathscr{D}` | `\frfont{D}` |
| Family of probabilizable sets | `𝔏` (`\mathfrak{L}`) | `\mathscr{L}` | `\frfont{L}` |
| Family of functions | `𝔉` (`\mathfrak{F}`) | `\mathscr{F}` | `\frfont{F}` |
| Space of bounded random elements | `𝔅_k` (`\mathfrak{B}_k`) | `\mathscr{B}_k` | `\frfont{B}_k` |

The mean operator is intentionally **not** rewritten as `\mathbb{E}` or the `\E{}` macro from `probmath.sty`. Fréchet's `M` carries the paper's specific generalization of the mean — keep it, just lighten the typeface.

### Probability statements

Use `\Prob{...}` macro (defined in `paperstyle.sty`), which renders as `\text{Prob}\left\{...\right\}`. This matches Fréchet's style. Do **not** use `\mathbb{P}(...)`.

### Absolute values in display math

Always use `\left|...\right|`, never bare `|...|`, for absolute values in displayed equations. For inline math with short content, `|...|` is acceptable.

## Vocabulary (French → English)

Established by the existing tex files; verified pp. 215–258.

| French | English |
|---|---|
| espace distancié | metric space |
| élément aléatoire | random element |
| écart | deviation |
| écart moyen | mean deviation |
| écart moyen d'ordre k | mean deviation of order k |
| écart quadratique moyen | mean square deviation |
| valeur moyenne / position moyenne | mean value / mean position |
| valeur équiprobable / position équiprobable | equiprobable value / equiprobable position |
| position typique d'ordre k | typical position of order k |
| élément typique | typical element |
| loi de probabilité | probability law |
| fonction de distribution | distribution function |
| ensemble probabilisable | probabilizable set |
| dispersion | dispersion |
| borne inférieure | lower bound |
| ordre k | order k |
| borné en moyenne d'ordre k | bounded in mean of order k |
| inégalité triangulaire | triangular inequality |
| inégalité de Schwarz | Schwarz's inequality |
| presque certainement | almost certainly / almost surely |
| position typique généralisée | generalized typical position |
| définition auxiliaire | auxiliary definition |
| espace distancié global | global metric space |
| élément aléatoire global | global random element |
| produit scalaire généralisé | generalized scalar product |
| coefficient de linéarité / d'alignement | linearity / alignment coefficient |
| convergence stochastique | stochastic convergence |
| convergence en probabilité | convergence in probability |
| convergence presque certaine | almost sure convergence |

Convergence-related terms appear in Chapter II (p. 259+); re-verify when translating that chapter.

## Structural conventions

- **Files.** One `tex/<DescriptiveName>-content.tex` per chapter (chunked bilingual architecture). Use a content-descriptive name, not a number (e.g., `TypicalPositions-content.tex`). A thin wrapper `tex/<Name>.tex` inputs the content file.
- **Headings.** In the original PDF: ALL SMALL CAPS → `\subsubsection{}` or higher. Mixed-case bold → `\topic{}` inline heading. Never conflate these.
- **Equation numbering.** Fréchet's original equation numbers (e.g., (20), (21), ...) are preserved using `\tag{N}\label{eqn:fr:name}` in FR and `\tag{N}\label{eqn:name}` in EN. Both columns show the same number. Unnumbered equations use starred environments (`equation*`, `multline*`, `align*`).
- **Footnotes.** LaTeX `\footnote{}` for explanatory content. Pure citation footnotes are replaced by inline `\parencite{}`.
- **Bibliography.** `\parencite{...}` (biblatex authoryear). Fréchet's self-references belong in `references.bib`, not in footnotes.
- **Page references.** `\pageref{label}` for cross-references within the translation. Raw page numbers only for pointers into the original journal that have no corresponding label yet.
- **Bilingual theorem environments.** Use the paired FR/EN environments from `paperstyle.sty`: `fremarque`/`enremark`, `fremarques`/`enremarks`, `frlemme`/`enlemma`, `frtheoreme`/`entheorem`. Each renders as `\medskip\noindent\textit{Name.} ---`.

## Resolved decisions

Baked into `paperstyle.sty` as centralized macros, enabling single-point control over notation choices:

1. **`\E{...}` for mean operator.** Redefines `probmath.sty`'s `\E` to render as `\mathscr{M}`, preserving Fréchet's letter but modernizing from Fraktur. Caller writes argument delimiters explicitly: `\E{(X, a)}`, `\E{\left|X - a\right|}`, `\E{X^2}`, etc.
2. **`\dist{a}{b}` for distance notation.** Renders as `(a, b)`, preserving Fréchet's notation.
3. **`\frfont{letter}` for script modernization.** Renders as `\mathscr{letter}`. Change to `\mathfrak` to revert the entire paper to Fraktur.
4. **`\binomf{n}{k}` for binomial coefficients.** Renders as `C_n^k`.
5. **`\typpos{X}` for mean position.** Renders as `\overline{X}` (single overline).
6. **`\eqipos{X}` for equiprobable position.** Renders as a tight double overline matching the original's typography.
7. **`\Prob{...}` for probability.** Renders as `\text{Prob}\left\{...\right\}`, matching Fréchet's style.
8. **Page-reference policy.** `\pageref{}` for self-references; raw page numbers for pointers into the original journal.
9. **Convergence symbols (Ch. II).** Use the macros from `probmath.sty` (`\asto`, `\pto`, `\dto`) when Chapter II is translated.
10. **`\scalprod{a}{b}` for the generalized scalar product.** Renders as `a \cdot b`. Centralizes the scalar-product notation (Ch. I global elements: `\scalprod{YZ}{YT}`; Ch. III random functions: `\scalprod{\xi X}{\xi X_0}`) in one place so it can be changed if desired.
11. **`\epsilon` redefined to `\varepsilon`.** Author input style: write `\epsilon` in the source; `paperstyle.sty` makes it render as `\varepsilon`. The whole paper uses `\epsilon` in the source.
12. **`\glob{X}` for the global random element.** Renders as `[X]` (Fréchet's bracket), centralizing the convention so it can be modernized in one place. Candidate instances are catalogued in `global_element_audit.md` for review before the macro is applied across the paper.

## Project macros

Defined in `paperstyle.sty`. Centralize notation decisions so changes can be made in one place.

```latex
\newcommand{\frfont}[1]{\mathscr{#1}}        % Fraktur → script toggle
\renewcommand{\E}[1]{\frfont{M}#1}           % Mean operator \mathscr{M}
\newcommand{\dist}[2]{(#1, #2)}              % Distance (a, b)
\newcommand{\binomf}[2]{C_{#1}^{#2}}        % Binomial C_n^k
\newcommand{\typpos}[1]{\overline{#1}}       % Mean position (single overline)
\newcommand{\eqipos}[1]{...}                 % Equiprobable position (double overline)
\renewcommand{\Prob}[1]{\text{Prob}\left\{#1\right\}}  % Probability
\newcommand{\scalprod}[2]{#1 \cdot #2}       % Generalized scalar product a . b
\newcommand{\glob}[1]{[#1]}                  % Global random element [X]
\renewcommand{\epsilon}{\varepsilon}         % author style: \epsilon -> \varepsilon
```

**Usage examples:**

- Mean of distance: `\E{\dist{X}{a}}` → 𝓜(X, a)
- Distance: `\dist{a}{b}` → (a, b)
- Script letters: `\frfont{D}` → 𝒟
- Mean position: `\typpos{X}` → X̄
- Equiprobable position: `\eqipos{X}` → X̄̄ (double overline)
- Scalar product: `\scalprod{YZ}{YT}` → YZ · YT
- Epsilon: write `\epsilon` in source → renders as `\varepsilon` (ε)
