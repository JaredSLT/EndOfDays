# Phase 6 — Long-term (multi-generational) coverage gap analysis (2026-10-09)

*Moved verbatim 2026-10-09 (gap analysis; not decision evidence — excluded from readiness scoring as before).*


> **Question (user, 2026-10-09 3:32 PM):** what does the corpus not cover that indefinite, multi-generational life in a closed habitat with no resupply requires?
> **Scope:** outline + register + all `research/*.md`. **No register defaults changed** — this file lists gaps and proposed chapters / sections only.
> **Rules kept:** outcome or scientific evidence only (law, agency rules = precedent only); quotes verbatim from abstracts / paper pages; zero invented citations; STRONG / PARTIAL / SPECULATIVE labels on evidence bullets only (§2); jot notes; no external actions; hard topics = response and process only.
> **Readiness audit:** this file is excluded from the readiness count (`/tmp/audit/ready4.py` EXCL) — it shows what is missing, not evidence for existing decisions; counts stay 32 READY / 24 THIN / 0 GAP (audit §9).
> **Method:** (1) reference checklist built from the user's topic list; (2) corpus scan (`/tmp/p5/cov.py`, term counts per file) + reading the matching outline chapters; (3) one or more verified sources per requirement showing why it matters (new family **LG**, LG-01..LG-23; existing rows re-cited by ID); (4) ranking by the explicit rule in §4.

---

## 1. Reference checklist and coverage map

Status: **COVERED** = a chapter with key rules and evidence; **PART** (partly covered) = mentioned or kit-level only, no multi-generational method; **MISSING** = no chapter, section or rule. "Why it matters" IDs point to §2 / §6.

| # | Requirement (indefinite, closed, multi-generational) | Status | Where in the corpus | Depth / what is missing | Why it matters |
|---|---|---|---|---|---|
| R1 | Human population genetics (founder size, inbreeding, gene flow) | COVERED | P0-1a; Prep 17; [`phase3-flag-resolutions.md`](../../research-log/phase3-flag-resolutions.md); [`phase3-gapfill-genetics-policy.md`](../../research-log/phase3-gapfill-genetics-policy.md) | Deep: band network = genetic unit; migrant per generation; ΔF warning | PG-08, LG-15 |
| R2 | Circadian lighting and timekeeping | COVERED | P0-18; Prep 11; Crisis 16; [`phase1-quiet-hours-lighting-schedule.md`](../../../05-tools-templates/quiet-hours-lighting-schedule.md) | Deep for adults; no data on lifelong / born-in exposure | — |
| R3 | Air / water / thermal life-support baseline | COVERED | Prep 7, 8, 11; Crisis 3; P0-19, P0-23, P0-25d | Deep (ECLSS-style, dissimilar redundancy) | — |
| R4 | Entry quarantine against imported disease | COVERED | P0-25c..25h; Crisis 6, 19, 24; Prep 25, 27 | Deep for entry; see R17 for immunity loss | GO-28, GO-31 |
| R5 | Crop pests and plant disease in closed agriculture | PART | Prep 10 (habitat pest / mould); Prep 9 | No plant-health chapter, no crop-diversity or plant-quarantine rule | LG-02, LG-03 |
| R6 | Obstetric surgery and neonatal care (caesarean capacity) | PART | Prep 12.6 "obstetrics basics"; [`phase1-bom-starters.md`](../../../05-tools-templates/bom-starters.md) delivery kit | Kit + emergency lead only; no caesarean, anaesthesia, blood or neonatal resuscitation capability | LG-01 |
| R7 | Energy-source lifetime and degradation | MISSING | Prep 6 covers redundancy and degrade tiers only | No asset life, degradation rate or replacement plan | LG-08 |
| R8 | Element closure: N, P, K, iodine, trace elements; mass balance | PART | Prep 9.3 "full nutrient recycle doctrine" | Doctrine only; no mass balance, loss rates or make-up reserves | LG-06, LG-07 |
| R9 | Manufacturing / repair / industrial base | MISSING | Prep 5 BOM; Prep 23 stockpile; [`phase3-gapfill-stockpile-mtbf.md`](../../research-log/phase3-gapfill-stockpile-mtbf.md) | Spares stock + ≥1-yr bridge only; no capacity to make parts | LG-09, LG-10 |
| R10 | Pharmaceutical production and essential-medicine continuity | MISSING | Prep 12 pharmacy stock; P0-7a (no discard on date; test lots) | Stock + testing only; no production, no priority list | LG-11, LG-12, LG-13, NR-01 |
| R11 | Structural and materials ageing (fatigue, corrosion, seals, leaks) | MISSING | Prep 4 site checklists; [`phase3-gapfill-aging-seals-ink-microfilm.md`](../../research-log/phase3-gapfill-aging-seals-ink-microfilm.md) (archive media only) | No structure inspection, leak-rate trending or design-life register | LG-09 |
| R12 | Crop genetic erosion and seed viability / regeneration | PART | Prep 9.5, Prep 17.1; [`phase1-bom-starters.md`](../../../05-tools-templates/bom-starters.md) germplasm vault | Vault exists; no viability testing or regeneration cycle | LG-05 |
| R13 | Demographic stability, age structure, dependency ratio | PART | P0-1 bands; Prep 26 / Crisis 21 fission | No age-structure model or birth planning against founder-cohort ageing | LG-15, PG-08 |
| R14 | Knowledge transmission and skill retention across generations | PART | Prep 14 education; Prep 21 handbook format; Prep 22 training; Prep 3 skill matrices | Strong on training and media; no generational skill-loss model | LG-19, LG-20, EB-25 |
| R15 | Gravity effects on development and reproduction | PART | P0-2; [`phase3-gapfill-partial-g.md`](../../research-log/phase3-gapfill-partial-g.md); [`phase1-gravity-branch-callouts.md`](../../../05-tools-templates/gravity-branch-callouts.md) | Conditional callouts; no reproduction / development data (only relevant off ≈1 g) | existing partial-g rows |
| R16 | Mutation load (and germline radiation where unshielded) | MISSING | Two mentions in [`phase3-gapfill-genetics-policy.md`](../../research-log/phase3-gapfill-genetics-policy.md) | No monitoring or medical-load planning | LG-18 |
| R17 | Immunity loss in an isolated population; vaccines | PART | Entry quarantine (R4) | No immunisation stock or plan before contact / reopen | LG-14, LG-23, GO-31 |
| R18 | Pollination | MISSING | Two mentions in [`phase3-gapfill-genetics-policy.md`](../../research-log/phase3-gapfill-genetics-policy.md) | No crop-selection or pollination plan | LG-04 |
| R19 | Eldercare and dementia | PART | Crisis 12 long-term care (care-hours, P0-16b/16c) | No dementia planning; founders age as one cohort | LG-16 |
| R20 | Dental care (prevention, restorative, prosthetic) | PART | Prep 12.6 dental emergency kit; P0-22a dental records | Emergency extraction only | LG-17 |
| R21 | Trace-contaminant and toxin build-up (VOCs, N₂O, ethylene, metals) | PART | Prep 7 monitor stack; [`phase2-life-support-jot-notes.md`](../../research-log/phase2-life-support-jot-notes.md) | Monitoring only; no long-term accumulation trending or sinks | LG-03 |
| R22 | Microbial ecology and drift (human, built environment) | MISSING | Bio2 soil-respiration notes only | No monitoring plan | LG-22 |
| R23 | Psychology of being born into confinement | PART | [`phase3-gapfill-child-outcomes-isolation.md`](../../research-log/phase3-gapfill-child-outcomes-isolation.md); Crisis 13; Crisis 15 | Short-isolation child data only; no born-in data exist | none found |
| R24 | Language drift (handbook readability) | MISSING | Tear sheet: English core + translation | No controlled vocabulary or re-translation cycle | LG-21 |
| R25 | Cultural and mission drift | MISSING | Prep 1 locked mission; Crisis 23 revision | No drift monitoring; no study found | none found |
| R26 | Animal genetic stock redundancy | PART | Prep 18 (production first, optional) | No breeding-stock size rule | none found |
| R27 | Soil health | PART | [`phase3-gapfill-bio2-oxygen.md`](../../research-log/phase3-gapfill-bio2-oxygen.md) (soil carbon = O₂ liability) | O₂ angle only; fold into R8 | CE family |

