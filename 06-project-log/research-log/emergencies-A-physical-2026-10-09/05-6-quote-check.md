# 6. Quote check

- Method: `qcheck.py` (outside the wiki, `/workspace/ea-draft/`) pulls every double-quoted string of ≥ 12 characters from the four section files, maps each EA-ID (and LG-09) on the same line to its cached source file(s), and checks the quote after normalising Unicode, curly quotes, dashes, ligatures, hyphenated line breaks, whitespace and case; strings split by "..." are checked segment by segment; the SpaceOps page footer is stripped from EA-06.
- Result (final run, 2026-10-09): **221 of 221 quoted source strings found in their cited source; 0 failures** (breach 74, fire 51, toxic-atmos 70, water-thermal-power 26). Quoted strings in this index file are source titles, the user ask, or phrases from other wiki tracks, not source quotes. Fixes made during checking: two EA-06 paraphrases that had been put in quotation marks were replaced by the verbatim text (unpower → extinguish → module powerdown; post-fire canisters are LiOH + ATCO, not charcoal); EA-43 and EA-05 quotes extended to the exact wording; quotes spanning page footers (EA-06, EA-46) verified with the footer stripped or marked "...".
- Russian quotes (EA-15) checked verbatim in Russian; English renderings are marked "our translation" and are not quotes.
- Line numbers in `<!-- src: ... Lnn -->` markers set by script after the final edit.
- Not checked by script: numbers stated without quotation marks (e.g., NFPA percentages, FSRI temperatures) — these were read from the cached sources during research; the parent may spot-check EA-10, EA-11, EA-12, EA-13.

## 7. Gaps and blocked sources

- **Gaps (no outcome evidence obtained):**
  - Refrigerant leaks (HFC/HFO) — exposure outcomes and leak data; CDC/NIOSH and NCBI Bookshelf HFC-134a pages blocked → refrigerant card is SPECULATIVE.
  - H2S / CH4 exposure timelines from waste systems — no new source this track (Crisis 3 waste tree stands).
  - Electric shock in wet conditions / residual-current device outcomes — precedent only.
  - Leak-response outcome trials (any trial comparing leak-hunt methods) — none found; ISS practice is repeated but uncontrolled.
  - Seal / gasket / sealant ageing rates for long sealed missions (links Prep 33 gap).
  - Fallout-shelter thermal/CO2 occupancy tests (1960s US shelter trials) — not retrieved; would strengthen refuge sizing (C30-B2).
  - Structural early-warning outcomes beyond Sampoong.
  - Drill-frequency evidence specific to sealed habitats (frequencies here are tiebreaks).
- **Blocked to the fetch tools (report; not routed around):** CDC MMWR pages by curl (two used via WebFetch), CDC NIOSH HHE ice-rink CO PDF, CDC stacks CFC-113, NAVSEA USS Miami report PDF, BMJ Darby PDF (abstract used), NCBI Bookshelf (HFC-134a; WHO radon handbook), Europe PMC (Sandy ICU evacuation), Reuters (401), CBS (406), NFPA sprinkler page (script shell / timeout; PDF mirror used), ADS (405), OSTI hydrogen report (429), memoryofantarctica.com (no response), emcrit.org hypothermia PDF (no response; umem copy used).

## 8. Notes for the parent

- **Crisis 30 out of GAP** (readiness.py run on a temp copy of the wiki, not on the wiki): today GAP (E 11, S/P/X 0/5/6, 55% speculative). With these five files added: **THIN** (E 101, S/P/X 23/59/19, 19% speculative); still capped because 3 of 5 key rules are tiebreaks. With EA added to OUTID/OUTRX **and** key rules C30-1 and C30-2 rewritten to cite EA-06 / EA-20, EA-23, EA-26: **READY TO DRAFT** (simulated). Other chapters in this track stay READY; Prep 4 moves THIN → READY; Prep 33 stays THIN (no STRONG item). The breach file's STRONG items: (choked-flow physics validated on EA-20; EA-06 TRes / safe-haven / never-close-a-hatch doctrine; repeated ISS hatch-closure leak hunts EA-20/22/23). Rules C30-1..4 gain evidence (EA-06, EA-20, EA-22/23, EA-26/27, LG-09) and can lose their tiebreak status. New tiebreak rules are kept few (C30-B2, C30-C5 duration, C30-C6, C30-D4, drill frequency).
- **readiness.py**: its outcome-ID regex does not include **EA-**; add EA to OUTID/OUTRX as was done for LP/LW/LA/LX, or EA-cited items will not count.
- **research-log/_index.md**: add rows for the five EA files (not edited by this track).
- **ID merges with other tracks**: EA-01 ↔ EC-14; EA-06 ↔ EC-24; EA-12 ↔ EC-37/38; EA-51 ↔ EC-12 / LA-27; EA-45 = EB2-68. Choose one ID each before merging into the bibliography.
- **Scoring scale**: Track A uses L × C × T (1–5); Track B uses 1–3 × 1.5 multiplier; Track C uses a reserve-time order. Results agree on the top tier; pick one presentation.
- **Tiebreaks to log**: listed in §4 last row.
