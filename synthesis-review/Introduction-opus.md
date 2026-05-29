# Synthesis review — Introduction

Source: tex/Introduction-content.tex
Reviewer: opus fidelity pass

| Severity | FR line(s) | EN line(s) | Issue |
|----------|------------|------------|-------|
| MED      | 398        | 417        | FR: "on pourra aussi considérer $d$ comme une position typique de $a$"; EN: "$d$ can also be considered a typical position of $X$". The subject of the typical-position attribution differs ($a$ in FR vs $X$ in EN). $X$ is almost certainly the intended reading (the whole construction concerns a typical position of the random element $X$, and the parallel sentence at line 394/413 says "of $X$"), so the FR likely carries a Fréchet typo. But the EN silently "corrects" it without the project-standard French footnote, and as written the two prose lines assert different things. Flag for a deliberate decision (footnote in FR, or keep $a$). |

## Summary
- Pairs reviewed: 17
- HIGH: 0, MED: 1, LOW: 0
- Notes: Translation fidelity is very high. Sentence-by-sentence meaning is faithful throughout; all named numbers (1920, 1904, 1938, page 512, 120/100/12/25/9 coefficients/harmonics), proper names (Wiener, Banach, Grassmann, Sools, Lester, Rifaat, Simaïka, Morand, Labrouste, Duffieux, Duhamel, Ozil, Canac, F. Riesz, Pareto, Hölder), and prose-level mathematical claims (conditions, quantifiers, finite/infinite dispersion, "necessary"/"sufficient"-type statements, minimum/median typo footnote at 343/371, and the $W^{2r}$ exponent typo footnote at 686/843) match. Math-internal symbol parity (e.g. $\sigma_a^2$ vs $\E{\dist{X}{a}^2}$ at 402/421, which are equal by definition) is handled by other tooling and not flagged. The single MED item is a prose subject mismatch ($a$ vs $X$) that may reflect an un-footnoted correction of a probable original typo. |
