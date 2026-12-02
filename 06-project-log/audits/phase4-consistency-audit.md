# Phase 4 — Corpus Consistency & Readiness Audit (jot notes)

*Moved verbatim 2026-10-09 (audit history incl. struck text). Readiness script for the new layout: [tools/readiness.py](../tools/readiness.py).*


| Field | Value |
|---|---|
| **Date** | 2026-10-09 (EDT) |
| **Mode** | JOT / TABLE ONLY — no prose chapters; evidence only; zero invented citations; prior text struck through (`~~…~~`) with 2026-10-09 notes in each edited file |
| **Scope** | Locked outline · README · every `research/phase*.md` (phase0 frozen → supersession notes only) · appendix starter. Out of scope: four superseded historical outlines; `research/browser-pass/` raw results |
| **Authority** | Locked-outline register (§2) wins unless an ER row exists; ER rows win over the P0 row they revise |
| **Guards kept** | Remains-to-nutrient NON-default · faiths alphabetical, unranked · genetics MUST NOT list unchanged · hard topics = response/process only |

---

## 1. Conflict scan — values/wording that disagreed across files

| # | Default / rule | Disagreement found | Resolved to (source) | Stale copies fixed (2026-10-09, struck + dated) |
|---|---|---|---|---|
| C1 | Med / quarantine drill cadence | "MUST quarterly" (outline Crisis 22 rule 2; pop jot ×2; dayone; life-support; contact; medical; phase0 §20) vs P0-20a ER "MUST ≥2/yr incl. ≥1 full-scale or functional; quarterly = SHOULD". Outline Crisis 22 contradicted itself (rule 2 vs rule 6). Analog line "hospital quarterly fire + annual EP" misquoted 42 CFR 482.15 | **MUST ≥2 exercises/yr incl. ≥1 full-scale or functional; SHOULD quarterly** (P0-20a; 42 CFR 482.15 = DR-02 — STRONG) | Outline Crisis 22; `phase2-population-training-labor` (rules, stubs, analog, P0 map); `phase2-dayone-governance` (cadence lock + analog); `phase2-life-support`; `phase2-contact-quarantine-fission` P0 map; `phase2-medical-mh` Crisis drill; phase0 §20 supersession note |
| C2 | Cache barrier spec | "MIL-PRF-121 class waterproof caches" in register P0-4, outline Prep 21 / Crisis 25 / Vol III / cross-cutting #9, remainder ×6, tear sheet, BOM, dayone, pop, phase0 — but MIL-PRF-121 blocks **liquid** water only (media-radiation-caches §3) | **121 = liquid-water wrap; dry caches add MIL-PRF-131-class vapour barrier + MIL-D-3464 desiccant + humidity indicator; seal life unknown after ≈3 yr** (MR-12, MR-13, PM-03 STRONG spec; ageing file PARTIAL) — **ER added to P0-4** | Outline (P0-4 ER, Prep 21.3 + rule + sources, Crisis 25 sources, Vol III, cross-cutting #9); remainder ×6; tear sheet; BOM; dayone; pop; media-longevity §6; appendix PM-03 note; phase0 §4 supersession note |
| C2b | Cache binding | media-radiation-caches §5 = **MUST**; media-longevity + outline Prep 21 = **SHOULD** | **SHOULD** — caches fall outside outline §1.2 MUST definition (survival / safety / quarantine / force); spec fact stays STRONG | media-radiation-caches §5 row (MUST struck → SHOULD) |
| C3 | ISO 18911 microfilm storage | media-longevity: "values not read … PARTIAL until read" vs ageing file: values read via SI-14 preview | **Read:** polyester B&W max 21 °C, 20–50 % RH; extended-term → up to 500 yr (SI-14) | media-longevity evidence row |
| C4 | ≥1-yr consumable bridge binding | Outline Prep 7 + life-support jot = SHOULD vs register P0-11, Prep 23, Crisis 3, BOM, stockpile-mtbf = MUST | **MUST** (P0-11); the 1-yr figure stays PARTIAL engineering judgment (Uncertainty #3) | Outline Prep 7 rule; `phase2-life-support` rule |
| C5 | Detention review clock | security-force jot: "duration limits + review clock (charter fill-in)" and "detention durations = charter-local" vs P0-5a ER | **Floor: uninvolved review ≤48 h, re-review ≤15 days, no solitary >15 days; charter MAY only be stricter** (ES-03, ES-06 STRONG) | `phase2-security-force` ×2 (dated notes) |
| C6 | Solitary wording | ethics-scenarios: "MUST keep any solitary to ≤22 h/day…" reads as a permitted cap; Mandela Rule 44 uses 22 h as the **definition** of solitary | "use solitary (≥22 h/day without meaningful human contact) only as a last resort…, never >15 consecutive days" (ES-03) | `phase3-ethics-scenarios` §1.2 |
| C7 | MR-09 CDC page status | media-radiation-caches row still said "403 from box, figures via search summary only" beside the 2026-10-07 ER saying it was read | Read 2026-10-07 (ER in same row) | Stale clause struck |
| C8 | Water / ration floor | pop jot "exact calories/water = local measurement" with no pointer to Sphere floors already in P0-25a | Note only: P0-25a cites Sphere 15 L water + 2,100 kcal/person/day (reserve line, outsider aid); local measurement still sets the ration table — no new rule | `phase2-population-training-labor` dated note |
| C9 | Vol III section numbers | Outline: III.2 Worksheets / III.4 Genetics protocols / III.5 Bibliography / III.6 Research logs. Starter: III.2 Bibliography / III.4 Worksheets / III.5 Log pointer / III.6 Citation durability | **Outline numbering governs the drafted Vol III**; dated crosswalk added (no mass renumber). Outline III.4 Genetics protocols has no standalone starter section (content in III.3.6 + [`phase3-gapfill-genetics-policy.md`](../research-log/phase3-gapfill-genetics-policy.md)) | Crosswalk in outline §6 + appendix III.0 |
| C10 | Day-one order (triage position) | Register P0-12, tear sheet, phase0 = hazard → people → LS → **triage** → quarantine → command; outline Crisis 0 rule 2 + dayone MUST line put triage **with** people (before LS) | **Register order** (P0-12): rule 2 = account for people; new rule 3a = begin triage after LS status; hazard-type shifts recorded per 0.3 | Outline Crisis 0 rules + P0-12 note; `phase2-dayone-governance` ×2; `phase2-medical-mh` tear-sheet step pointer |
| C11 | Competence revalidation | "annual revalidation" only (outline 22.4 subsection, pop jot ×4, dayone, skill matrices ×2, phase0) and pop jot "SHOULD revalidate annually" vs P0-10a ER 3 layers (MUST) | **3 layers: ≤3-month currency for perishable emergency skills · 12-month recurrent (MUST) · full re-gate ≤3–5 yr** (P0-10a; TD-01..TD-12) | Outline 22.4; pop jot ×4 (SHOULD → MUST); dayone; skill matrices ×2; phase0 supersession note |
| C12 | Apprenticeship start age | pop jot band "16–17 → supervised apprenticeship" vs outline Crisis 13.5, phase0 §21, security jot "apprenticeships 14–18" | **14–18 supervised** (outline Crisis 13.5 / P0-21). Exact C138 article for the 14 floor is not quoted in the appendix → PARTIAL | pop jot age-band line |

**Checked — consistent (no change):** population bands MVP 8–16 / Stable 50–150 / overshoot >≈25–40 % · gene-flow deadline ≈2 gen (≈50 y) · Stable horizons ≈3 gen (85 y) / ≈5 gen (135 y) · Quiet Hours 23:00–07:00, NC-50, sleep ≤30 dB(A), events >45 dB(A) · comfort 18–27 °C, RH 25–75 % · paper archive 10–18 °C / 30–50 % RH vs microfilm ≤21 °C / 20–50 % RH (different media, not a conflict) · O₂/CO₂: no universal limits; Bio2 21 → 14 % · radiation CDC vs SI-25/26 ranges cited side by side everywhere · field orders 7 d; Pattern A forced emergency 72 h; privacy-override sunset 7 d · PEP / pregnancy prevention ≤72 h, EC ≤120 h · new members trained ≤2 weeks, drill ≤24 h if >25 % new · ILO C138 floor, hazardous 18+, no minor force roles · quarantine durations = local SOP (only Apollo 21 d quoted as history) · flash 1 yr / LE-500 / CCI media lives.

**Flagged, not changed (needs a user decision or research):**
- **G3:** governance size thresholds leave 13–29 unassigned: Pattern C "MVP ≤≈12" (phase0, dayone) vs Pattern B "≥≈30", against the 8–16 MVP band. No source sets the switch point.

---

## 2. Orphan check

| # | Check | Result | Fix (2026-10-09) |
|---|---|---|---|
| O1 | Appendix counts | "503 verified / 22 not counted" counted "AGU landing" as a row; it is the read-at locator inside CE-07 (read, abstract, batch C) | **525 rows / 504 verified / 21 not counted**: secondary-cited PG-01, PG-10, GF-04; blocked MR-04, CP-03, FP-06, FP-12, RI-11, CO-08, CO-13, ES-29, CU-02, CU-04, CU-33, RF-13, RF-18, RF-27, RF-29; short page / locator ES-26, CU-03, CU-34. Struck + corrected in appendix counts and III.6, [`phase3-index.md`](../../_archive/phase3-index.md), README |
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


### Prep

| Ch | Title | Jot file(s) (primary + top evidence) | D (M/S/May) | E | STRONG / PARTIAL / SPEC | Gap-flag rows · outline Uncertainty | Rating |
|---|---|---|---|---|---|---|---|
| 0 | How to use this volume | p2:remainder · p3:deepen-training-drills | 4 (2/1/1) | 4 | 1/3/0 (25% / 75% / 0%) | 1 · Legal bindingness of an open-license handbook is charter-local (PARTIAL). | **READY TO DRAFT** |
| 1 | Mission & end-state (survive; humanity prevails; | p2:remainder | 6 (4/1/1) | 3 | 1/2/0 (33% / 66% / 0%) | 0 · Which rituals consume scarce resources needs local negotiation (PARTIAL). | **READY TO DRAFT** |
| 2 | Threat & unknown classes | p2:remainder · p3:research-appendix-starter · gf:media-longevity | 4 (2/1/1) | 9 | 3/4/2 (33% / 44% / 22%) | 3 · Exact hazard order shifts with habitat-specific physics (PARTIAL). | **READY TO DRAFT** |
| 3 | Population planning & skill redundancy matrix | p2:population-training-labor · p1:skill-redundancy-matrices · p3:research-appendix-starter | 6 (5/1/0) | 23 | 2/17/4 (8% / 73% / 17%) | 3 · Population math without measured gas/crop buffers is unsafe (PARTIAL). Flagged in Uncertai | **READY TO DRAFT** |
| 4 | Site / structure checklists | p2:remainder · p3:research-appendix-starter · gf:disability-ice-gaps | 4 (2/1/1) | 17 | 3/9/5 (17% / 52% / 29%) | 3 · City-scale closed envelopes are SPECULATIVE. | **THIN** |
| 5 | Materials & BOM libraries | p2:remainder · p1:bom-starters · p3:research-appendix-starter | 4 (2/1/1) | 11 | 0/11/0 (0% / 100% / 0%) | 0 · Exact quantities await habitat-specific engineering (PARTIAL). | **THIN** |
| 6 | Power options & degrade tiers | p2:life-support · gf:media-longevity · gf:media-radiation-caches | 4 (2/1/1) | 6 | 2/4/0 (33% / 66% / 0%) | 3 · Exact N+1 vs N+2 depends on mass/energy budget (PARTIAL). | **READY TO DRAFT** |
| 7 | Closed air systems | p2:life-support · gf:bio2-oxygen · gf:intoxicants-pharmacology | 4 (3/0/1) | 47 | 10/36/1 (21% / 76% / 2%) | 1 · Buffer failures can be unpredictable (PARTIAL). | **READY TO DRAFT** |
| 8 | Closed water systems | p2:life-support · gf:intoxicants-pharmacology · p3:research-appendix-starter | 4 (2/1/1) | 6 | 1/5/0 (16% / 83% / 0%) | 3 · Unknown chemistry/radiation longevity of stores (PARTIAL). | **READY TO DRAFT** |
| 9 | Food systems & full nutrient recycle doctrine | p2:life-support · p3:research-appendix-starter · gf:remains-nutrient-ethics | 5 (3/1/1) | 22 | 5/8/9 (22% / 36% / 41%) | 7 · Remains-to-nutrient contested (Uncertainty #4); crop area per person habitat-specific. | **THIN** |
| 10 | Waste, hygiene, pest, mold | p2:life-support | 3 (1/1/1) | 5 | 0/3/2 (0% / 60% / 40%) | 2 · Unknown external biosphere pest pressure (SPECULATIVE). | **THIN** |
| 11 | Thermal, humidity, noise, lighting, circadian de | p2:life-support · p1:quiet-hours-lighting-schedule · gf:media-longevity | 6 (3/3/0) | 15 | 4/10/1 (26% / 66% / 7%) | 2 · Machinery continuous noise may force engineering fixes, not only rules (PARTIAL). | **READY TO DRAFT** |
| 12 | Medical prep: kits, pharmacy, sterile capacity,  | p2:medical-mh · gf:partial-g · p3:research-appendix-starter | 5 (3/1/1) | 64 | 14/35/15 (21% / 54% / 23%) | 8 · Drug expiry, sterilization energy, specialist gaps are habitat-dependent (PARTIAL). | **READY TO DRAFT** |
| 13 | Mental health prep & selection/training analogs | p2:medical-mh · p3:research-appendix-starter · gf:disability-ice-gaps | 4 (2/1/1) | 10 | 2/7/1 (20% / 70% / 10%) | 3 · Disability screening historically weak in ICE analogs (Uncertainty #7). | **READY TO DRAFT** |
| 14 | Education system & open library | p2:population-training-labor · p3:research-appendix-starter | 4 (2/1/1) | 14 | 3/11/0 (21% / 78% / 0%) | 5 · How much real facility access Prep users have varies (PARTIAL). | **READY TO DRAFT** |
| 15 | Labor credits & competence economy (pre-activati | p2:population-training-labor · gf:disability-ice-gaps · p3:research-appendix-starter | 4 (2/1/1) | 7 | 1/3/3 (14% / 42% / 43%) | 0 · Multi-generation closed economy unproven (SPECULATIVE at scale). | **THIN** |
| 16 | Security & force: organization, training, ROE te | p2:security-force · p3:ethics-scenarios · p2:contact-quarantine-fission-jot-notes | 5 (4/1/0) | 15 | 10/3/2 (66% / 20% / 13%) | 0 · Closed-habitat force politics unproven at multi-decade scale (PARTIAL–SPECULATIVE). | **READY TO DRAFT** |
| 17 | Human & crop genetics: capacity, ethics gates, a | p2:remainder · p3:flag-resolutions · gf:genetics-policy | 5 (4/1/0) | 113 | 53/32/28 (46% / 28% / 25%) | 7 · High — treat human population genetics policy as contested ethics (SPECULATIVE). | **READY TO DRAFT** |
| 18 | Animals: production first; companion gates | p2:remainder · gf:pathogen-quarantine-ethics · p3:research-appendix-starter | 4 (3/1/0) | 4 | 0/3/1 (0% / 75% / 25%) | 0 · Local ethics dominate (Uncertainty #4). | **THIN** |
| 19 | Intoxicants: inventory, storage, policy template | p2:remainder · gf:intoxicants-pharmacology · p3:research-appendix-starter | 4 (2/1/1) | 35 | 17/8/10 (48% / 22% / 29%) | 9 · Invented substances have no empirical profile — mark SPECULATIVE pharmacology. | **THIN** |
| 20 | Archives, person ID, vital records | p2:remainder · p3:research-appendix-starter · gf:media-longevity | 5 (4/1/0) | 19 | 14/5/0 (73% / 26% / 0%) | 8 · Biometrics fail across generations/injury — hence never sole key. | **READY TO DRAFT** |
| 21 | Print format, caches, redundancy of the handbook | p2:remainder · gf:media-radiation-caches · gf:media-longevity | 4 (2/1/1) | 95 | 54/35/6 (56% / 36% / 6%) | 19 · Longevity under unknown chemistry/humidity/radiation not fully known (PARTIAL). | **READY TO DRAFT** |
| 22 | Training path: facility + tabletop + certificati | p2:population-training-labor · p3:deepen-training-drills · gf:custody-training-rebuild | 6 (3/3/0) | 108 | 74/29/5 (68% / 26% / 5%) | 3 · Real facility access for Prep users varies widely (PARTIAL). | **READY TO DRAFT** |
| 23 | Stockpile duration & rotation | p2:population-training-labor · gf:stockpile-mtbf · p3:research-appendix-starter | 5 (3/1/1) | 41 | 5/33/3 (12% / 80% / 7%) | 2 · "12 months" is planning floor judgment (Uncertainty #3). | **READY TO DRAFT** |
| 24 | Governance charters & revision authority (pre-cu | p2:dayone-governance · gf:small-band-review · gf:governance-veto | 7 (5/2/0) | 75 | 33/32/10 (44% / 42% / 13%) | 11 · No proven best closed-habitat constitution at multi-decade scale (Uncertainty #5). | **READY TO DRAFT** |
| 25 | Contact / trade / quarantine / conflict planning | p2:contact-quarantine-fission · p3:ethics-scenarios · gf:custody-training-rebuild | 5 (3/1/1) | 47 | 20/16/11 (42% / 34% / 23%) | 9 · Outside biosphere unknown (Uncertainty #6). | **READY TO DRAFT** |
| 26 | Habitat fission planning (daughter habitats) | p2:contact-quarantine-fission · p3:research-appendix-starter · p1:fission-charter-template | 6 (5/1/0) | 9 | 0/0/9 (0% / 0% / 100%) | 2 · High engineering uncertainty (PARTIAL–SPECULATIVE). | **GAP** |
| 27 | Cautious reopen / exit criteria (pre-written) | p2:contact-quarantine-fission · p3:research-appendix-starter · gf:pathogen-quarantine-ethics | 4 (2/1/1) | 11 | 0/4/7 (0% / 36% / 64%) | 2 · External environment after cut-off scenario-dependent (SPECULATIVE). | **GAP** |
| 28 | Prep master checklists & scaled templates (MVP / | p2:remainder · p3:research-appendix-starter | 4 (2/1/1) | 5 | 0/5/0 (0% / 100% / 0%) | 1 · Inherits population and stockpile uncertainties. | **THIN** |

### Crisis

| Ch | Title | Jot file(s) (primary + top evidence) | D (M/S/May) | E | STRONG / PARTIAL / SPEC | Gap-flag rows · outline Uncertainty | Rating |
|---|---|---|---|---|---|---|---|
| 0 | Day-one page & first 24 hours | p2:dayone-governance · p1:day-one-tear-sheet | 9 (6/3/0) | 5 | 3/1/1 (60% / 20% / 20%) | 0 · Exact order can shift with hazard type — record deviation (STRONG pattern, habitat-specifi | **THIN (capped: G1/G2)** |
| 1 | Command, watches, and Earth 24 h clock | p2:dayone-governance · gf:governance-veto · p3:research-appendix-starter | 4 (2/1/1) | 12 | 2/6/4 (16% / 50% / 33%) | 3 · Small-crew vs large-crew fit is local (PARTIAL). | **THIN** |
| 2 | Immediate life threats | p2:life-support | 3 (2/1/0) | 3 | 1/2/0 (33% / 66% / 0%) | 0 · Habitat envelope physics vary — keep procedures principle-based, not class-labeled. | **READY TO DRAFT** |
| 3 | Life-support casualty procedures (air / water /  | p2:life-support · gf:genetics-policy · gf:intoxicants-pharmacology | 4 (2/1/1) | 6 | 2/3/1 (33% / 50% / 17%) | 0 · Exact spare depth habitat-specific (PARTIAL). | **READY TO DRAFT** |
| 4 | Accounting for people; search; missing | p2:remainder | 3 (2/1/0) | 2 | 1/1/0 (50% / 50% / 0%) | 0 · Unfinished habitats complicate maps — use local annex blanks. | **THIN (capped: G1/G2)** |
| 5 | Medical crisis operations | p2:medical-mh · p3:ethics-scenarios · p3:research-appendix-starter | 5 (3/2/0) | 25 | 18/5/2 (72% / 20% / 8%) | 4 · Specialist gaps and sterilization energy (PARTIAL). | **READY TO DRAFT** |
| 6 | Quarantine & infection control (internal) | p2:contact-quarantine-fission · gf:pathogen-quarantine-ethics · p3:research-appendix-starter | 4 (2/1/1) | 41 | 13/11/17 (31% / 26% / 41%) | 9 · Pathogen unknowns (Uncertainty #6). | **THIN** |
| 7 | Rationing & labor under stress | p2:population-training-labor · p3:research-appendix-starter · p3:ethics-scenarios | 5 (3/1/1) | 8 | 3/2/3 (37% / 25% / 38%) | 1 · Social stability under multi-year rationing (PARTIAL–SPECULATIVE). | **THIN** |
| 8 | Security operations & use of force | p2:security-force · p3:ethics-scenarios | 5 (4/1/0) | 14 | 9/3/2 (64% / 21% / 14%) | 1 · Long-term militarization risk (SPECULATIVE). | **READY TO DRAFT** |
| 9 | Conflict, detention, sexual violence response | p2:security-force · gf:custody-training-rebuild · p3:ethics-scenarios | 5 (3/1/1) | 85 | 47/34/4 (55% / 40% / 5%) | 6 · Cultural packing must stay agnostic — procedures not ideologies (PARTIAL). | **READY TO DRAFT** |
| 10 | Mental health crisis & critical incident stress | p2:medical-mh · gf:arts-play-dose · gf:intoxicants-pharmacology | 4 (2/1/1) | 9 | 3/6/0 (33% / 66% / 0%) | 1 · Drafting risk around suicide procedures — legal/charter review required. | **READY TO DRAFT** |
| 11 | Death, identification, remains | p2:medical-mh · gf:remains-intl-faith · gf:remains-faith-pass3 | 6 (5/1/0) | 149 | 100/33/16 (67% / 22% / 11%) | 38 · Closed-ecology nutrient pressure may conflict with forensic norms (Uncertainty #4). | **READY TO DRAFT** |
| 12 | Disability & long-term care under scarcity | p2:medical-mh · gf:disability-ice-gaps · p3:deepen-training-drills | 5 (3/2/0) | 40 | 20/17/3 (50% / 42% / 8%) | 2 · Uncertainty register #7 — lead practice, do not copy exclusion. | **READY TO DRAFT** |
| 13 | Children, duty ages, protection | p2:population-training-labor · gf:children-play-confinement · gf:child-outcomes-isolation | 7 (5/2/0) | 75 | 25/47/3 (33% / 62% / 4%) | 11 · Exact light-duty ages need local charter + safety analysis (PARTIAL). | **READY TO DRAFT** |
| 14 | Privacy, monitoring, information discipline | p2:remainder · p3:ethics-scenarios | 5 (3/2/0) | 12 | 7/5/0 (58% / 41% / 0%) | 1 · Emergency override vs rights contested (P0-14). | **READY TO DRAFT** |
| 15 | Arts / sport / play as maintained infrastructure | p2:remainder · gf:arts-play-dose · p3:research-appendix-starter | 4 (1/2/1) | 49 | 12/28/9 (24% / 57% / 18%) | 11 · Minimum dose of play not quantified (PARTIAL). | **READY TO DRAFT** |
| 16 | Circadian & quiet-hours enforcement when degrade | p2:remainder · p3:research-appendix-starter · gf:arts-play-dose | 4 (2/2/0) | 7 | 2/5/0 (28% / 71% / 0%) | 2 · Shared vs personalized lighting zones engineering tradeoff (PARTIAL). | **READY TO DRAFT** |
| 17 | Intoxicants incidents | p2:remainder · gf:intoxicants-pharmacology · p3:research-appendix-starter | 4 (2/1/1) | 12 | 3/4/5 (25% / 33% / 42%) | 3 · Invented substance pharmacology SPECULATIVE. | **THIN** |
| 18 | Animals in crisis (production & companion) | p2:remainder · p3:research-appendix-starter | 4 (3/1/0) | 2 | 0/1/1 (0% / 50% / 50%) | 0 · Emotional vs ecology cost local (Uncertainty #4). | **THIN** |
| 19 | New arrivals / entry under cut-off | p2:contact-quarantine-fission · gf:pathogen-quarantine-ethics · p3:research-appendix-starter | 5 (4/0/1) | 13 | 4/2/7 (30% / 15% / 54%) | 4 · Uncertainty #6. | **GAP** |
| 20 | Other groups: contact, trade, quarantine, confli | p2:contact-quarantine-fission · p3:ethics-scenarios · gf:custody-training-rebuild | 4 (2/1/1) | 37 | 19/14/4 (51% / 37% / 11%) | 3 · No closed multi-habitat ICE analog at scale (SPECULATIVE). | **READY TO DRAFT** |
| 21 | Habitat fission under pressure | p2:contact-quarantine-fission | 4 (4/0/0) | 4 | 0/0/4 (0% / 0% / 100%) | 0 · High (PARTIAL–SPECULATIVE). | **GAP** |
| 22 | Drill & after-action while in Crisis | p2:population-training-labor · p3:deepen-training-drills · p2:dayone-governance-jot-notes | 7 (4/3/0) | 15 | 9/3/3 (60% / 20% / 20%) | 2 · *ER 2026-10-07 — prior text "Over-drilling fatigue is real"; no study found → SPECULATIVE. | **READY TO DRAFT** |
| 23 | Post-cut-off revision of rules | p2:dayone-governance · gf:governance-veto · p3:research-appendix-starter | 6 (5/1/0) | 10 | 1/6/3 (10% / 60% / 30%) | 2 · Who holds veto when factions disagree is charter-local (PARTIAL). | **THIN** |
| 24 | Cautious reopen criteria (execution) | p2:contact-quarantine-fission · gf:pathogen-quarantine-ethics · p3:research-appendix-starter | 4 (2/1/1) | 9 | 0/4/5 (0% / 44% / 56%) | 2 · External environment scenario-dependent (SPECULATIVE). | **GAP** |
| 25 | Standing orders library (tear-out procedures) | p2:remainder · p3:research-appendix-starter | 4 (2/1/1) | 3 | 1/2/0 (33% / 66% / 0%) | 0 · Card overload risk — keep set minimal. | **THIN (capped: G1/G2)** |
| 26 | Crisis logs & mandatory archives | p2:remainder · p3:research-appendix-starter · gf:media-longevity | 4 (3/1/0) | 12 | 6/6/0 (50% / 50% / 0%) | 4 · Media longevity under radiation/humidity (PARTIAL). | **READY TO DRAFT** |

### Research Appendix (outline §6 numbering; starter section in brackets)

| Section | Content counted | Rule applied | Rating |
|---|---|---|---|
| III.0 How to use [III.0] | Pointer complete + numbering crosswalk added | Present = READY | **READY TO DRAFT** |
| III.1 Evidence tables [III.1] | 68 rows: 23 STRONG / 25 PARTIAL / 12 SPEC (18 %) / 8 unlabelled | Chapter rule | **READY TO DRAFT** |
| III.2 Calculation worksheets [III.4] | 16 titled stubs, 0 filled | 0 filled = GAP | **GAP** |
| III.3 Contested ethics [III.3] | 6 contested stubs (contested by design) · 4 queued scenarios settled · open RQs: III.3.1 RQ6 (G9), III.3.1 RQ8, III.3.7 RQ8 · III.3.5 RQ4 = options only | Any open RQ = THIN | **THIN** |
| III.4 Genetics protocols [none — III.3.6 + genetics gap-fill] | No standalone section | Missing = GAP | **GAP** (structure only; content exists elsewhere) |
| III.5 Living bibliography [III.2] | 525 rows / 504 verified (96 %) / 0 invented | ≥90 % verified = READY | **READY TO DRAFT** |
| III.6 Research logs [III.5 + III.6] | Phase 0–4 file map | Present = READY | **READY TO DRAFT** |

### Why THIN / GAP, and what would move each to READY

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

## 6. Update 2026-10-09 — after the THIN/GAP gap-fill ([`phase4-gapfill-thin-chapters.md`](../research-log/phase4-gapfill-thin-chapters.md))

- **Rule unchanged.** One input change: the glob `research/phase*.md` now also picks up [`phase4-gapfill-thin-chapters.md`](../research-log/phase4-gapfill-thin-chapters.md). Its section headings name the chapters. Its bibliography (§11) is skipped like the others. Re-run of `/tmp/audit/ready2.py`: 1,383 chapter attributions (was 1,262 unique / 1,499 attributions in §4; the script now prints attributions only).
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
- **Blocked sources:** [`research/browser-pass-worklist.tsv`](../../04-decisions/open-gaps.md) (8 rows).

## 7. Update 2026-10-09 — evidence re-base (law → precedent; [`phase5-evidence-rebase.md`](../research-log/phase5-evidence-rebase.md))

- **User standing rule (2026-10-09):** laws, treaties, regulations, court rulings, codes, agency rules and religious-authority rulings are precedent only. Only outcome evidence supports STRONG or PARTIAL.
- **Counting change** (`/tmp/audit/ready3.py` = `ready2.py` + one rule):
  - an E item whose text cites a legal or institutional source (instrument names, case names, religious rulings, or the precedent-only appendix IDs in Vol III §III.7) **and carries no outcome marker** counts as **SPECULATIVE precedent**, whatever label it carries;
  - outcome markers: study, trial, cohort, meta-analysis, systematic review, physiology, data, measured, rate, HR / OR / AUC, decay, incidence, mortality, n =, and outcome-family IDs (EB, TD-01..05/19/20, QE-07..13, FR, NS, GF, SC, RP and others).
  - Engineering and physiology standards (NASA-STD-3001, ASHRAE 55, ISO / MIL test specs, WHO noise and damp evidence reviews) are **not** treated as law.
- **Demoted:** 337 items. Top files:
  - [`phase3-ethics-scenarios.md`](../research-log/phase3-ethics-scenarios.md) 65;
  - [`phase4-gapfill-thin-chapters.md`](../research-log/phase4-gapfill-thin-chapters.md) 49;
  - [`phase3-deepen-training-drills.md`](../research-log/phase3-deepen-training-drills.md) 48;
  - [`phase3-gapfill-custody-training-rebuild.md`](../research-log/phase3-gapfill-custody-training-rebuild.md) 37;
  - the three remains/faith files 68.
- **Research Appendix III.5:** ~~550 / 526 / 24~~ → **586 rows / 561 verified (95.7 %) / 25 not counted / 0 invented**; precedent-only rows listed in III.7.
- **Attributions:** 1,420. New EB evidence (35 read rows) enters through [`phase5-evidence-rebase.md`](../research-log/phase5-evidence-rebase.md) §1.

**Summary (struck = §6 values, legal sources counted):**

| Volume | READY TO DRAFT | THIN | GAP |
|---|---|---|---|
| Prep (29) | ~~22~~ **15** | ~~7~~ **11** | ~~0~~ **3** |
| Crisis (27) | ~~22~~ **7** | ~~5~~ **10** | ~~0~~ **10** |
| **Total (56)** | ~~44~~ **22** | ~~12~~ **21** | ~~0~~ **13** |

**Per chapter** (rating before → after; E; STRONG/PARTIAL/SPEC and SPEC share):

| Ch | Rating | E | S/P/X (SPEC %) |
|---|---|---|---|
| Prep 0 | READY → **READY** | 4 | 1/2/1 (25 %) |
| Prep 1 | READY → **READY** | 3 | 1/2/0 (0 %) |
| Prep 2 | READY → **READY** | 9 | 3/4/2 (22 %) |
| Prep 3 | READY → **READY** | 23 | 2/17/4 (17 %) |
| Prep 4 | THIN → **THIN** | 17 | 2/8/7 (41 %) |
| Prep 5 | THIN → **THIN** | 11 | 0/11/0 (0 %) |
| Prep 6 | READY → **READY** | 6 | 2/4/0 (0 %) |
| Prep 7 | READY → **READY** | 48 | 11/36/1 (2 %) |
| Prep 8 | READY → **READY** | 9 | 1/8/0 (0 %) |
| Prep 9 | THIN → **THIN** | 23 | 4/8/11 (47 %) |
| Prep 10 | READY → **READY** | 21 | 14/5/2 (9 %) |
| Prep 11 | READY → **READY** | 18 | 6/11/1 (5 %) |
| Prep 12 | READY → **THIN** | 64 | 13/34/17 (26 %) |
| Prep 13 | READY → **READY** | 10 | 2/6/2 (20 %) |
| Prep 14 | READY → **READY** | 20 | 2/14/4 (20 %) |
| Prep 15 | READY → **THIN** | 18 | 3/9/6 (33 %) |
| Prep 16 | READY → **GAP** | 19 | 2/3/14 (73 %) |
| Prep 17 | READY → **READY** | 113 | 53/32/28 (24 %) |
| Prep 18 | READY → **THIN** | 18 | 4/6/8 (44 %) |
| Prep 19 | THIN → **THIN** | 35 | 17/8/10 (28 %) |
| Prep 20 | READY → **READY** | 19 | 13/5/1 (5 %) |
| Prep 21 | READY → **READY** | 95 | 54/35/6 (6 %) |
| Prep 22 | READY → **THIN** | 108 | 36/25/47 (43 %) |
| Prep 23 | READY → **READY** | 41 | 4/32/5 (12 %) |
| Prep 24 | READY → **THIN** | 86 | 14/33/39 (45 %) |
| Prep 25 | READY → **GAP** | 52 | 1/12/39 (75 %) |
| Prep 26 | THIN → **THIN** | 22 | 1/12/9 (40 %) |
| Prep 27 | THIN → **GAP** | 19 | 1/6/12 (63 %) |
| Prep 28 | THIN → **THIN** | 5 | 0/5/0 (0 %) |
| Crisis 0 | READY → **GAP** | 16 | 4/2/10 (62 %) |
| Crisis 1 | READY → **GAP** | 26 | 3/9/14 (53 %) |
| Crisis 2 | READY → **READY** | 3 | 1/2/0 (0 %) |
| Crisis 3 | READY → **READY** | 6 | 2/3/1 (16 %) |
| Crisis 4 | READY → **GAP** | 13 | 2/2/9 (69 %) |
| Crisis 5 | READY → **THIN** | 27 | 15/4/8 (29 %) |
| Crisis 6 | THIN → **GAP** | 45 | 11/10/24 (53 %) |
| Crisis 7 | READY → **THIN** | 13 | 1/6/6 (46 %) |
| Crisis 8 | READY → **GAP** | 17 | 2/4/11 (64 %) |
| Crisis 9 | READY → **THIN** | 96 | 26/22/48 (50 %) |
| Crisis 10 | READY → **READY** | 9 | 3/5/1 (11 %) |
| Crisis 11 | READY → **GAP** | 158 | 16/23/119 (75 %) |
| Crisis 12 | READY → **THIN** | 41 | 14/15/12 (29 %) |
| Crisis 13 | READY → **READY** | 83 | 20/48/15 (18 %) |
| Crisis 14 | READY → **GAP** | 13 | 1/4/8 (61 %) |
| Crisis 15 | READY → **READY** | 49 | 12/28/9 (18 %) |
| Crisis 16 | READY → **READY** | 7 | 2/5/0 (0 %) |
| Crisis 17 | THIN → **THIN** | 12 | 3/4/5 (41 %) |
| Crisis 18 | READY → **THIN** | 11 | 3/4/4 (36 %) |
| Crisis 19 | READY → **GAP** | 32 | 4/4/24 (75 %) |
| Crisis 20 | READY → **GAP** | 43 | 3/10/30 (69 %) |
| Crisis 21 | THIN → **THIN** | 12 | 0/8/4 (33 %) |
| Crisis 22 | READY → **GAP** | 15 | 5/2/8 (53 %) |
| Crisis 23 | THIN → **THIN** | 10 | 1/6/3 (30 %) |
| Crisis 24 | THIN → **THIN** | 24 | 7/10/7 (29 %) |
| Crisis 25 | READY → **THIN** | 9 | 2/4/3 (33 %) |
| Crisis 26 | READY → **READY** | 12 | 6/6/0 (0 %) |

**Why the GAP chapters fell (SPEC > 50 % once law counts as precedent):**
- **Prep 16, Crisis 8** (force): built on UN principles and military ROE. EB-07 is the only outcome trial found → most rules are MISSION TIEBREAK.
- **Prep 25, Crisis 19, Crisis 20** (outsiders, entry): built on IHR, Refugee Convention, UNCLOS, UNHCR, SCAR/COMNAP. Outcome support = EB-35/36 (adherence), EB-25, FR-02. No study of expelling versus admitting.
- **Prep 27, Crisis 6** (reopen, quarantine): WHO criteria and IHR now precedent. Incubation data (QE-07..13) and EB-35/36 remain.
- **Crisis 0, 1, 4** (day one, command, accountability): NIMS/ICS now precedent. ICS outcome evidence is "scant" (EB-22). Leadership RCTs (EB-23/24) are the only STRONG items.
- **Crisis 11** (death/remains): 119 of 158 items were law tables or faith rulings. Outcome items: EB-28..EB-30, RN-08, WH dead-body rows.
- **Crisis 14** (privacy): GDPR / Siracusa now precedent. EB-20 is the outcome base.
- **Crisis 22** (drills in crisis): CFR cadences now precedent. Decay and AAR data (TD-01, TD-05, TD-19, TD-20) remain.

**What would move them back:**
- quote outcome studies for incident accountability and command-post performance (Crisis 0/1/4);
- propagule transfer on gear (Crisis 19);
- group outcomes after admission/expulsion, e.g. historical small-island or expedition cases (Prep 25 / Crisis 20);
- custody observation intervals (Crisis 9);
- staffing outcomes (Crisis 12);
- safeguarding-policy effects (Crisis 13);
- the thermal-comfort data behind ASHRAE 55 (Prep 11).

Or accept MISSION TIEBREAK rules as drafted. The readiness rule does not credit them as evidence.

## 8. Update 2026-10-09 — GAP-chapter outcome pass ([`phase5-gap-outcomes.md`](../research-log/phase5-gap-outcomes.md))

- **Same rule as §7** (`ready3.py`: law-only items = SPECULATIVE precedent; 337 still demoted). No rule change. Attributions: 1,472 (was 1,421).
- **New evidence:** family AQ (GO-01..GO-52, 52 read). One bullet per source in [`phase5-gap-outcomes.md`](../research-log/phase5-gap-outcomes.md) §1. The §2 / §3 summary lines carry no grade labels, so nothing is counted twice.
- **Appendix III.5:** ~~586 / 561 / 25~~ → **638 rows / 613 verified / 25 not counted / 0 invented**.

**Summary (struck = §7 values):**

| Volume | READY TO DRAFT | THIN | GAP |
|---|---|---|---|
| Prep (29) | 15 | ~~11~~ **12** | ~~3~~ **2** |
| Crisis (27) | 7 | ~~10~~ **17** | ~~10~~ **3** |
| **Total (56)** | **22** | ~~21~~ **29** | ~~13~~ **5** |

**Per chapter** (§7 rating → now; E; STRONG/PARTIAL/SPEC and SPEC share):

| Ch | Rating | E | S/P/X (SPEC %) |
|---|---|---|---|
| Prep 0 | READY → **READY** | 4 | 1/2/1 (25 %) |
| Prep 1 | READY → **READY** | 3 | 1/2/0 (0 %) |
| Prep 2 | READY → **READY** | 9 | 3/4/2 (22 %) |
| Prep 3 | READY → **READY** | 23 | 2/17/4 (17 %) |
| Prep 4 | THIN → **THIN** | 17 | 2/8/7 (41 %) |
| Prep 5 | THIN → **THIN** | 11 | 0/11/0 (0 %) |
| Prep 6 | READY → **READY** | 6 | 2/4/0 (0 %) |
| Prep 7 | READY → **READY** | 48 | 11/36/1 (2 %) |
| Prep 8 | READY → **READY** | 9 | 1/8/0 (0 %) |
| Prep 9 | THIN → **THIN** | 23 | 4/8/11 (48 %) |
| Prep 10 | READY → **READY** | 21 | 14/5/2 (10 %) |
| Prep 11 | READY → **READY** | 19 | 7/11/1 (5 %) |
| Prep 12 | THIN → **THIN** | 64 | 13/34/17 (27 %) |
| Prep 13 | READY → **READY** | 10 | 2/6/2 (20 %) |
| Prep 14 | READY → **READY** | 20 | 2/14/4 (20 %) |
| Prep 15 | THIN → **THIN** | 19 | 3/9/7 (37 %) |
| Prep 16 | GAP → **GAP** | 23 | 4/5/14 (61 %) |
| Prep 17 | READY → **READY** | 113 | 53/32/28 (25 %) |
| Prep 18 | THIN → **THIN** | 18 | 4/6/8 (44 %) |
| Prep 19 | THIN → **THIN** | 35 | 17/8/10 (29 %) |
| Prep 20 | READY → **READY** | 19 | 13/5/1 (5 %) |
| Prep 21 | READY → **READY** | 95 | 54/35/6 (6 %) |
| Prep 22 | THIN → **THIN** | 113 | 40/26/47 (42 %) |
| Prep 23 | READY → **READY** | 41 | 4/32/5 (12 %) |
| Prep 24 | THIN → **THIN** | 86 | 14/33/39 (45 %) |
| Prep 25 | GAP → **GAP** | 61 | 1/21/39 (64 %) |
| Prep 26 | THIN → **THIN** | 22 | 1/12/9 (41 %) |
| Prep 27 | GAP → **THIN** | 24 | 1/11/12 (50 %) |
| Prep 28 | THIN → **THIN** | 5 | 0/5/0 (0 %) |
| Crisis 0 | GAP → **THIN** | 21 | 5/6/10 (48 %) |
| Crisis 1 | GAP → **THIN** | 31 | 5/12/14 (45 %) |
| Crisis 2 | READY → **READY** | 3 | 1/2/0 (0 %) |
| Crisis 3 | READY → **READY** | 6 | 2/3/1 (17 %) |
| Crisis 4 | GAP → **THIN** | 18 | 2/7/9 (50 %) |
| Crisis 5 | THIN → **THIN** | 29 | 16/5/8 (28 %) |
| Crisis 6 | GAP → **THIN** | 54 | 12/18/24 (44 %) |
| Crisis 7 | THIN → **THIN** | 14 | 1/6/7 (50 %) |
| Crisis 8 | GAP → **THIN** | 22 | 4/7/11 (50 %) |
| Crisis 9 | THIN → **THIN** | 97 | 27/22/48 (49 %) |
| Crisis 10 | READY → **READY** | 13 | 5/7/1 (8 %) |
| Crisis 11 | GAP → **GAP** | 165 | 17/29/119 (72 %) |
| Crisis 12 | THIN → **THIN** | 43 | 15/16/12 (28 %) |
| Crisis 13 | READY → **READY** | 83 | 20/48/15 (18 %) |
| Crisis 14 | GAP → **THIN** | 16 | 1/7/8 (50 %) |
| Crisis 15 | READY → **READY** | 49 | 12/28/9 (18 %) |
| Crisis 16 | READY → **READY** | 7 | 2/5/0 (0 %) |
| Crisis 17 | THIN → **THIN** | 12 | 3/4/5 (42 %) |
| Crisis 18 | THIN → **THIN** | 11 | 3/4/4 (36 %) |
| Crisis 19 | GAP → **GAP** | 41 | 4/13/24 (59 %) |
| Crisis 20 | GAP → **GAP** | 49 | 3/16/30 (61 %) |
| Crisis 21 | THIN → **THIN** | 12 | 0/8/4 (33 %) |
| Crisis 22 | GAP → **THIN** | 23 | 9/6/8 (35 %) |
| Crisis 23 | THIN → **THIN** | 10 | 1/6/3 (30 %) |
| Crisis 24 | THIN → **THIN** | 26 | 7/12/7 (27 %) |
| Crisis 25 | THIN → **THIN** | 9 | 2/4/3 (33 %) |
| Crisis 26 | READY → **READY** | 12 | 6/6/0 (0 %) |

**Still GAP (SPEC > 50 %), and why:**
- **Crisis 11** (72 %): 119 precedent items (remains law tables + faith rulings) against 46 outcome items. About 73 more distinct outcome findings would be needed. That is not realistic without padding. The alternative is a user decision to keep the III.7 precedent annex out of the readiness count.
- **Prep 25** (64 %), **Crisis 20** (61 %), **Crisis 19** (59 %): IHR, Refugee Convention, UNCLOS, UNHCR and SCAR rows remain as precedent. The outcome base has grown (GO-22..GO-34), but there are no studies of trade, asylum or refusal outcomes.
- **Prep 16** (61 %): the ROE, law-of-armed-conflict and UN force principles stay precedent. Outcome items: EB-07, GO-17..GO-21. No outcome studies were found for organising a small armed group.

**Borderline THIN (exactly 50 %):** Prep 27, Crisis 4, Crisis 7, Crisis 8, Crisis 14. One more precedent row would tip each back to GAP.

**THIN close to READY (SPEC 26–30 %, STRONG ≥ 1):** Prep 12, Prep 19, Crisis 5, Crisis 12, Crisis 23, Crisis 24. One to three more outcome items each would move them to READY.

## 9. Update 2026-10-09 — metric fix + near-READY push ([`phase5-near-ready-push.md`](../research-log/phase5-near-ready-push.md))

### 9.1 Rule change (user, 2026-10-09: law is only a record of what was tried)

- **Precedent items excluded.** A research item matched by the precedent pattern (law, treaty, ruling, code, agency or religious-authority ruling) with no outcome term is **no longer counted** in E. Before (`ready3.py`) it was scored speculative.
- **Decisions on precedent stay speculative.** An item that carries a MUST / SHOULD / MAY and rests only on precedent is still scored speculative.
- **Decision cap (new).** If MISSION TIEBREAK + precedent-only rules are ≥ 1/3 of a chapter's outline key rules, the chapter cannot be READY (`/tmp/audit/dec.py` classifies each unstruck key rule as outcome-cited / tiebreak / precedent-only / uncited).
- **Flags (new, no rating change).** (a) newly READY with E < 12; (b) newly READY with ≤ 1 outcome-cited key rule in 5–6. Flagged chapters are READY on the item count but need a check at drafting.
- **Scripts.** The change requested for `ready2.py` is made in its successors: `/tmp/audit/ready4.py` (exclusion; output `ready_p6.json`) + `dec.py` + `ready5.py` (cap and flags; output `ready_p7.json`). `ready2.py` / `ready3.py` are kept unchanged so §5–§8 stay reproducible.
- **Known limit.** Most original outline rules carry no inline citation; the cap counts only rules that are explicitly tiebreak or precedent-only. Uncited ≠ unsupported, and uncited ≠ supported.

### 9.2 Effect

| Step | READY | THIN | GAP |
|---|---|---|---|
| §8 (ready3) | 22 | 29 | 5 |
| Exclusion only, before the push | 33 | 23 | 0 |
| Exclusion + decision cap, before the push | 31 | 25 | 0 |
| **After the push (§9)** | **32** | **24** | **0** |

- Exclusion moved 11 chapters THIN → READY (Prep 12, 15, 18, 22; Crisis 4, 5, 12, 14, 18, 24, 25) and all 5 GAP → THIN (Prep 16, Prep 25, Crisis 11, 19, 20).
- **Bias check:** the cap returns Prep 18 and Crisis 18 to THIN (their animal-biosecurity rules are tiebreak / precedent-only). Flags: Crisis 14, Crisis 25 (E < 12); Prep 12, Prep 15, Crisis 25 (few outcome-cited key rules).
- Push: Crisis 8 and Crisis 11 → READY on new outcome evidence; Crisis 24 → THIN because the surveillance-length tiebreak is now counted.

### 9.3 Target chapters

| Group | Chapter | ready3 (before) | Now | E | S / P / X | X share | Outline rules (outcome-cited / tiebreak + precedent-only / total) | Why not READY / note |
|---|---|---|---|---|---|---|---|---|
| Close to READY | Prep 12 | THIN | READY | 64 | 14 / 35 / 15 | 23% | 1 / 0 / 6 | READY on items; **check**: 1 of 6 key rules cites outcome evidence inline |
| Close to READY | Prep 19 | THIN | THIN | 37 | 17 / 10 / 10 | 27% | 1 / 0 / 4 | Speculative items are real: invented-substance pharmacology cannot be studied (Prep 19 premise) |
| Close to READY | Crisis 5 | THIN | READY | 27 | 17 / 6 / 4 | 15% | 3 / 1 / 6 | — |
| Close to READY | Crisis 12 | THIN | READY | 37 | 15 / 18 / 4 | 11% | 4 / 0 / 8 | — |
| Close to READY | Crisis 23 | THIN | THIN | 11 | 1 / 7 / 3 | 27% | 1 / 0 / 7 | Speculative items = 7-day field-order expiry and Forced-A deadlock design (no study); small-band review limit |
| Close to READY | Crisis 24 | THIN | THIN | 27 | 7 / 13 / 7 | 26% | 2 / 0 / 8 | Unknown external biosphere hold length; post-reopen surveillance length (tiebreaks, no study possible / found) |
| On the 50 % line | Prep 27 | THIN | THIN | 23 | 1 / 12 / 10 | 43% | 3 / 0 / 8 | Unknown outside environment and false-negative risk; surveillance length tiebreak |
| On the 50 % line | Crisis 4 | THIN | READY | 12 | 2 / 8 / 2 | 17% | 3 / 1 / 7 | — |
| On the 50 % line | Crisis 7 | THIN | THIN | 16 | 1 / 9 / 6 | 38% | 2 / 1 / 7 | Multi-year rationing fairness / stability has no outcome study; span tiebreak |
| On the 50 % line | Crisis 8 | THIN | READY | 19 | 4 / 11 / 4 | 21% | 6 / 0 / 10 | — |
| On the 50 % line | Crisis 14 | THIN | READY | 11 | 1 / 8 / 2 | 18% | 5 / 0 / 8 | READY but **check**: E = 11 (small base) |
| GAP under the old metric | Prep 16 | GAP | THIN | 17 | 4 / 8 / 5 | 29% | 3 / 0 / 8 | Multi-decade force politics in closed habitats unproven; only 4 STRONG |
| GAP under the old metric | Prep 25 | GAP | THIN | 44 | 1 / 25 / 18 | 41% | 3 / 0 / 7 | Unknown outside biosphere durations; no multi-habitat analog; only 1 STRONG |
| GAP under the old metric | Crisis 11 | GAP | READY | 68 | 17 / 35 / 16 | 24% | 6 / 0 / 11 | — |
| GAP under the old metric | Crisis 19 | GAP | THIN | 32 | 4 / 18 / 10 | 31% | 4 / 1 / 9 | Unknown-biosphere duration items; consent / compulsion limits rest on tiebreak |
| GAP under the old metric | Crisis 20 | GAP | THIN | 34 | 3 / 20 / 11 | 32% | 2 / 0 / 6 | First-contact ethics and multi-habitat contact unproven; economic studies are PARTIAL transfers |

### 9.4 All chapters (after §9)

| Chapter | ready3 | Now | E | S / P / X | X share | Cap / flag |
|---|---|---|---|---|---|---|
| Prep 0 | READY | READY | 3 | 1 / 2 / 0 | 0% | — |
| Prep 1 | READY | READY | 3 | 1 / 2 / 0 | 0% | — |
| Prep 2 | READY | READY | 9 | 3 / 4 / 2 | 22% | — |
| Prep 3 | READY | READY | 23 | 2 / 17 / 4 | 17% | — |
| Prep 4 | THIN | THIN | 15 | 2 / 8 / 5 | 33% | — |
| Prep 5 | THIN | THIN | 11 | 0 / 11 / 0 | 0% | — |
| Prep 6 | READY | READY | 6 | 2 / 4 / 0 | 0% | — |
| Prep 7 | READY | READY | 48 | 11 / 36 / 1 | 2% | — |
| Prep 8 | READY | READY | 9 | 1 / 8 / 0 | 0% | — |
| Prep 9 | THIN | THIN | 20 | 4 / 8 / 8 | 40% | — |
| Prep 10 | READY | READY | 21 | 14 / 5 / 2 | 10% | — |
| Prep 11 | READY | READY | 19 | 7 / 11 / 1 | 5% | — |
| Prep 12 | THIN | READY | 64 | 14 / 35 / 15 | 23% | — |
| Prep 13 | READY | READY | 9 | 2 / 6 / 1 | 11% | — |
| Prep 14 | READY | READY | 17 | 2 / 14 / 1 | 6% | — |
| Prep 15 | THIN | READY | 16 | 3 / 9 / 4 | 25% | — |
| Prep 16 | GAP | THIN | 17 | 4 / 8 / 5 | 29% | — |
| Prep 17 | READY | READY | 113 | 53 / 32 / 28 | 25% | — |
| Prep 18 | THIN | THIN | 12 | 4 / 6 / 2 | 17% | decision cap |
| Prep 19 | THIN | THIN | 37 | 17 / 10 / 10 | 27% | — |
| Prep 20 | READY | READY | 18 | 13 / 5 / 0 | 0% | — |
| Prep 21 | READY | READY | 95 | 54 / 35 / 6 | 6% | — |
| Prep 22 | THIN | READY | 88 | 40 / 26 / 22 | 25% | — |
| Prep 23 | READY | READY | 39 | 4 / 32 / 3 | 8% | — |
| Prep 24 | THIN | THIN | 63 | 14 / 33 / 16 | 25% | — |
| Prep 25 | GAP | THIN | 44 | 1 / 25 / 18 | 41% | — |
| Prep 26 | THIN | THIN | 22 | 1 / 12 / 9 | 41% | — |
| Prep 27 | THIN | THIN | 23 | 1 / 12 / 10 | 43% | — |
| Prep 28 | THIN | THIN | 5 | 0 / 5 / 0 | 0% | — |
| Crisis 0 | THIN | THIN | 15 | 5 / 6 / 4 | 27% | — |
| Crisis 1 | THIN | THIN | 29 | 5 / 15 / 9 | 31% | — |
| Crisis 2 | READY | READY | 3 | 1 / 2 / 0 | 0% | — |
| Crisis 3 | READY | READY | 6 | 2 / 3 / 1 | 17% | — |
| Crisis 4 | THIN | READY | 12 | 2 / 8 / 2 | 17% | — |
| Crisis 5 | THIN | READY | 27 | 17 / 6 / 4 | 15% | — |
| Crisis 6 | THIN | THIN | 47 | 12 / 18 / 17 | 36% | — |
| Crisis 7 | THIN | THIN | 16 | 1 / 9 / 6 | 38% | — |
| Crisis 8 | THIN | READY | 19 | 4 / 11 / 4 | 21% | — |
| Crisis 9 | THIN | THIN | 68 | 27 / 22 / 19 | 28% | — |
| Crisis 10 | READY | READY | 13 | 5 / 8 / 0 | 0% | — |
| Crisis 11 | GAP | READY | 68 | 17 / 35 / 16 | 24% | — |
| Crisis 12 | THIN | READY | 37 | 15 / 18 / 4 | 11% | — |
| Crisis 13 | READY | READY | 73 | 20 / 48 / 5 | 7% | — |
| Crisis 14 | THIN | READY | 11 | 1 / 8 / 2 | 18% | flag: E<12 |
| Crisis 15 | READY | READY | 49 | 12 / 28 / 9 | 18% | — |
| Crisis 16 | READY | READY | 7 | 2 / 5 / 0 | 0% | — |
| Crisis 17 | THIN | THIN | 12 | 3 / 4 / 5 | 42% | — |
| Crisis 18 | THIN | THIN | 8 | 3 / 4 / 1 | 12% | decision cap |
| Crisis 19 | GAP | THIN | 32 | 4 / 18 / 10 | 31% | — |
| Crisis 20 | GAP | THIN | 34 | 3 / 20 / 11 | 32% | — |
| Crisis 21 | THIN | THIN | 12 | 0 / 8 / 4 | 33% | — |
| Crisis 22 | THIN | THIN | 22 | 9 / 6 / 7 | 32% | — |
| Crisis 23 | THIN | THIN | 11 | 1 / 7 / 3 | 27% | — |
| Crisis 24 | THIN | THIN | 27 | 7 / 13 / 7 | 26% | — |
| Crisis 25 | THIN | READY | 6 | 2 / 4 / 0 | 0% | flag: E<12 |
| Crisis 26 | READY | READY | 12 | 6 / 6 / 0 | 0% | — |

### 9.4b Note (2026-10-09, Phase 6)

[`phase6-long-term-coverage-gaps.md`](../analyses/phase6-long-term-coverage-gaps.md) is added to the readiness EXCL list: it lists what is missing, not evidence for existing decisions (including it would have lifted Crisis 24 to READY on item count alone). Counts unchanged: 32 / 24 / 0.

### 9.5 Remaining tiebreaks

Span of control ≈1:5 (no optimum found, NR-14); detainee observation interval (no study); unknown-agent hold length (no study possible; QE-10 envelope only); post-reopen surveillance ≥6 months (Ebola-only data, GO-50); 2 h break spacing inside the ≤4 h evidence bound. Replaced: relief timing (in part, NR-11 / NR-12) and prolonged-grief screening timing (NR-13).

## 10. Update 2026-10-09 — new chapters added ([`phase6-new-chapters-jots.md`](../research-log/phase6-new-chapters-jots.md))

*User decision 2026-10-09 "Add all suggestions" (register P0-28 / P0-28a). Method unchanged from §9: `ready4.py` (precedent excluded; precedent-only decisions = SPECULATIVE; [`phase6-long-term-coverage-gaps.md`](../analyses/phase6-long-term-coverage-gaps.md) still excluded as a gap analysis) → `dec.py` (outcome-ID regex now also matches **NX** and **LG**) → `ready5.py` (decision cap ≥1/3 tiebreak + precedent-only key rules; small-base flag E<12). Output `/tmp/audit/ready_p8.json`; comparison base `/tmp/audit/ready_p7_before.json`.*

### 10.1 Totals

| | READY | THIN | GAP | Chapters |
|---|---|---|---|---|
| §9 (before) | 32 | 24 | 0 | 56 |
| §10 existing chapters | 32 | 24 | 0 | 56 |
| §10 new chapters | 5 | 5 | 1 | 11 |
| **§10 total** | **37** | **29** | **1** | **67** |

### 10.2 New chapters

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

## 11. Update 2026-10-09 — daily-living sections ([`daily-living-sections-2026-10-09.md`](../research-log/daily-living-sections-2026-10-09.md))

*User decision 2026-10-09 (register [P0-30](../../04-decisions/register.md#p0-30)): add all daily-life placements with exhaustive outcome research. Same script and thresholds as §10 (`06-project-log/tools/readiness.py`). Tool change: DL-xx added to the outcome-ID lists (OUTID and OUTRX), as DS was before; no other chapter rating moved because of it (only chapters with new DL blocks changed).*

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
- NS-01: nasa.gov PDF now Rev F (approved 2026-07-14); row updated; prior text in [struck-text history](../struck-text-history.md).
- Links: 6,658 checked, 0 broken. Coverage: 0 old lines missing; register rows 97/97; 802 appendix IDs with rows.
- Still THIN after additions: Prep 4, Prep 34, Crisis 1, Crisis 7 (spec share 27–30 %).

## 12. Update 2026-10-09 — life-support build / fix integration (register [P0-31](../../04-decisions/register.md#p0-31))

*User decision 2026-10-09 (P0-31): integrate the power, water / air / waste, food and medicine tracks (build before sealing; operate & fix when sealed). Same script and thresholds as §10–§11. Tool change: LP-, LW-, LA-, LX-, LF-, LM-xx added to the outcome-ID lists in `readiness.py` (as DL was in §11). Research-log blocks were closed and given src markers; 68 blocks copied verbatim into chapters (99 copies). Conflicts settled as ER rows P0-31a–k.*

### 12.1 Totals

| | READY | THIN | GAP | Chapters |
|---|---|---|---|---|
| §11 (before) | 38 | 29 | 1 | 68 |
| **§12 total** | **41** | **26** | **1** | **68** |

Rating changes: Prep 9 THIN → READY; Prep 17 THIN → READY; Crisis 29 THIN → READY (decision cap cleared by outcome-cited key rules); Crisis 31 THIN → READY (same); Crisis 27 READY → THIN (food fault-table lines are mostly SPECULATIVE, spec 27 %). Crisis 30 stays GAP (spec 55 %).

### 12.2 Chapters changed

| Chapter | E (before → after) | S/P/X | Spec share | Rating | Key rules |
|---|---|---|---|---|---|
| Prep 6 | 16 → 172 | 43/99/30 | 17 % | READY → READY | uncited 4, outcome 10 |
| Prep 7 | 51 → 136 | 12/105/19 | 14 % | READY → READY | uncited 4, outcome 8 |
| Prep 8 | 9 → 78 | 3/62/13 | 17 % | READY → READY | uncited 4, outcome 7 |
| Prep 9 | 20 → 146 | 17/96/33 | 23 % | THIN → READY | uncited 5, outcome 8 |
| Prep 10 | 25 → 76 | 19/50/7 | 9 % | READY → READY | uncited 5, outcome 7 |
| Prep 11 | 33 → 34 | 13/20/1 | 3 % | READY → READY | outcome 6, uncited 4 |
| Prep 12 | 118 → 155 | 42/82/31 | 20 % | READY → READY | uncited 5, outcome 12 |
| Prep 17 | 119 → 125 | 58/36/31 | 25 % | THIN → READY | uncited 5, outcome 3 |
| Prep 18 | 13 → 39 | 6/30/3 | 8 % | THIN → THIN | uncited 4, tiebreak 4, outcome 1 |
| Prep 19 | 37 → 50 | 18/19/13 | 26 % | THIN → THIN | uncited 3, outcome 2 |
| Prep 22 | 95 → 110 | 45/40/25 | 23 % | READY → READY | uncited 4, outcome 7 |
| Prep 23 | 39 → 49 | 9/32/8 | 16 % | READY → READY | uncited 5, outcome 1 |
| Prep 29 | 18 → 20 | 5/11/4 | 20 % | READY → READY | outcome 7, tiebreak 1 |
| Prep 30 | 11 → 31 | 6/21/4 | 13 % | READY → READY | outcome 6 |
| Prep 31 | 9 → 18 | 0/11/7 | 39 % | THIN → THIN | outcome 4, tiebreak 1 |
| Prep 32 | 10 → 101 | 19/68/14 | 14 % | READY → READY | outcome 12, tiebreak 1 |
| Crisis 2 | 5 → 13 | 3/9/1 | 8 % | READY → READY | uncited 3, outcome 4 |
| Crisis 3 | 6 → 14 | 2/10/2 | 14 % | READY → READY | uncited 4, outcome 5 |
| Crisis 5 | 27 → 43 | 26/11/6 | 14 % | READY → READY | tiebreak 1, uncited 2, outcome 5 |
| Crisis 6 | 47 → 54 | 13/23/18 | 33 % | THIN → THIN | uncited 3, outcome 8 |
| Crisis 7 | 22 → 27 | 3/16/8 | 30 % | THIN → THIN | uncited 4, outcome 6, tiebreak 1 |
| Crisis 22 | 22 → 23 | 9/6/8 | 35 % | THIN → THIN | outcome 7, uncited 4 |
| Crisis 27 | 10 → 15 | 2/9/4 | 27 % | READY → THIN | tiebreak 1, outcome 7 |
| Crisis 29 | 6 → 33 | 2/23/8 | 24 % | THIN → READY | tiebreak 2, outcome 7 |
| Crisis 30 | 5 → 11 | 0/5/6 | 55 % | GAP → GAP | tiebreak 3, outcome 2 |
| Crisis 31 | 6 → 31 | 5/21/5 | 16 % | THIN → READY | outcome 5, tiebreak 1 |

### 12.3 Conflicts settled (ER rows, prior text kept)

- P0-31a water ≥5.3 L/person/day drink + food (BVAD 3.5 L = loop sizing only); potable reserve ≥90 days of 20 L.
- P0-31b food reserve ≥180 days of full rations (user decision; replaces E90 rations; C12 holds no rations).
- P0-31c food-light power one range ≈2–26 kW/person, plan ≈25 kW until measured.
- P0-31d CO₂ limits; P0-31e O₂ limits; P0-31f stored O₂ / candles and LiOH / lime ≥90 days.
- P0-31g LFP-only banks, H₂ alarm 0.4 % / isolate 1 %; P0-31h no combustion on habitat air; P0-31i urine / faeces times; P0-31j medicines (stockpile first; makeability table replaces the Prep 32 tiebreak); P0-31k crew RH 30–60 %.

### 12.4 Checks

- Quotes: power log 99 pass + 3 flagged, all 3 manual passes as recorded in the log (PDF column layout / dropped degree glyph; one document title). Water 61 / air 73 / waste 64 segments, 0 unmatched. Food + medicine 124 segments, 0 unmatched per cited ID (new per-ID checker). Chapter copies: 99 of 99 byte-identical to the research-log blocks.
- LP-54 re-checked against the live PNNL PDF; LP-38 against the corrected eceee proceedings PDF: both verified. LA-19 and LA-27 marked not quote-verified (not counted).
- Bibliography: 1,001 rows / 974 verified / 27 not counted (199 new rows AX–BA; 3 duplicate pairs; LP-01 authors corrected to the Rev2 authors).
- Links: 7,611 checked, 0 broken. Coverage: 0 old lines missing; register rows 97 / 97 (P0-31 rows are new, old rows untouched); struck lines 184 / 184 kept; 1,001 appendix IDs with rows.
- Tiebreak counts: tiebreaks.md updated for 21 changed chapters + 7 register rows; "Mission tiebreaks in current defaults" counts corrected in 18 chapters (3 of them — Prep 4, 15, 20 — were stale from the P0-30 pass).
- Still THIN / GAP among the life-support chapters: Crisis 27, Crisis 30 (GAP), Crisis 6, Crisis 7, Prep 18, Prep 19, Prep 31, Prep 33.
