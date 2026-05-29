# Synthesis review — Preface

Source: tex/Preface-content.tex
Reviewer: opus fidelity pass (mandated verification passes)

| Severity | FR line(s) | EN line(s) | Issue                                                                                                                                                                                  |
|----------|-----------|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LOW      | 12        | 30        | "valeur moyenne d'un \textit{nombre} aléatoire" rendered "expectation of a random \emph{number}". Defensible standard-term choice, but "mean value" would be more literal given the paper's topic (Fréchet means). Flagging for cross-section terminology consistency once other sections are populated. |
| LOW      | 7         | 24        | "quelle formidable extension" → "the remarkable expansion". Meaning preserved; "formidable/vast" nuance slightly softened. No action needed.                                            |

## Verification passes performed
- Pass 1 (linear): Done. Walked all 11 FR sentences against EN. FR L9 splits into EN L26-27; FR L12 splits into EN L30-31. All content accounted for. No omissions, additions, or meaning changes found.
- Pass 2 (terminology): Done. "Calcul des Probabilités" consistently → "probability theory" (L6/23, L7/24, L13/32). "valeur moyenne" → "expectation" (see LOW above). "éléments aléatoires" → "random elements" (L7/24). No other sections currently populate tex/en or tex/fr, so no cross-section conflict.
- Pass 3 (citation/footnote counts): FR: 0 \parencite, 0 \cite, 0 \footnote. EN: identical (0/0/0). Match. (Two \pageref pairs present in both; values out of scope.)
- Pass 4 (additions): Done. Every EN clause traces to FR. "one that we believe has a promising future" = "que nous croyons assuré d'un grand avenir". "which we hope others will build upon" = "et être suivi". No hallucinated substance.
- Pass 5 (omissions): Done. Every FR clause has an EN counterpart, including the em-dash parenthetical "tant du côté statistique et expérimental" (L6→L23), "rester élémentaire" (L13→L32), and "rappelées ici-même les quelques définitions" (L14→L33).

## Summary
- Pairs reviewed: 11 FR sentences across 4 paragraphs
- HIGH: 0, MED: 0, LOW: 2
- Notes: High-quality, faithful translation. No omissions, additions, or meaning changes. Sentence-splitting (FR long sentences → multiple EN sentences) is the main structural difference and preserves all content. Only two minor word-choice notes, neither meaning-affecting.