---

## 2. Evidence notes (quotes verbatim; one bullet per new source)

### 2.1 Food system (R5, R8, R12, R18, R21, R27)

- **LG-02** Savary 2019 (expert assessment, 137 pathogens and pests, 5 crops): global yield losses "wheat (21.5% (10.1-28.1%)), rice (30.0% (24.6-40.9%)), maize (22.5% (19.5-41.1%)), potato (17.2% (8.1-21.0%)) and soybean (21.4% (11.0-32.4%))". → plant health is a standing food-security load (Prep 9, Prep 10) — PARTIAL (expert-based, open agriculture).
- **LG-03** Allen 2003 (Biosphere 2 review): "Closed ecological systems have different temporal biogeochemical cycling and ranges of atmospheric components because of their smaller reservoirs of air, water and soil, and higher concentration of biomass"; tracked "trace gases such as nitrous oxide and ethylene"; "much was learned about managing a wide variety of crops using non-chemical means of pest and disease control". → small reservoirs speed up accumulation; closed agriculture needs non-chemical crop protection (Prep 7, Prep 9, Prep 10) — PARTIAL (one facility).
- **LG-04** Klein 2007 (review, primary data from 200 countries): "fruit, vegetable or seed production from 87 of the leading global food crops is dependent upon animal pollination, while 28 crops do not"; "60% of global production comes from crops that do not depend on animal pollination". → staples can be chosen pollinator-free; diet diversity needs a pollination plan (Prep 9) — STRONG.
- **LG-05** Walters 2026 (>100 species, seeds stored 28 ± 7 yr at −18 °C): "Viability and/or RIN was lower in the stored cohort than in the recently harvested cohort in most species"; "deterioration is detected mostly after severe mortality". → stored seed ages even frozen; viability must be tested and stock regrown (Prep 9, Prep 17) — PARTIAL.
- **LG-06** Liu 2021 (review of bioregenerative life support): "China's 'Lunar Palace 365' experiment realized Earth-based closed human survival for a year, with a material closure of >98%". → the best demonstrated closure is one year and still leaks ~2 %; over decades losses compound (inference) → mass balance + make-up reserves (Prep 9) — PARTIAL.
- **LG-07** Zimmermann 2008 (review): "Iodine deficiency is the most common cause of preventable mental impairment worldwide". → trace elements lost from a closed loop harm the next generation's development (Prep 9) — STRONG.

