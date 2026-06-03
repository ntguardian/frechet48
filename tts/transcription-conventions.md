# TTS transcription conventions — Preface + Introduction

This is the **checkpoint 1c review document**. It proposes how recurring math
constructs and clunky spots should be spoken before I write the transcripts.
Nothing downstream (transcripts, audio) is produced until you sign off here.

**How to review:** the first column of each table is yours. Mark each row
`ok` to accept, or write your replacement / note. Leave blank = undecided.
You don't need to touch rows you're happy with; focus on the flagged ones.

Scope scanned: `tex/Preface-content.tex` (no math) and
`tex/Introduction-content.tex` (944 lines; 12 subsections, math-light in the
first half, very dense in the last three subsections).

---

## 1. File naming & manifest scheme (approve before transcripts)

You raised the "no massive rename later" concern. The scheme below **decouples
reading order from filenames** so that adding Chapters I–III later only
*appends* files and manifest lines — nothing ever gets renamed.

- Transcript files live in `tts/transcripts/`, named by **stable content
  identity**, never by a sequence number:
  `<section>.<subsection-slug>.<kind>.txt`
  - `kind` is `head` (a title/heading) or `body` (spoken prose).
  - examples: `preface.head.txt`, `preface.body.txt`,
    `intro.head.txt`, `intro.new-random-elements.head.txt`,
    `intro.new-random-elements.body.txt`, … later `ch1.head.txt`, etc.
- Reading order lives **only** in `tts/manifest.txt` — one transcript filename
  per line, in order, `#` for comments. The generator script reads it top to
  bottom. Insert a section later = insert a line; no renames.
- The script infers speed/silence from the `.head.`/`.body.` token in the name:
  `head` → 0.7 speed + 1 s of silence after it; `body` → 0.8 speed.

