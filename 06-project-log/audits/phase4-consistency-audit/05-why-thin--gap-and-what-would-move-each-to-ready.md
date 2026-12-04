# Why THIN / GAP, and what would move each to READY

| Chapter(s) | Rating driver (from counts) | Research that would move it (evidence to capture, not yet in appendix) |
|---|---|---|
| Prep 26, Crisis 21 (fission) | 0 STRONG; 100 % SPEC | Hutterite colony-branching procedure sources (beyond SR-08 demography); documented intentional-community split case studies; spacecraft/station segment-independence (safe-haven) procedures as the "prove independent LS" analog |
| Prep 27, Crisis 24 (reopen) | 0 STRONG; 64 % / 56 % SPEC | Published criteria for ending quarantine/isolation measures (WHO/CDC); Apollo-era quarantine release criteria (extends the ICBC 21 d item); Antarctic station season-opening procedures |
| Crisis 19 (new arrivals) | 54 % SPEC | Entry health-screening standards (IHR entry measures; migration health-assessment practice); Antarctic biosecurity / non-native species entry checklists; goods-decontamination standards |
| Crisis 0, 4, 25 (capped) | G1: ICS analog has no appendix source | Capture FEMA NIMS / ICS doctrine (first actions, personnel accountability, ICS position checklists) with verified URLs; that alone lifts all three to READY under the rule |
| Prep 18, Crisis 18 (animals) | 0 STRONG; E ≤ 4; G2 | Antarctic Treaty Madrid Protocol Annex II non-native species text; livestock welfare and zoonosis standards (WOAH / FAO) |
| Prep 5 (BOM), Prep 28 (master checklists) | 0 STRONG | Derived chapters: they move when their upstream chapters are READY. Prep 5 could also cite NASA-STD-3001 / ECLSS spares practice already in the NS family by tagging those rows |
| Prep 10 (waste/hygiene/pest/mold) | 0 STRONG; 40 % SPEC | WHO sanitation / water-safety guidance; mold and indoor-dampness guidance (WHO); ISS microbial monitoring sources |
| Prep 15 (labor credits), Crisis 7 (rationing/labor) | 43 % / 38 % SPEC | Kibbutz / Hutterite / time-bank labor-allocation studies; WFP/Sphere ration-management practice |
| Prep 4, Prep 9, Prep 19, Crisis 1, Crisis 6, Crisis 17, Crisis 23 | SPEC 29–42 % with STRONG present | More STRONG process sources lower the share. Part of the SPEC load is SPEC **by design** (remains-to-nutrient Prep 9; unknown pathogens Crisis 6; invented substances Prep 19 / Crisis 17), so research cannot remove it; tagging existing STRONG rows to these chapters is the cheaper step |
| III.2 worksheets, III.4 genetics protocols | Stubs / no section | Drafting-phase structure work, not research |

---

## 5. Gaps register (new IDs this audit)

| Gap | What is missing | Affects |
|---|---|---|
| G1 | ICS / NIMS / military first-actions source not in appendix | P0-12; Crisis 0, 4, 25 |
| G2 | Antarctic Madrid Protocol non-native species / animal rule not in appendix | P0-26; Prep 18; Crisis 18 |
| G3 | No source for the Pattern B/C switch point (13–29 unassigned) | Prep 24; Crisis 1 |
| G4 | ILO C138 article for the apprenticeship-at-14 floor not quoted | P0-21; Crisis 13.5 |

## 6. Update 2026-10-09 — after the THIN/GAP gap-fill ([`phase4-gapfill-thin-chapters.md`](../../research-log/phase4-gapfill-thin-chapters.md))

- **Rule unchanged.** One input change: the glob `research/phase*.md` now also picks up [`phase4-gapfill-thin-chapters.md`](../../research-log/phase4-gapfill-thin-chapters.md). Its section headings name the chapters. Its bibliography (§11) is skipped like the others. Re-run of `/tmp/audit/ready2.py`: 1,383 chapter attributions (was 1,262 unique / 1,499 attributions in §4; the script now prints attributions only).
- **Cap lifted:** the analog lines for Crisis 0, 4 and 25 no longer carry "gap G1". The old text is kept, struck through. The G2 text on P0-26 is also struck.

**Summary (struck = §4 values):**

| Volume | READY TO DRAFT | THIN | GAP |
|---|---|---|---|
| Prep (29) | ~~19~~ **22** | ~~8~~ **7** | ~~2~~ **0** |
| Crisis (27) | ~~15~~ **22** | ~~9~~ **5** | ~~3~~ **0** |
| **Total (56)** | ~~34~~ **44** | ~~17~~ **12** | ~~5~~ **0** |

