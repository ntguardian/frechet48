# Consolidated FR↔EN fidelity findings — all sections

Adjudicated by Opus (main thread) against source. Per-section logs: `Introduction*.md`, `TypicalPositions.md`, `StochasticConvergences.md`, `RandomFunctions.md`, `NoteAdditionnelle.md`, `Preface.md`. Reviewer methodology + agent comparison: `_calibration-comparison.md`.

Status legend: **FIX** = recommended edit, verified against source. **OPT** = optional/stylistic, meaning preserved.

## HIGH — substantive meaning errors (verified)

| ID | Section | FR→EN | Issue | Disposition |
|----|---------|-------|-------|-------------|
| H1 | Introduction | 398→417 | FR "position typique de $a$"; EN "of $X$". Fréchet's "de $a$" is a slip (parallel 394/413 uses $X$); EN silently corrected without the project-standard footnote. | **FIX**: FR 398 `$a$`→`$X$` + French footnote noting original; EN keeps $X$, add translated footnote. |
| H2 | TypicalPositions | 412→471 | EN reverses BOTH strictness comparisons. FR: new def is *stricter* than principal-value, *less strict* than classical (abs. conv.). EN: "strictly broader than...principal value" + "stricter than the classical" — both flipped. FR is mathematically correct. | **FIX**: EN→ "stricter than the definition...by its principal value, and less strict than the classical definition which requires absolute convergence." |

## MED — terminology (Option A: $p(e)$=distribution function, $F(x)$=cumulative distribution function)

| ID | Section | FR→EN | Issue | Disposition |
|----|---------|-------|-------|-------------|
| M1 | Introduction | 133/144/146 → 182/193/195 | "fonction de répartition" $F(x)$ rendered "distribution function"; and EN 193 renders $p(e)$ "probability function" (outlier). | **FIX**: $F(x)$ occurrences → "cumulative distribution function"; EN 193 $p(e)$ → "distribution function". |
| M2 | TypicalPositions | 125→186 | "fonction de répartition" $g(x)$ (a c.d.f.) → "distribution function". | **FIX**: → "cumulative distribution function". |
| M3 | StochasticConvergences | 1182→1317 | "fonctions de répartition $F(x),F_n(x)$" → "distribution functions"; section's other occ. (1231→1366) already correct. | **FIX**: → "cumulative distribution functions". |

## MED — omission (verified)

| ID | Section | FR→EN | Issue | Disposition |
|----|---------|-------|-------|-------------|
| M4 | TypicalPositions | 852–853 → 1132 | Second FR sentence dropped: "Ici encore on n'aura $\sigma(t)\equiv\sigma$ que lorsque $x(t)$ est lui-même constant." | **FIX**: add EN "Here again, $\sigma(t)\equiv\sigma$ only when $x(t)$ is itself constant." |

## Reference divergence (verified)

| ID | Section | FR→EN | Issue | Disposition |
|----|---------|-------|-------|-------------|
| R1 | TypicalPositions | 297→327 | FR `\pageref{sub:dispersion}` vs EN `\pageref{sub:metric_spaces}`. Existence of $\gamma_n^{(k)}$ relates to dispersion; FR correct. | **FIX**: EN → `\pageref{sub:dispersion}`. |

## LOW — clear additions / errors (recommend fixing)

| ID | Section | FR→EN | Issue | Disposition |
|----|---------|-------|-------|-------------|
| L1 | Introduction | 67→78 | "Cette expérience" → "This **historical** experience" (added). | **FIX**: drop "historical". |
| L2 | Introduction | 31→56 | "plus simple ou plus facile" → "simpler or easier **to study**" (added). | **FIX**: drop "to study". |
| L3 | Introduction | 28→53 | "il paraît **certain**" → "it **is** certain" (hedge dropped). | **FIX**: → "it appears certain". |
| L4 | Introduction | 113→160 | "segment" → "interval". Fréchet's term is "segment". | **FIX**: → "segment". |
| L5 | Introduction | 283 → 310/313/314 | EN repeats `\parencite{frechet44}` 4×; FR cites once. | **FIX**: keep 1 (310 opening), drop the other 3. |
| L6 | RandomFunctions | — → 294 | EN grammar typo "an segment". | **FIX**: → "a segment". |

## LOW — optional / leave (stylistic, meaning preserved)

| Section | FR→EN | Note |
|---------|-------|------|
| Introduction | 303→327 | "écritures" → "formulations" (slightly broader). |
| Introduction | 216→246 | "(!)" punctuation/emphasis reformat. |
| TypicalPositions | 1376→1404 | dropped parenthetical "(sans qu'il soit nécessaire que $R$ soit un nombre)" — already stated at 1366/1395. |
| StochasticConvergences | 137→169 | awkward calque "concerns naturally above all". |
| StochasticConvergences | 1370→1561 | "loi de distribution" → "probability law" (vs literal "distribution law"). |
| RandomFunctions | 22→35, 246→292, 249→295 | register/word-choice nuances. |
| NoteAdditionnelle | 207→215, 203→211, 35→75 | standard-term renderings, all defensible. |
| Preface | 12→30 | "valeur moyenne d'un nombre aléatoire" → "expectation" — candidate for a cross-section "valeur moyenne" consistency sweep. |
| Preface | 7→24 | "formidable extension" → "remarkable expansion" (softened). |

## Tally
- HIGH: 2 · MED: 4 (3 terminology + 1 omission) · Reference: 1 · LOW-fix: 6 · LOW-optional: ~11

## Resolution (applied 2026-05-29)

User approved "all 13 + stylistic" and the "valeur moyenne" consistency sweep. **Sweep result:** "valeur moyenne" → "mean value" in 13/14 spots; Preface "expectation" was the lone outlier → changed to "mean value" (canonical = "mean value", the literal, on-theme term).

**Applied (22 edits):** H1, H2, M1 (3 spots), M2, M3, M4, R1, L1–L6, and stylistics: Intro "formulations"→"expressions", Intro "(!)" reflow, TypPos restored "(without it being necessary that $R$ be a number)", StochConv calque reorder, Preface "remarkable"→"tremendous", Preface "expectation"→"mean value".

**Deliberately NOT changed (judgment — changing would not improve fidelity or would introduce a worse inconsistency):**
- StochConv 1370/1561 "loi de distribution" → "probability law": kept. Rendering as "distribution law" would introduce a one-off term inconsistent with the paper's uniform "probability law"; meaning is preserved.
- RandomFunctions 22/35 ("déterminations"→"values"), 246/292, 249/295: register/parataxis nuances, no fidelity loss; "values" is the intended modernization.
- NoteAdditionnelle 207/215 ("connected"), 203/211, 35/75 ("least upper bound"): correct standard-term renderings, not defects.

**Verification:** `latexmk -pdf` exit 0, no undefined/duplicate refs · `qc_check.py` all 5 checks = 0 · terminology parity exact (FR "fonction de répartition" 6× ↔ EN "cumulative distribution function" 6×; "probability function" 0×) · rendered pp. 9/13/24 confirm citation trims, the H1 footnote in both columns, and the R1 cross-reference now resolving to the correct page; H2 wording confirmed in PDF.
