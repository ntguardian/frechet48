# Synthesis review — Introduction

Source: tex/Introduction-content.tex
Reviewer: sonnet fidelity pass (mandated verification passes)

| Severity | FR line(s) | EN line(s) | Issue                                                                                                                                                                                                                                                                                                                                                              |
|----------|-----------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| HIGH     | 144        | 193        | Mistranslated term. FR: "la connaissance de sa fonction de répartition F(x) entraîne celle de sa **fonction de distribution** p(e)". EN renders the italicised "fonction de distribution" as "**probability function** p(e)". Every other occurrence in the section renders "fonction de distribution" as "distribution function". This introduces an inconsistent and incorrect term for p(e). |
| HIGH     | 398        | 417        | Wrong variable. FR: "on pourra aussi considérer d comme une position typique de **$a$**". EN: "d can also be considered a typical position of **$X$**". FR says d is a typical position of the varying certain element a (i.e., d is a good choice for a); EN says d characterises the random element X. These are materially different claims. Contrast FR 394 / EN 413 where c is correctly a "typical position of X".  |
| HIGH     | 283        | 310        | Spurious citation (addition). FR sentence 283 contains exactly one \parencite{frechet44} ("Dans un premier essai \parencite{frechet44}…espace abstrait vectoriel distancié"). EN line 310 appends a second \parencite{frechet44} at the end of the same sentence ("…metric abstract vector space \parencite{frechet44}.") with no FR counterpart.                |
| HIGH     | 286–287    | 313–314    | Two spurious citations (additions). FR 286 ("nous avons montré que…") and FR 287 ("Nous renverrons à ce sujet à notre Mémoire cité.") contain zero \parencite commands. EN 313 adds \parencite{frechet44} after "we have shown" and EN 314 adds \parencite{frechet44} after "our cited memoir". Net: FR chunk (lines 282–305) = 1 \parencite; EN chunk (lines 307–329) = 4 \parencite. |
| MED      | 67         | 78         | Addition. FR: "Cette expérience nous a conduit…" (This experience has led us…). EN: "This **historical** experience has led us…". The word "historical" has no FR counterpart and frames the argument slightly differently (historical lesson vs. just an analogical experience).                                                                                    |
| MED      | 113        | 160        | Terminological shift. FR: "quand e est un **segment**, à la longueur de ce segment" (when e is a segment, to the length of that segment). EN: "which reduces to the length of the segment when e is an **interval**". In Fréchet's usage "segment" is the technical term for a bounded closed interval; replacing it with "interval" loses the French geometric register. The same shift occurs at FR 450 / EN 483 ("un **segment** probable" → "a probable **interval**"). These are the same issue; counted once.    |
| LOW      | 31         | 56         | Minor addition. FR: "ce qui était plus simple ou plus facile" (what was simpler or easier). EN: "what was simpler or easier **to study**". "To study" is not in the FR and slightly over-specifies the thought; not meaning-altering but a small fidelity loss.                                                                                                        |

---

## Verification passes performed

- **Pass 1 (linear):** Complete. All 16 FR/EN chunk pairs were read in order, sentence by sentence. The file has 945 lines and covers 10 subsections plus one bilingual equation block. All pairs are structurally present; no entire FR sentence is missing from the EN and no entire EN sentence lacks a FR basis (apart from the citation additions flagged above).

- **Pass 2 (terminology, search-based):** Grepped the following terms across all FR and EN content:
  - *écart / deviation*: consistently rendered "écart" → "deviation" and "écart moyen" → "mean deviation", "écart quadratique moyen" → "mean square deviation" throughout. No collapse or inconsistency.
  - *distance / espace distancié / metric space*: FR "espace distancié" consistently rendered "metric space"; FR "distance" → "distance". No issues.
  - *dispersion*: consistently preserved.
  - *position typique / position équiprobable / position moyenne*: "position typique" → "typical position", "position équiprobable" → "equiprobable position", "position moyenne" → "mean position" — all consistent. **Exception**: the single instance at FR 398 where FR says "position typique de **$a$**" is wrongly rendered as "typical position of **$X$**" (HIGH finding above).
  - *loi de probabilité*: consistently "probability law". No issues.
  - *fonction de distribution / fonction de répartition*: "fonction de distribution" → "distribution function" in all occurrences **except** FR 144 / EN 193 where it is rendered "probability function" (HIGH finding above). "Fonction de répartition" → "distribution function" throughout (FR and EN use the same English term for both French terms; that is Fréchet's own equivalence, not a collapse, since FR 144 explicitly states they imply each other).
  - *probabilisable*: consistently "probabilizable". No issues.
  - *borné en moyenne d'ordre k*: consistently "bounded in mean of order k". No issues.
  - *segment / segment probable*: rendered as "interval" / "probable interval" in EN (MED finding above).

- **Pass 3 (citation/footnote counts, search-based):** Grepped all \parencite and \footnote occurrences.
  - **\parencite counts by chunk:**
    - "Détermination statistique" chunk: FR 1 (line 212) — EN 1 (line 241). Parity OK.
    - "Retour à la théorie" chunk: FR 1 (line 283) — EN 4 (lines 310×2, 313, 314). **Parity FAIL: 3 extra EN citations** (flagged as HIGH findings).
    - All other chunks: 0 in FR and 0 in EN. Parity OK.
  - **\footnote counts:** 10 FR footnotes (lines 24, 113, 133, 257, 343, 686, 741 [in FR chunk], and editorial typo notes). 10 EN footnotes at corresponding positions. All footnotes are translated or paraphrased; none dropped. Parity OK.

- **Pass 4 (additions):** Sentence-by-sentence search for EN content with no FR basis.
  - EN 56: "to study" — minor (LOW above).
  - EN 78: "historical" — notable (MED above).
  - EN 310: second \parencite{frechet44} — HIGH above.
  - EN 313, 314: \parencite{frechet44} each — HIGH above.
  - No other additions of substance detected. EN occasionally adds small connective words ("indeed", "thus") that are register-appropriate translations of implicit FR structure.

- **Pass 5 (omissions):** Sentence-by-sentence search for FR content missing from EN.
  - No complete FR sentence or clause was found to be omitted from the corresponding EN block. The FR sub-sentence "et constatant d'ailleurs comme plus haut" (line 62) is rendered "and noting, as above" (line 74) — present. All mathematical definitions (Sections "Espaces distanciés", "Dispersion", "Ordre", "Une inégalité utile") are fully present in EN.

---

## Summary

- Pairs reviewed: 17 (16 FR/EN chunk pairs + 1 bilingual equation block)
- HIGH: 4, MED: 2, LOW: 1
- Notes: Overall translation quality is high. The mathematical content of the long technical sections (Sections "Espaces distanciés" through "Une inégalité utile") is faithfully and accurately rendered. The three most important findings are: (1) the mistranslation "probability function" for "distribution function" at EN 193, which introduces an incorrect term for p(e) at a definition site; (2) the substitution of $X$ for $a$ at EN 417, which changes the mathematical claim about which object d characterises; and (3) the pattern of spurious \parencite{frechet44} citations added in the EN "Return to theory" section (3 extra citations with no FR basis), which inflates the citation record for that argument.
