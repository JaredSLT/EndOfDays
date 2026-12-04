# 10.2 New chapters

| Chapter | E | S/P/X | Spec share | Key rules (outcome / weak) | Rating | Note |
|---|---|---|---|---|---|---|
| Prep 29 Plant health | 18 | 5/11/2 | 11 % | 8 (7 / 1) | READY | — |
| Prep 30 Nutrient balance | 11 | 3/6/2 | 18 % | 5 (5 / 0) | READY | small-base flag (E<12) |
| Prep 31 Manufacturing | 9 | 0/5/4 | 44 % | 4 (3 / 1) | THIN | no STRONG source; 4 tiebreaks |
| Prep 32 Medicines | 10 | 2/7/1 | 10 % | 5 (4 / 1) | READY | small-base flag |
| Prep 33 Structure ageing | 6 | 0/4/2 | 33 % | 4 (2 / 2) | THIN | seal/corrosion data not researched |
| Prep 34 Age structure | 6 | 2/2/2 | 33 % | 3 (1 / 2) | THIN | founder-age outcome data none |
| Crisis 27 Crop outbreak | 10 | 2/7/1 | 10 % | 5 (4 / 1) | READY | small-base flag |
| Crisis 28 Obstetric emergency | 9 | 4/4/1 | 11 % | 4 (4 / 0) | READY | small-base flag |
| Crisis 29 Power degradation | 6 | 2/2/2 | 33 % | 4 (2 / 2) | THIN | load order is tiebreak |
| Crisis 30 Structural leak | 5 | 0/2/3 | 60 % | 4 (1 / 3) | **GAP** | response steps all tiebreak |
| Crisis 31 Medicine stock-out | 6 | 2/2/2 | 33 % | 3 (2 / 1) | THIN | — |

### 10.3 Changes in existing chapters

| Chapter | §9 | §10 | Why |
|---|---|---|---|
| Prep 17 | READY | **THIN** | spec share 25.2 % (30/119) crosses the 25 % line by 0.2 points: the two new honest tiebreaks (seed-test interval; generational medical capacity) are speculative. One outcome source on seed re-test interval would restore READY. Not adjusted — the bias rule forbids tuning labels to the threshold. |
| Crisis 24 | THIN | **READY** | one new outcome item (LG-14 never-exposed check) brings spec share to exactly 25 % (7/28). Borderline; treat as READY-with-caution. |
| Prep 6, 7, 10, 12, 14, 21, 27; Crisis 12 | unchanged | unchanged | new section items added; ratings did not move |

### 10.4 Bias watch

- New chapters were scored with the same script and thresholds; no thresholds changed.
- Four of five newly READY chapters carry the small-base flag (E<12): Prep 30, Prep 32, Crisis 27, Crisis 28. None rests on ≤1 outcome-cited key rule (all have ≥4).
- Restating evidence in the Crisis counterparts (standalone rule) counts the same source twice, once per volume. This lifts Crisis 27/28 item counts; read their READY with that in mind.

---

*Scratch method: `/tmp/audit/ready2.py` (box-local; reproducible); §9 uses `ready4.py` + `dec.py` + `ready5.py` (2026-10-09); §10 same scripts, output `ready_p8.json`. No external actions taken.*

## 11. Update 2026-10-09 — daily-living sections ([`daily-living-sections-2026-10-09.md`](../../research-log/daily-living-sections-2026-10-09.md))

