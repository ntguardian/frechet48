# TTS transcription conventions — DELTA for Chapters I–III + Note additionnelle

Companion to `transcription-conventions.md` (Preface + Introduction). Everything
settled there still holds; this file covers only what's **new** in the four
remaining sections (Typical Positions, Stochastic Convergences, Random
Functions, Note additionnelle). Same review rule: the first column is yours —
mark `ok`, or write a replacement / note.

Source scan: macro inventory across the four content files (≈5350 lines). The
sections are math-dense throughout — especially Stochastic Convergences (2373
lines), which is mostly convergence proofs.

---

## 1. Section structure — what becomes a spoken "header"

The remaining sections nest more deeply than the Introduction. Decision: which
levels get their own padded `-head` clip (0.7 speed, silence before+after) vs.
spoken inline at body speed.

| ok?                           | level (LaTeX)                                   | count | proposed treatment                                                                                                                                                |
|-------------------------------|-------------------------------------------------|-------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ok                            | `\section` (chapter title)                      | ~3    | padded `-head` clip, e.g. "Chapter Two. Stochastic convergences."                                                                                                 |
| ok                            | `\subsection`                                   | ~14   | padded `-head` clip                                                                                                                                               |
| ok                            | `\subsubsection` (ALL-CAPS title)               | ~6    | padded `-head` clip                                                                                                                                               |
| Pad it like any other section | `\topic{...}` (bold run-in subheading)          | ~81   | **[recommend]** spoken inline as its own short sentence at body speed, NOT a padded header (they're mid-flow topic markers; 81 padded breaks would over-fragment) |
| Pad it like any other section | `\namedtopic` / `\papplication` ("Application") | ~8    | spoken inline as a short sentence ("Application." / "Application one.")                                                                                           |

If you'd rather `\topic` also get the full padded-header treatment, say so — it's a one-line switch in the generator's logic.

---

## 2. New recurring notation → spoken form

|                                                               ok? | construct (renders as)                   | example                         | proposed spoken form                                                                                                                      | note                                                                                                     |
|------------------------------------------------------------------:|------------------------------------------|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
|                                                                ok | `\to`  (convergence / limit)             | `X_n \to X`                     | "X-n tends to X"                                                                                                                          |                                                                                                          |
|           Say "tends to zero at an equivalent rate to one over n" | `\to 0` with `\frac{1}{n}`               | `d([X],[X_n]) \to 0` with `1/n` | "tends to zero as one over n"                                                                                                             | Fréchet's "with 1/n" = as n→∞                                                                            |
|                                                                ok | `\lim_{n \to \infty}`                    | `\lim_{n\to\infty} a_n`         | "the limit, as n tends to infinity, of a-n"                                                                                               |                                                                                                          |
|                                                                ok | `\liminf` / `\limsup`                    | —                               | "the lower limit" / "the upper limit"                                                                                                     | underlined lim in original = liminf; meaningful                                                          |
|                                                                ok | **`\glob{X}`**  (renders `[X]`)          | `\dist{\glob{X}}{\glob{Y}}`     | **[recommend]** drop the bracket: "the distance between X and Y". State once at first use that brackets denote the global random element. | alt: say "the global element X" every time — faithful but very verbose (×341, almost all inside `\dist`) |
|                                                                ok | `\PP`, `\Prob`, `\Probbig` (probability) | `\PP\glob{d(X_n,X) > \epsilon}` | "the probability that the distance from X-n to X exceeds epsilon"                                                                         | unify all three to "the probability that / of …"                                                         |
|                                                                ok | sequence superscript `X^{(n)}`           | `X^{(n)}`                       | "X-n" (same as a subscript X_n)                                                                                                           | aurally identical to subscript; both mean "the n-th term" — see clunky list for the double-index case    |
|                                                                ok | `\overline{X}` = `\typpos{X}`            | `\typpos{X}`                    | "the mean position of X"                                                                                                                  | already in base conventions                                                                              |
|                                                                ok | `\overline{...}` / `\bar{...}` (other)   | `\overline{Y}`                  | "the mean of Y" / "Y-bar"                                                                                                                 | flag if a non-mean overline appears                                                                      |
| ok, but also look for opportunities to say what the hat signifies | `\hat{X}`                                | —                               | "X-hat"                                                                                                                                   |                                                                                                          |
|                                                                ok | `\equiv`                                 | `a \equiv \typpos{X}`           | "is identical to" (or "coincides with")                                                                                                   |                                                                                                          |
|                                                                ok | `\neq`                                   | —                               | "is not equal to"                                                                                                                         |                                                                                                          |
|                                                                ok | `\implies`                               | —                               | "implies"                                                                                                                                 |                                                                                                          |
|                                                                ok | `\in` / `\subset` / `\supset`            | `a \in \frfont{D}`              | "belongs to" / "is a subset of" / "contains"                                                                                              |                                                                                                          |
|       Cap can be called "and", cup can be "or", the rest are fine | `\cap` / `\bigcap` / `\setminus`         | —                               | "intersect" / "the intersection of" / "minus" (set difference)                                                                            |                                                                                                          |
|                                                                ok | `\max` / `\sup` / `\inf`                 | —                               | "the maximum of" / "the supremum of" / "the infimum of"                                                                                   |                                                                                                          |
|                                                                ok | `\scalprod{a}{b}`                        | —                               | "the scalar product of a and b"                                                                                                           |                                                                                                          |
|                                                                ok | `\pm` / `\mp`                            | —                               | "plus or minus" / "minus or plus"                                                                                                         |                                                                                                          |
|                                                                ok | `\infty`                                 | —                               | "infinity"                                                                                                                                |                                                                                                          |
|                                                                ok | `\forall`                                | —                               | "for all"                                                                                                                                 |                                                                                                          |

---

## 3. Greek-letter pronunciation (please test, as with the names)

These appear constantly in the proofs. `\epsilon` (×608) and `\gamma` (×173)
especially. Same caps quirk as the names — propose lowercase respellings only
where Kokoro's default is likely wrong; please test and correct in the `ok?`
column. Where a default is probably fine I've written "default".

| ok?                                                                                                     | letter                                    | proposed for TTS                        | note                                                             |
|---------------------------------------------------------------------------------------------------------|-------------------------------------------|-----------------------------------------|------------------------------------------------------------------|
| ok                                                                                                      | epsilon                                   | default                                 | ×608 — worth a quick check                                       |
| ok                                                                                                      | xi                                        | "zai"                                   | high risk — Kokoro may say "eks-eye"                             |
| "A-ta"                                                                                                  | eta                                       | "ay-ta"                                 | risk                                                             |
| ok                                                                                                      | tau                                       | "taw"                                   | risk                                                             |
| ok                                                                                                      | phi                                       | "fie"                                   | could be "fee"                                                   |
| ok                                                                                                      | psi                                       | "sigh"                                  | risk                                                             |
| ok                                                                                                      | rho / omega / mu / nu                     | default                                 |                                                                  |
| ok                                                                                                      | alpha/beta/gamma/delta/lambda/sigma/theta | default                                 |                                                                  |
| State the capital only if the distinction matters, such as "theta is a member of the set capital Theta" | capital Greek (Γ Δ Π Θ Φ Ψ Σ Ω)           | prefix "capital ", e.g. "capital gamma" | so Γ is distinguishable from γ by ear; accept or drop the prefix |

---

## 4. Clunky spots & editorial calls

| ok?                       | issue                                                   | options / recommendation                                                                                                                                                                                                                                                        |
|---------------------------|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ok                        | **`\glob` verbosity** (×341, nested in `\dist`)         | See §2. Recommend dropping the bracket in speech and stating the convention once. This single call makes the convergence chapters listenable.                                                                                                                                   |
| ok                        | double index `X_k^{(n)}` (k-th coordinate of n-th term) | proposed "the k-th coordinate of X-n". Accept, or prefer "X sub k super n"?                                                                                                                                                                                                     |
| do the truncation         | truncation `X^{n,b}` (Ch. I)                            | proposed "X super n, b". Accept, or "the truncation X-n-b"?                                                                                                                                                                                                                     |
| Yes, read the whole thing | Stochastic Convergences is ~2373 lines of dense proof   | Same question as the Introduction's Hölder/Riesz section: read **literally** throughout (consistent with your earlier choice), or abridge the longest proof chains? Recommend literal, for consistency — but it will be long (this section alone is likely 60–90 min of audio). |
| ok                        | `\liminf` vs `\lim`                                     | confirmed distinct; "lower limit" vs "limit". I will verify each against the source per the CLAUDE.md rule.                                                                                                                                                                     |

---

## Decisions I most need

1. **`\glob` / `[X]`** — drop the bracket in speech (recommended) or voice "global element" every time? (§2, §4)
2. **`\topic` headings** — inline at body speed (recommended) or padded headers? (§1)
3. **Greek respellings** — test/confirm xi, eta, tau, phi, psi (and the "capital" prefix). (§3)
4. **Literal vs abridged** for the long Stochastic-Convergence proofs. (§4)
5. **Double-index / truncation** spoken forms. (§4)

Once you mark these up — and confirm the `bm_lewis` voice on the re-rendered
Preface + Introduction — I'll transcribe the four sections chapter by chapter,
extend the manifest, and render the full paper (expect a multi-hour background
build).

---

## 5. Pronunciation respelling — round 2 (from listening to the full render)

Problems heard in the rendered audio and their fixes. These are applied across
**all** transcripts.

### Ordinals ("k-th", "r-th", …) — Kokoro spells them "kay-tee-aitch"

| spoken construct        | written as              | note                                                            |
|-------------------------|-------------------------|-----------------------------------------------------------------|
| k-th (root/coordinate/power) | **kayth**          | user-tested. e.g. "the kayth root", "the kayth coordinate"      |
| r-th (root/coordinate)  | **arth**                | user-tested. standalone `r-th` only                             |
| h-th root               | **root with index h**   | no tested phonetic for "h"; use the index phrasing              |
| n-th difference         | **difference of order n** | rephrase to avoid an untested ordinal                         |

### Compound / "weird" radical indices → "root with index …"

Fréchet's nested radicals with composite indices read badly as "two-arth", etc.
Use the **"root with index …"** phrasing (user's rule for `k/2`-style indices):

| original spoken             | written as                          |
|-----------------------------|-------------------------------------|
| the two-r-th root           | the root with index two r           |
| the four-r-th root          | the root with index four r          |
| the two-s-th root           | the root with index two s           |
| the four-r-minus-two-s-th root | the root with index four r minus two s |

(The simple `k`/`r` roots keep the tested phonetics **kayth** / **arth**.)

### The symbol "a" — Kokoro reads it as the article "a" ("uh")

The certain element `a` (as in `d(X,a)`) must be written **eigh** wherever `a`
is the *math symbol*, including subscripted forms (`a_1 → eigh-one`,
`a_k → eigh-k`, `a_r → eigh-r`). **Do not** touch the English article "a"
(e.g. "a random element" stays as-is) — this is a context-by-context edit, not a
blanket find/replace.