**Chapters that changed, and those still THIN:**

| Ch | Rating | E (before→after) | STRONG/PARTIAL/SPEC (after) | Why still THIN / what moved it |
|---|---|---|---|---|
| Prep 10 | THIN → **READY** | 5→21 | 14/5/2 (9 %) | WHO sanitation (TH-20) + damp/mould (TH-21) |
| Prep 15 | THIN → **READY** | 7→18 | 4/11/3 (16 %) | TH-22, TH-09, TH-23/24 + existing rows |
| Prep 18 | THIN → **READY** | 4→18 | 9/7/2 (11 %) | Annex II (TH-04), WOAH (TH-05/06), FAO (TH-07) |
| Crisis 0 | THIN (capped) → **READY** | 5→13 | 9/3/1 (7 %) | NIMS/ICS (TH-01..03); cap lifted |
| Crisis 1 | THIN → **READY** | 12→23 | 10/9/4 (17 %) | G3 range + transfer-of-command (TH-01/02, TH-25, SR-08) |
| Crisis 4 | THIN (capped) → **READY** | 2→10 | 6/4/0 (0 %) | NIMS accountability; cap lifted |
| Crisis 7 | THIN → **READY** | 8→13 | 3/7/3 (23 %) | labour sources; just under the 25 % line |
| Crisis 18 | THIN → **READY** | 2→11 | 5/5/1 (9 %) | G2 sources |
| Crisis 19 | GAP → **READY** | 13→30 | 18/5/7 (23 %) | IHR Art 23/31/32 (WH-05), SCAR/COMNAP (TH-16), CEP (TH-17) |
| Crisis 25 | THIN (capped) → **READY** | 3→6 | 2/4/0 (0 %) | ICS forms; cap lifted. Usability under panic still unstudied |
| Prep 26 | GAP → **THIN** | 9→22 | 1/12/9 (40 %) | Hutterite procedure is self-description (PARTIAL); legacy SPEC rows (no engineered-habitat fission precedent) are SPEC by nature |
| Crisis 21 | GAP → **THIN** | 4→12 | 0/8/4 (33 %) | No STRONG source exists for executing a split; needs a documented, evaluated split (e.g. SDSU TH-12, blocked) |
| Prep 27 | GAP → **THIN** | 11→19 | 1/9/9 (47 %) | WHO 2× rule fits known agents only; unknown outside agents stay SPEC by design |
| Crisis 24 | GAP → **THIN** | 9→24 | 7/10/7 (29 %) | Same SPEC-by-design load (unknown environment); 4 points over the line |
| Prep 4, 9, 19 · Crisis 6, 17, 23 | THIN (unchanged) | — | SPEC 28–47 % | Not in this pass's list. SPEC by design (Prep 9 remains-to-nutrient; Crisis 6 unknown pathogens; Prep 19 / Crisis 17 invented substances); Crisis 23 veto is charter-local |
| Prep 5, Prep 28 | THIN (unchanged) | — | 0 STRONG | Derived chapters (BOM, master checklists); they move when existing STRONG rows are tagged to them |

**Gaps register status:**

| Gap | Status 2026-10-09 |
|---|---|
| G1 | **Closed.** TH-01..03 (NIMS 2017, IS-100.c, ICS Review Doc). NIMS gives no fixed step list, so P0-12 stays a user-locked order; P0-12a adds command at the outset and accountability. Official fema.gov host blocked (read from mirror); see worklist |
| G2 | **Closed.** TH-04 (Annex II Art 4 text) + TH-05..07; P0-26a |
| G3 | **Resolved to a best-supported range (PARTIAL), not settled.** C ≤≈15; 16–29 nested C with ≤≈6 units at the top table; B from ≈30 (TH-25, SR-08, TH-01); P0-8a |
| G4 | **Closed at summary level.** IL-02 quoted (training/apprenticeship from 14; light work 13–14); P0-21a. Verbatim Art 6 blocked → worklist |

- **Research Appendix III.5:** ~~525 / 504~~ **550 rows / 526 verified (95.6 %) / 24 not counted / 0 invented**. Still READY.
- **Conflict fixed:** Prep 10 "mold thresholds" → WHO dampness indicators; WHO sets no numeric mould threshold (TH-21).
- **Blocked sources:** [`research/browser-pass-worklist.tsv`](../../../04-decisions/open-gaps.md) (8 rows).