*User decision 2026-10-09 (register [P0-30](../../../04-decisions/register.md#p0-30)): add all daily-life placements with exhaustive outcome research. Same script and thresholds as §10 (`06-project-log/tools/readiness.py`). Tool change: DL-xx added to the outcome-ID lists (OUTID and OUTRX), as DS was before; no other chapter rating moved because of it (only chapters with new DL blocks changed).*

### 11.1 Totals

| | READY | THIN | GAP | Chapters |
|---|---|---|---|---|
| §10 (before) | 37 | 29 | 1 | 67 |
| §11 new chapter (Prep 35) | 1 | 0 | 0 | 1 |
| **§11 total** | **38** | **29** | **1** | **68** |

### 11.2 Chapters changed (new or extended sections)

| Chapter | E (before → after) | S/P/X | Spec share | Rating |
|---|---|---|---|---|
| Prep 1 | 10 → 12 | 2/8/2 | 17 % | READY → READY |
| Prep 4 | 15 → 23 | 2/14/7 | 30 % | THIN → THIN |
| Prep 11 | 19 → 33 | 13/19/1 | 3 % | READY → READY |
| Prep 12 | 82 → 118 | 36/57/25 | 21 % | READY → READY |
| Prep 13 | 9 → 14 | 6/6/2 | 14 % | READY → READY |
| Prep 14 | 22 → 35 | 7/24/4 | 11 % | READY → READY |
| Prep 15 | 16 → 35 | 7/21/7 | 20 % | READY → READY |
| Prep 20 | 18 → 24 | 16/6/2 | 8 % | READY → READY |
| Prep 22 | 88 → 95 | 42/30/23 | 24 % | READY → READY |
| Prep 34 | 6 → 11 | 6/2/3 | 27 % | THIN → THIN |
| Prep 35 | — → 78 | 14/49/15 | 19 % | — → READY |
| Crisis 1 | 30 → 32 | 7/16/9 | 28 % | THIN → THIN |
| Crisis 2 | 3 → 5 | 3/2/0 | 0 % | READY → READY |
| Crisis 7 | 16 → 22 | 3/13/6 | 27 % | THIN → THIN |
| Crisis 12 | 42 → 47 | 22/19/6 | 13 % | READY → READY |
| Crisis 13 | 73 → 75 | 22/48/5 | 7 % | READY → READY |
| Crisis 14 | 11 → 15 | 1/11/3 | 20 % | READY → READY |
| Crisis 15 | 49 → 56 | 14/33/9 | 16 % | READY → READY |

### 11.3 Checks

- Quotes: 143 quoted passages in the new blocks checked by script against the saved abstracts / pages; 0 unmatched (one search-term string un-quoted).
- Citations: DL-14..DL-83 built from PubMed esummary metadata (67), Crossref (DL-32, DL-33) and the WHO page (DL-16).
- NS-01: nasa.gov PDF now Rev F (approved 2026-07-14); row updated; prior text in [struck-text history](../../struck-text-history.md).
- Links: 6,658 checked, 0 broken. Coverage: 0 old lines missing; register rows 97/97; 802 appendix IDs with rows.
- Still THIN after additions: Prep 4, Prep 34, Crisis 1, Crisis 7 (spec share 27–30 %).

## 12. Update 2026-10-09 — life-support build / fix integration (register [P0-31](../../../04-decisions/register.md#p0-31))

*User decision 2026-10-09 (P0-31): integrate the power, water / air / waste, food and medicine tracks (build before sealing; operate & fix when sealed). Same script and thresholds as §10–§11. Tool change: LP-, LW-, LA-, LX-, LF-, LM-xx added to the outcome-ID lists in `readiness.py` (as DL was in §11). Research-log blocks were closed and given src markers; 68 blocks copied verbatim into chapters (99 copies). Conflicts settled as ER rows P0-31a–k.*

### 12.1 Totals

| | READY | THIN | GAP | Chapters |
|---|---|---|---|---|
| §11 (before) | 38 | 29 | 1 | 68 |
| **§12 total** | **41** | **26** | **1** | **68** |

Rating changes: Prep 9 THIN → READY; Prep 17 THIN → READY; Crisis 29 THIN → READY (decision cap cleared by outcome-cited key rules); Crisis 31 THIN → READY (same); Crisis 27 READY → THIN (food fault-table lines are mostly SPECULATIVE, spec 27 %). Crisis 30 stays GAP (spec 55 %).

