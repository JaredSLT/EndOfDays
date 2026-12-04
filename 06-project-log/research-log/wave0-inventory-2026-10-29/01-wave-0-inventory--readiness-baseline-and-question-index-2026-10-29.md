# Wave 0 inventory — readiness baseline and question index (2026-10-29)

*Gap analysis and score recount only. No new sources. No key-rule changes. Not evidence for any decision: no `src` blocks, so `readiness.py` does not score this file.*

The approved research campaign is to close every open question in the handbook, in jot notes, under the precedent rule. Question IDs **Q1–Q167** are the catalogue for that campaign (session plan, 2026-10-29). This file is the Wave 0 baseline those IDs sit on.

## 1. Live readiness

Command: `python3 endofdays/06-project-log/tools/readiness.py endofdays`

Result, 2026-10-29: **50 READY TO DRAFT / 18 THIN / 0 GAP** of 68 chapters. Blocks scored: 2,006. Machine-readable copy: [readiness.json](../../tools/readiness.json).

Home had said **41 READY / 26 THIN / 1 GAP**, and one sentence on the same page said 38 of 68. Both were the 2026-10-09 snapshots (after P0-30 and P0-31). P0-32 emergency evidence is already inside the chapter `src` blocks and was never written back onto Home or the change log. Re-scoring moved nine chapters. Their header rows now cite this run. Every other chapter header still shows its 2026-10-09 audit counts; the script is the authority until those rows are refreshed.

| Chapter | Was (Home, 2026-10-09) | Now | Why it moved |
|---|---|---|---|
| Prep 4 | THIN | READY | E 23→100, spec 30%→17%, STRONG 2→20 |
| Prep 16 | THIN | READY | E 18→26, spec 28%→19% |
| Prep 24 | THIN | READY | E 63→72; a key rule now counts as outcome, so the old precedent-heavy cap cleared (spec 22%) |
| Crisis 0 | THIN | READY | E 15→44, spec 27%→18% |
| Crisis 1 | THIN | READY | E 32→45, spec 28%→22% |
| Crisis 9 | THIN | READY | E 70→82, spec 29%→24% |
| Crisis 22 | THIN | READY | E 23→79, spec 35%→15% |
| Crisis 23 | THIN | READY | E 11→13, spec 27%→23% |
| Crisis 30 | GAP | READY | E 11→105, STRONG 0→23, spec 55%→18% |

Crisis 30 is no longer the gap chapter. The questions under it (refuge hours, seal ageing, leak-hunt trials, unread primary reports) stay open. READY is the draft gate, not a claim that those numbers are measured.

## 2. The 18 chapters that are still THIN

Failure mode is from the script rules: GAP if E = 0 or speculative share > 50% (none are); READY needs E ≥ 3, STRONG ≥ 1, speculative share ≤ 25%, and tiebreak + precedent-only key rules under one third. Otherwise THIN.

| Chapter | E | STRONG / PARTIAL / SPECULATIVE | Spec | Key rules | What blocks READY |
|---|---|---|---|---|---|
| Prep 5 | 11 | 0 / 11 / 0 | 0% | outcome 1, uncited 4 | No STRONG item |
| Prep 18 | 39 | 6 / 30 / 3 | 8% | outcome 1, tiebreak 4, uncited 4 | Decision cap: tiebreaks are 4 of 9 key rules |
| Prep 19 | 50 | 18 / 19 / 13 | 26% | outcome 2, uncited 3 | Speculative share 26% |
| Prep 25 | 45 | 2 / 25 / 18 | 40% | outcome 3, uncited 4 | Speculative share 40% |
| Prep 26 | 22 | 1 / 12 / 9 | 41% | uncited 8 | Speculative share 41% |
| Prep 27 | 28 | 1 / 16 / 11 | 39% | outcome 4, uncited 5 | Speculative share 39% |
| Prep 28 | 26 | 0 / 24 / 2 | 8% | outcome 3, uncited 4 | No STRONG item |
| Prep 31 | 18 | 0 / 11 / 7 | 39% | outcome 4, tiebreak 1 | No STRONG item, and speculative share 39% |
| Prep 33 | 21 | 0 / 14 / 7 | 33% | outcome 3, tiebreak 2 | No STRONG item, and speculative share 33% |
| Prep 34 | 11 | 6 / 2 / 3 | 27% | outcome 3, tiebreak 2 | Speculative share 27%, and tiebreaks are 2 of 5 key rules |
| Crisis 6 | 110 | 26 / 47 / 37 | 34% | outcome 13, uncited 3 | Speculative share 34% |
| Crisis 7 | 39 | 3 / 25 / 11 | 28% | outcome 7, tiebreak 1, uncited 4 | Speculative share 28% |
| Crisis 17 | 12 | 3 / 4 / 5 | 42% | uncited 4 | Speculative share 42% |
| Crisis 18 | 8 | 3 / 4 / 1 | 12% | tiebreak 2, uncited 4 | Decision cap: tiebreaks are 2 of 6 key rules |
| Crisis 19 | 32 | 4 / 18 / 10 | 31% | outcome 4, tiebreak 1, uncited 4 | Speculative share 31% |
| Crisis 20 | 35 | 3 / 21 / 11 | 31% | outcome 2, uncited 4 | Speculative share 31% |
| Crisis 21 | 12 | 0 / 8 / 4 | 33% | uncited 5 | No STRONG item, and speculative share 33% |
| Crisis 27 | 15 | 2 / 9 / 4 | 27% | outcome 7, tiebreak 1 | Speculative share 27% |

Prep 20 is READY but 2 of 8 key rules are tiebreaks (25%). It is the nearest chapter to the decision cap.

## 3. Tiebreak collapse

[tiebreaks.md](../../../04-decisions/tiebreaks.md) header counts sum to about 594 lines. Parsed on 2026-10-29, excluding the register dump at the bottom and excluding the `↳ register` echo lines:

- 489 content bullets
- 168 of those carry a rule id in a table cell (for example `C30-1`, `B5-17a`)
- 78 distinct rule ids
- 49 of those ids appear under more than one chapter
- 341 clusters if each rule id is one decision and every id-less bullet is its own decision

341 is an upper bound. A default line and its jot line often say the same thing without sharing an id, so the true unique count is lower. Research answers a decision once and cites it everywhere it is copied. Chapters with no tiebreak bullet of their own: Prep 0, Prep 2, Prep 5, Prep 26, Crisis 11, Crisis 15, Crisis 16, Crisis 17, Crisis 20, Crisis 21, Crisis 23, Crisis 24, Crisis 26. Several of those are still THIN (Prep 5, Prep 26, Crisis 17, Crisis 20, Crisis 21). They are short of outcome evidence, not short of a number.

The register section of the same file lists 51 rows that carry the words MISSION TIEBREAK. Those rows are not a second question list. They point at decisions already inside the chapters.

