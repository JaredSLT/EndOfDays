# 2. Readiness

Command: `python3 endofdays/06-project-log/tools/readiness.py endofdays`

Re-run after the logs were on disk, and again after the rule-change copies below. Both runs: **55 READY TO DRAFT / 13 THIN / 0 GAP** of 68. Blocks after the copies: 2,154. Duplicate bullets did not raise the evidence counts.

Wave 0 baseline was **50 READY / 18 THIN / 0 GAP**. Five chapters moved THIN to READY. None moved the other way. None are GAP.

| Chapter | Was | Now | This run |
|---|---|---|---|
| Prep 19 | THIN (spec 26%) | READY TO DRAFT | E 52, S/P/X 18/21/13, spec 25%; key rules outcome 2, uncited 3 |
| Prep 28 | THIN (no STRONG) | READY TO DRAFT | E 27, S/P/X 1/24/2, spec 7%; key rules outcome 3, uncited 4 |
| Prep 31 | THIN (no STRONG, spec 39%) | READY TO DRAFT | E 28, S/P/X 1/20/7, spec 25%; key rules outcome 4, tiebreak 1 |
| Crisis 7 | THIN (spec 28%) | READY TO DRAFT | E 44, S/P/X 3/30/11, spec 25%; key rules outcome 7, tiebreak 1, uncited 4 |
| Crisis 19 | THIN (spec 31%) | READY TO DRAFT | E 44, S/P/X 7/27/10, spec 23%; key rules outcome 4, tiebreak 1, uncited 4 |

Still THIN: Prep 5, Prep 18, Prep 25, Prep 26, Prep 27, Prep 33, Prep 34, Crisis 6, Crisis 17, Crisis 18, Crisis 20, Crisis 21, Crisis 27.

## 3. Quote spot-check

Eight quotes were re-opened at the URL written next to them. Failures were not edited in the wave logs.

| # | Quote (short) | URL | Result |
|---|---|---|---|
| 1 | "IDLH 1200 ppm"; NIOSH REL TWA 35 ppm, C 200 ppm (PH-02) | https://www.cdc.gov/niosh/npg/npgd0105.html | Pass. The page shows IDLH 1200 ppm and NIOSH REL TWA 35 ppm (40 mg/m3) C 200 ppm (229 mg/m3). |
| 2 | Manual extinguishers suppressed the oil fires; hood dry chemical failed in all experiments (DY-04) | https://www.nist.gov/publications/investigation-residential-cooking-fire-suppression-technologies | Pass. Both sentences are in the abstract on that page. |
| 3 | Full-time employed people averaged 8.4 hours on weekdays they worked; 80 percent did household activities (DY-03) | https://www.bls.gov/news.release/archives/atus_06262025.htm | Pass. Both sentences are in the 26 June 2025 release. |
| 4 | "once a colony reaches about 30 families or around 150 people"; Lehrerleut even split and lot (SG-02) | https://hutterites.org/day-to-day/structure/daughter-colony/ | Pass. Those sentences are on the page. |
| 5 | "we find substantial long-term effects of Huguenot settlement on the productivity of textile manufactories." (NR-27) | https://www.aeaweb.org/articles?id=10.1257/aer.104.1.84 | Pass. The sentence is in the abstract on that page. |
| 6 | The ratchet "will not be used in space" and "will be returned to the ground for analysis" (PW-18) | https://www.nasa.gov/missions/station/space-station-3-d-printer-builds-ratchet-wrench-to-complete-first-phase-of-operations/ | Pass. The page says "This wrench will not be used in space" and "This ratchet wrench will be returned to the ground for analysis and testing". |
| 7 | 89 completed responses; 94% use fixity; practices vary widely; a quarter never encountered fixity errors (DY-07) | https://www.ndsa.org/2026/04/30/2025-ndsa-fixity-survey-report-published.html | Pass. Those sentences are on the page. |
| 8 | Electronic monitoring decreases job satisfaction, r = −.10, and does not raise performance (EB-21) | https://osf.io/r6nhe | Fail. The URL returned an empty OSF shell. The quoted sentences were not on the page this close-out opened. The wave 5a log was not edited. |

Spot-check: **7 pass / 1 fail**.

## 4. Rule-change blocks copied

Fourteen lines say `RULE CHANGE candidate`. Fifteen `src` blocks that hold those findings, and whose `applies` list names a chapter, were copied into that chapter's Research jot notes. The same bullet text was not already in the chapter. That is under the cap of 40.

Copied: wave2 L91 (Prep 8); L163, L167, L171, L191, L195 (Prep 30); wave3a L9 (Prep 7, Crisis 2); wave4 L7 (Prep 12, Prep 32); wave4 L214 (Crisis 6); wave5a L198 (Prep 16, Crisis 8); L232 and L251 (Prep 16, Crisis 9); L296 (Prep 16, Crisis 14); wave5b L75 (Prep 11, Prep 14); L196 (Prep 7, Prep 19).

Not copied, scored from the log via src markers: the wave 3b blocks at L1 (Prep 6, includes the PW-06 cable-smoke candidate), L2 (Prep 33, Crisis 30), L3 (Prep 31), L4 (Prep 4, Prep 22, includes the drill-interval candidate), and L5 (Crisis 29). Those blocks mix many questions. Copying them would have pasted bullets that are not rule-change candidates. Every other `src` block in the eight logs was also left in the log and is scored from there.

Wave 6's rule-change scan says no sourced outcome reverses a settled default. No wave 6 block was copied. Remains-to-nutrient stays non-default. No safe partial-g number was copied or written.

## 5. Other updates

- [open-gaps.md](../../../04-decisions/open-gaps.md) §11 points at the eight logs and repeats the wave 1 recovered versus still-failed split. Sections 1–10 were not deleted.
- [uncertainty-register.md](../../../04-decisions/uncertainty-register.md) gained a 2026-10-29 note only for bounds a wave log sourced. Items 1, 2, 5, and 6 were not deleted. No safe partial-g number is stated.
- [Home.md](../../../Home.md) status line is now 55 / 13 / 0. Home lines and readiness headers changed only for Prep 19, Prep 28, Prep 31, Crisis 7, and Crisis 19.
- One row was added to the 2026-10-09 table in [change-log.md](../../change-log.md).

WAVE_STATUS: DONE
