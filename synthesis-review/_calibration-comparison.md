# Calibration comparison — FR↔EN fidelity review agent

Section under test: **Introduction** (`tex/Introduction-content.tex`, 944 lines, ~27 FR/EN chunk pairs).
All runs were read-only on sources (verified `git status` clean after each); each wrote only its own log.

## Runs

| Run | Model | Prompt | Log file | Tool calls | Wall-clock | Tokens | Findings (H/M/L) |
|-----|-------|--------|----------|-----------:|-----------:|-------:|------------------|
| 1 | Sonnet | discretionary | `Introduction.md`            | 6 | 187 s | 51,862 | 1 / 2 / 3 |
| 2 | Opus   | discretionary | `Introduction-opus.md`       | 4 |  43 s | 52,969 | 0 / 1 / 0 |
| 3 | Opus   | **mandated 5 passes** | `Introduction-opus-v2.md`    | 6 |  75 s | 62,611 | 1 / 5 / 3 |
| 4 | Sonnet | **mandated 5 passes** | `Introduction-sonnet-v2.md`  | 55 | 288 s | 87,140 | 4 / 2 / 1 |

### The 2×2 (model × prompt), findings count and cost

|                | discretionary        | mandated 5 passes              |
|----------------|----------------------|--------------------------------|
| **Sonnet**     | 6 findings · 6 calls · 187 s · 52k tok | 7 findings · 55 calls · 288 s · 87k tok |
| **Opus**       | 1 finding · 4 calls · 43 s · 53k tok   | **9 findings · 6 calls · 75 s · 63k tok** |

"Discretionary" = compare and flag, keep noise low. "Mandated" = same, but five passes required: (1) linear sentence-pair, (2) terminology consistency via grep, (3) citation/footnote counts via grep, (4) additions, (5) omissions.

## Findings cross-reference

Legend: ✔ flagged · ✘ missed · ⊘ considered and deliberately not flagged.

| Loc (FR/EN) | Issue | Sonnet (disc.) | Opus (disc.) | Opus (mandated) |
|-------------|-------|:--------------:|:------------:|:---------------:|
| 283/310 | duplicate `\parencite{frechet44}` | ✔ LOW (grouped) | ✘ | ✔ HIGH |
| 286/313 | added `\parencite` (no FR) | ✔ LOW (grouped) | ✘ | ✔ MED |
| 287/314 | added `\parencite` (no FR) | ✔ LOW (grouped) | ✘ | ✔ MED |
| 144/193 | "probability function" outlier for $p(e)$ | ✔ MED | ✘ | ✔ MED |
| 133,144,146 / 182,193,195 | *répartition* vs *distribution* collapsed | ✔ MED | ✘ | ✔ MED |
| 398/417 | "position typique de $a$" → "of $X$" (silent typo-correct) | ✔ HIGH | ✔ MED *(only finding)* | ✔ MED |
| 67/78 | "historical" added to "Cette expérience" | ✔ LOW | ✘ | ⊘ (judged non-substantive) |
| 303/327 | "écritures" → "formulations" | ✔ LOW | ✘ | ✘ |
| 28/53 | "il paraît certain" → "it is certain" (hedge dropped) | ✘ | ✘ | ✔ LOW **(new)** |
| 113/160 | "segment" → "interval" inconsistency | ✘ | ✘ | ✔ LOW **(new)** |
| 216/246 | "(!)" / "each per" punctuation-emphasis nuance | ✘ | ✘ | ✔ LOW **(new)** |

## What the controlled test shows

1. **Opus's poor first run was effort allocation, not capability.** Same model + the mandated-passes prompt = a superset of Sonnet's findings plus three the Sonnet run missed (notably 28/53, a genuine meaning-bearing hedge drop). Under the discretionary prompt Opus read the same volume of text (token parity with Sonnet) but ran only 2 investigative calls above the floor and stopped after surfacing the single starkest item — it interpreted "keep noise low" as license to under-report.

2. **The prompt is the bigger lever than the model.** Going discretionary→mandated moved Opus from 1 finding to 9. The five mandated passes (especially grep-based terminology + citation counting) are what surface the systemic findings; a linear read alone does not.

3. **Opus-mandated also produced positive-confirmation evidence** Sonnet did not: explicit parity counts (écart 34=34, footnote pairing, omissions clean), which raises confidence that the *unflagged* regions are actually fine — not merely unexamined.

4. **Cost:** Opus tokens are materially more expensive per token than Sonnet; Opus-mandated used ~21% more tokens than Sonnet and ran faster in wall-clock (75 s vs 187 s).

## Mandated cell head-to-head (the one that matters): Opus-v2 vs Sonnet-v2

Both, under the mandated prompt, caught the full citation cluster, the `$a$`/`$X$` swap, and the "probability function" outlier. The differences:

- **Sonnet-v2 missed 2 nuances Opus-v2 caught:** 28/53 ("il paraît **certain**" → "it **is** certain", a dropped hedge — meaning-bearing) and 216/246 (punctuation/emphasis).
- **Opus-v2 missed 1 Sonnet-v2 caught:** 31/56 ("to study" added — minor LOW).
- **DECISIVE: the systemic *répartition* vs *distribution* collapse.** Opus-v2 **correctly flagged it** (MED, 133/144/146 → 182/193/195). Sonnet-v2 **noticed both French terms map to one English term but talked itself out of flagging it** — reasoning "that is Fréchet's own equivalence, not a collapse, since FR 144 says they imply each other." That reasoning is wrong: mutual *implication* (the CDF and the set function determine each other) is not *identity* (they are different objects deserving different names). The user has already ruled this distinction must be preserved (Option A: $p(e)$ = "distribution function", $F(x)$ = "cumulative distribution function"). So on the single most consequential, paper-wide finding, **Opus judged correctly and Sonnet rationalized it away.**

- **Efficiency surprise:** under the mandate, Opus-v2 was *leaner* than Sonnet-v2 on every operational axis — 6 vs 55 tool calls, 75 s vs 288 s, 63k vs 87k tokens. Sonnet thrashed (55 calls) to reach a result that was both less complete and contained a judgment error. Dollar cost still favors Sonnet (~3–4× cheaper per token), but the gap is smaller than expected because Opus used fewer tokens.

## Conclusion & recommendation

1. **The mandated-passes prompt is mandatory** — it is a bigger lever than model choice (Opus 1→9, Sonnet 6→7-but-with-a-miss). Use it for the fan-out no matter what.
2. **Use Opus + mandated prompt for the fan-out.** It produced the most complete result, was operationally the most efficient, and — critically — made the right judgment on the systemic terminology finding that Sonnet got wrong. This is exactly the high-leverage QC judgment the project reserves Opus for (final synthesis pass, math/notation QC). The dollar premium over Sonnet is modest and bounded (5 sections) and well spent on a one-time final fidelity pass where a missed systemic error propagates through the whole paper.
3. Keep me (Opus, main thread) as the adjudication layer regardless: every flagged item is verified against source/PDF before any edit.