| ok?                   | decision                                     |
|-----------------------|----------------------------------------------|
| Replace `.`` with `-` | Use stable-name + manifest scheme above      |
|                       | `.head.`/`.body.` infix marks header vs body |

---

## 2. Recurring notation → spoken form

These appear many times across the Introduction. Settling them once drives the
whole transcript.

| ok?                                                    | construct (how it renders)               | example                                 | proposed spoken form                                                                                                                    | note                                                                                  |
|--------------------------------------------------------|------------------------------------------|-----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| ok                                                     | subscripted list `X_1,…,X_n`             | `e_1, e_2, \dots, e_n`                  | "e-one, e-two, and so on, up to e-n"                                                                                                    | hyphen style validated in the first experiment                                        |
| ok                                                     | `\dist{a}{b}`  (renders `(a,b)`)         | `\dist{X}{a}`                           | **context-dependent:** "the deviation between X and a" *before* §Metric spaces; "the distance from X to a" *from* §Metric spaces onward | Fréchet's word is *écart* (deviation) until distance is defined                       |
| ok                                                     | `\E{Z}`                                  | `\E{\dist{X}{a}}`                       | "the mean value of [Z]"                                                                                                                 | could also be "expected value"; recommend "mean value" (matches his *valeur moyenne*) |
| `\frfont{E}` is also often a space, in how it's used   | `\frfont{E}`, `\frfont{D}`, `\frfont{L}` | `\frfont{D}`                            | "the set E" / "the space D" / "the family L"                                                                                            | speak the letter plainly                                                              |
| ok                                                     | `\eqipos{X}`                             | —                                       | "the equiprobable position of X"                                                                                                        | always full phrase, even on repeat                                                    |
| ok                                                     | `\typpos{X}`                             | —                                       | "the mean position of X"                                                                                                                | his *position moyenne*                                                                |
| ok                                                     | exponent `^2`                            | `\dist{X}{a}^2`                         | "the distance from X to a, squared"                                                                                                     |                                                                                       |
| ok                                                     | exponent `^k`                            | `\dist{X}{a}^k`                         | "the distance from X to a, to the power k"                                                                                              |                                                                                       |
| ok                                                     | `\sqrt{...}`                             | `\sqrt{\E{(X-a)^2}}`                    | "the square root of [...]"                                                                                                              |                                                                                       |
| ok                                                     | `\sqrt[k]{...}`                          | `\sqrt[k]{\E{\dist{X}{a}^k}}`           | "the k-th root of [...]"                                                                                                                |                                                                                       |
| "[...], all to the power of 1-1/k"                     | `\sqrt[\frac{k}{k-1}]{...}`              | —                                       | "the k-over-k-minus-one-th root of [...]"                                                                                               | **clunky** — see §3                                                                   |
| ok                                                     | `\frac{a}{b}`                            | `\frac{k}{k-1}`                         | "a over b"                                                                                                                              |                                                                                       |
| Revised, now okay; applies to "\dee x", "\dee t"       | `\dee x` in an integral                  | `\int_{-\infty}^{+\infty} x\,\dee x`    | "the integral, from minus infinity to plus infinity, of x, with respect to x"                                                           |                                                                                       |
| Revised, now okay; applies to "\dee F(x)", "\dee g(x)" | `\dee F(x)` in an integral               | `\int_{-\infty}^{+\infty} x\,\dee F(x)` | "the integral, from minus infinity to plus infinity, of x, with respect to the measure F"                                               |                                                                                       |
| ok                                                     | `\smult`  (·)                            | —                                       | "times"                                                                                                                                 |                                                                                       |
| ok                                                     | `\binomf{2r}{s}`                         | —                                       | "2r choose s"                                                                                                                           |                                                                                       |
| ok                                                     | union `e_1 \cup \cdots \cup e_n`         | —                                       | "the union of e-one through e-n"                                                                                                        |                                                                                       |
| ok                                                     | chained bound `0 \le p(e) \le 1`         | —                                       | "p of e lies between zero and one"                                                                                                      |                                                                                       |
| ok                                                     | `\Prob{X<x}`                             | `F(x) = \Prob{X<x}`                     | "F of x equals the probability that X is less than x"                                                                                   |                                                                                       |
| ok                                                     | Greek `ρ ω μ ν σ α β λ`                  | —                                       | "rho, omega, mu, nu, sigma, alpha, beta, lambda"                                                                                        | spelled out                                                                           |
| ok                                                     | run-in conditions `\rcond` (I., II.)     | —                                       | "First:" / "Second:"                                                                                                                    |                                                                                       |

---

## 3. Clunky spots & editorial decisions (need your call)

| ok?                             | issue                                                                | options / recommendation                                                                                                                                                                                                                                                                                                                                      |
|---------------------------------|----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| (a)                             | **§"A useful inequality" (eqns 6–14, 9bis): the Hölder/Riesz proof** | A literal reading is a ~5-minute torrent of nested k-th roots and exponents — near-unintelligible by ear. Options: (a) read it literally and faithfully; (b) **[recommend]** an *audio abridgement* — state each numbered inequality in words, then say the derivation is carried out as in the text, skipping the algebra; (c) skip the subsection entirely. |
| See table 2                     | `\sqrt[\frac{k}{k-1}]{...}` repeated                                 | Even abridged it's awkward. If we keep proofs (option a/b above), say "the k-over-k-minus-one-th root of …" consistently. Accept, or propose better.                                                                                                                                                                                                          |
| (b)                             | **Equation/inequality numbers** `(1)…(14)`                           | (a) voice them ("inequality seven") so back-references make sense; (b) **[recommend]** suppress numbers, and rephrase cross-refs as "the triangular inequality", "the inequality above", "the inequality we just proved".                                                                                                                                     |
| Drop all                        | **Footnotes**                                                        | No natural spot in audio. (a) inline them ("Fréchet notes in a footnote that…"); (b) **[recommend]** drop the FR-typo-correction footnotes (they're about the original scan, irrelevant to a listener) and inline only substantive ones (Pareto's law; the uppercase/lowercase typographic convention).                                                       |
| ok                              | Display equation tags on the equations themselves                    | Not voiced (they're visual labels). Confirm.                                                                                                                                                                                                                                                                                                                  |
| Say "The 1944 paper by Fréchet" | Citations `\parencite{...}` (e.g. "(Fréchet 1944)")                  | Speak as "(in an earlier paper)" / "(see the bibliography)" rather than a year-key. Recommend the former.                                                                                                                                                                                                                                                     |

---

## 4. Proper-name pronunciation

Kokoro mangles uncommon / non-English names. To fix a name we respell it
phonetically **in the transcript only** (the on-screen text is unaffected).
Question for you: respell the tricky ones (proposed below), or accept Kokoro's
default? The §Statistical-determination subsection is dense with these.

Note from Curtis: The TTS engine does NOT like capitalized words, so it will
pronounce "RAY" like "R A Y". Respect the capitalization I use below in the "ok"
column; I tested it and it works.

| ok?            | name (as written)                           | proposed respelling for TTS | note               |
|----------------|---------------------------------------------|-----------------------------|--------------------|
| "fresh-A"      | Fréchet                                     | "Fresh-AY"                  | appears constantly |
| "powankaray"   | Poincaré                                    | "Pwan-ka-RAY"               |                    |
| "hulder"       | Hölder                                      | "HUL-der"                   |                    |
| "rees"         | Riesz                                       | "REES"                      |                    |
| "weener"       | Wiener                                      | "VEE-ner"                   |                    |
| "bahnak"       | Banach                                      | "BAH-nakh"                  |                    |
| "grahss-man"   | Grassmann                                   | "GRAHSS-mahn"               |                    |
| "see-ma-ee-ka" | Simaïka                                     | "See-ma-EE-ka"              |                    |
| "doo-fee-uh"   | Duffieux                                    | "Doo-fee-UH"                |                    |
| "oh-zeel"      | Ozil                                        | "Oh-ZEEL"                   |                    |
| "ka-nak"       | Canac                                       | "Ka-NAK"                    |                    |
| "doo-a-mel"    | Duhamel                                     | "Doo-a-MEL"                 |                    |
| "ree-faht"     | Rifaat                                      | "Ree-FAHT"                  |                    |
| "la-broost"    | Labrouste                                   | "La-BROOST"                 |                    |
| "la-plahss"    | Laplace                                     | "La-PLAHSS"                 |                    |
| "svarts"       | Schwarz                                     | "SHVARTS"                   |                    |
| "pa-ray-toh"   | Pareto                                      | "Pa-RAY-toh"                |                    |
| ok             | (Sools, Lester, Morand, Fourier, Grassmann) | accept default?             | mostly OK as-is    |

---

## Summary of the decisions I most need from you

1. **The dense proof in "A useful inequality"** — literal / abridged / skip? (§3, first row) This is the single biggest one.
2. **Equation numbers** — voice or suppress? (§3)
3. **Footnotes** — inline or drop? (§3)
4. **Name respelling** — respell tricky names or accept Kokoro defaults? (§4)
5. **File-naming + manifest scheme** — approve? (§1)

Once you mark these up, I'll write the transcripts (split to subsection level,
headers as their own files), the manifest, and the generator script, then
produce the assembled audio for Preface + Introduction.
