# 2. Orphan check

| # | Check | Result | Fix (2026-10-09) |
|---|---|---|---|
| O1 | Appendix counts | "503 verified / 22 not counted" counted "AGU landing" as a row; it is the read-at locator inside CE-07 (read, abstract, batch C) | **525 rows / 504 verified / 21 not counted**: secondary-cited PG-01, PG-10, GF-04; blocked MR-04, CP-03, FP-06, FP-12, RI-11, CO-08, CO-13, ES-29, CU-02, CU-04, CU-33, RF-13, RF-18, RF-27, RF-29; short page / locator ES-26, CU-03, CU-34. Struck + corrected in appendix counts and III.6, [`phase3-index.md`](../../../_archive/phase3-index.md), README |
| O2 | Every register row cites an existing appendix ID with status | Before: no register row cited appendix IDs (only ER file pointers) | `*IDs (2026-10-09):*` added to all 18 L rows + 40 P0/ER rows. L rows = "user lock, no evidence ID required" (L8 + DR-01; L16 + CE-07, CE-04, NS-06). All P0/ER IDs exist; all verified **except GF-04** (P0-2, secondary-cited). **P0-12 has no appendix ID** (G1). **P0-26 partial**: Madrid Protocol animal rule not in appendix (G2). P0-27 = SR-08 demography only |
| O3 | Every ID cited anywhere exists in the appendix | Scan of all families across the corpus: **0 orphans** (one false hit, "ST-60" inside the standard number ECSS-Q-ST-60-15C) | — |
| O4 | Chapter cross-refs | ER rows P0-5a/5b/6a/14a/15a/25a/25b were not pointed to from any outline chapter; `phase3-ethics-scenarios` + `phase3-gapfill-custody-training-rebuild` sections named no chapter | Outline Research-Appendix-hook pointers added (Prep 16, 24, 25; Crisis 8, 9, 11, 14, 19, 20); dated chapter tags added to ethics §1.1–§4 and custody §1–§5 headings |
| O5 | "STRONG (ICS …)" analog labels with no appendix source | Crisis 0, Crisis 4, Crisis 25 | Restated: user-locked order (P0-12) / PARTIAL as captured (DR-02, DR-03, TD-16 vessel muster/drill sources); ICS/NIMS source = **gap G1** (not invented) |
| O6 | Research log pointer | Appendix III.5 lacked Phase 4 | Row added for this file |

---

## 3. MUST review — MUSTs on SPECULATIVE / unverified ground

- **No MUST cites only unverified IDs.** The only unverified ID in a register row is GF-04 (P0-2), and that row also rests on 12 verified IDs.
- **Downgraded:**
  - `phase3-gapfill-media-radiation-caches` §5 dry-cache MUST → **SHOULD** (C2b).
  - Outline Crisis 22 "MUST quarterly" → MUST ≥2/yr + **SHOULD** quarterly (C1).
- **Raised to match the register (not downgrades):**
  - Outline Prep 7 + life-support jot bridge SHOULD → MUST (C4).
  - Pop jot annual revalidation SHOULD → MUST (C11).
- **Kept, basis stated:**
  - **Crisis 0 / 4 / 25 day-one and accounting MUSTs:** user-accepted P0-12 order. The ICS analog is not yet captured (G1); vessel muster/drill sources DR-03 and TD-16 are verified.
  - **Prep 26 / Crisis 21 fission MUSTs (PARTIAL–SPECULATIVE analog):** rest on P0-27 + P0-1 skill redundancy (NS-07, AN-01) + the quarantine MUSTs (P0-25; QE-02, QE-03). SR-08 (verified) covers the demography. No source exists for engineered-habitat fission; label stays PARTIAL.
  - **Gene-flow MUST (MVP):** direction STRONG (FR/PG verified), horizon SPECULATIVE. The trigger number is labelled.
  - **Quiet-hours window MUST:** user-accepted P0-24 value. The sleep-noise limits are STRONG (HB-02, HB-03, NS-03).
  - **"MUST label … SPECULATIVE" lines** (pathogen, partial-g, contact) are labelling duties, not claims.
  - **P0-15a Orthodox/Islamic "treat as not acceptable (SPECULATIVE)"** is not a MUST.

---

## 4. Chapter readiness

> *2026-10-09 update:* the counts below are the **pre-gap-fill baseline**. ~~Current ratings: **§6** (44 READY / 12 THIN / 0 GAP).~~ ~~Current ratings after the evidence re-base: **§7** (22 READY / 21 THIN / 13 GAP; law counted as precedent).~~ ~~Current ratings: **§8** (22 READY / 29 THIN / 5 GAP, after the GAP-chapter outcome pass).~~ ~~Current ratings: **§9** (32 READY / 24 THIN / 0 GAP; precedent excluded from the count, decision cap applied).~~ *(struck 2026-10-09)* Current ratings: **§10** (37 READY / 29 THIN / 1 GAP of 67 chapters after Prep 29–34 + Crisis 27–31 were added; same rules).

**Counting rule (mechanical, script-reproducible):**
- **D** = MUST/SHOULD/MAY key-rule bullets in the outline chapter, numbered rules included. Struck text is ignored, and MUST NOT counts as MUST.
- **E** = labelled evidence items: table rows or bullets in `research/phase1–3*.md` carrying STRONG, PARTIAL or SPECULATIVE in un-struck text, deduplicated. Each item is assigned:
  - to the chapters it names, else
  - to the chapter named in its section heading, else
  - to the file's primary chapter.
- **Excluded from E:**
  - bibliography and source-checklist sections, and appendix ID rows (these count toward III.5 instead);
  - index files;
  - phase0 (frozen; topic numbering ≠ chapter numbering).
- Each item takes the **lowest** label it carries (conservative).
- **Gap-flag rows** = E items containing missing / gap / unknown / not yet / not found / unverified / blocked / not read.
- **Ratings:**
  - **GAP** if E = 0 or SPECULATIVE share > 50 %.
  - **READY TO DRAFT** if E ≥ 3, STRONG ≥ 1 and SPECULATIVE share ≤ 25 %.
  - **THIN** otherwise.
  - **Cap:** a chapter whose outline analog line carries an open appendix-source gap (G1/G2) cannot exceed THIN.
- **Limits:** the counts measure labelled coverage, not quality. Items assigned by file primary chapter can over-credit that chapter. Result: 1,262 unique items, 1,499 chapter attributions.

**Summary:**

| Volume | READY TO DRAFT | THIN | GAP |
|---|---|---|---|
| Prep (29) | 19 | 8 | 2 |
| Crisis (27) | 15 | 9 | 3 |


