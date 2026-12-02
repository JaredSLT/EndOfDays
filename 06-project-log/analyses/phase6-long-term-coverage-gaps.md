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
| R1 | Human population genetics (founder size, inbreeding, gene flow) | COVERED | P0-1a; Prep 17; [`phase3-flag-resolutions.md`](../research-log/phase3-flag-resolutions.md); [`phase3-gapfill-genetics-policy.md`](../research-log/phase3-gapfill-genetics-policy.md) | Deep: band network = genetic unit; migrant per generation; ΔF warning | PG-08, LG-15 |
| R2 | Circadian lighting and timekeeping | COVERED | P0-18; Prep 11; Crisis 16; [`phase1-quiet-hours-lighting-schedule.md`](../../05-tools-templates/quiet-hours-lighting-schedule.md) | Deep for adults; no data on lifelong / born-in exposure | — |
| R3 | Air / water / thermal life-support baseline | COVERED | Prep 7, 8, 11; Crisis 3; P0-19, P0-23, P0-25d | Deep (ECLSS-style, dissimilar redundancy) | — |
| R4 | Entry quarantine against imported disease | COVERED | P0-25c..25h; Crisis 6, 19, 24; Prep 25, 27 | Deep for entry; see R17 for immunity loss | GO-28, GO-31 |
| R5 | Crop pests and plant disease in closed agriculture | PART | Prep 10 (habitat pest / mould); Prep 9 | No plant-health chapter, no crop-diversity or plant-quarantine rule | LG-02, LG-03 |
| R6 | Obstetric surgery and neonatal care (caesarean capacity) | PART | Prep 12.6 "obstetrics basics"; [`phase1-bom-starters.md`](../../05-tools-templates/bom-starters.md) delivery kit | Kit + emergency lead only; no caesarean, anaesthesia, blood or neonatal resuscitation capability | LG-01 |
| R7 | Energy-source lifetime and degradation | MISSING | Prep 6 covers redundancy and degrade tiers only | No asset life, degradation rate or replacement plan | LG-08 |
| R8 | Element closure: N, P, K, iodine, trace elements; mass balance | PART | Prep 9.3 "full nutrient recycle doctrine" | Doctrine only; no mass balance, loss rates or make-up reserves | LG-06, LG-07 |
| R9 | Manufacturing / repair / industrial base | MISSING | Prep 5 BOM; Prep 23 stockpile; [`phase3-gapfill-stockpile-mtbf.md`](../research-log/phase3-gapfill-stockpile-mtbf.md) | Spares stock + ≥1-yr bridge only; no capacity to make parts | LG-09, LG-10 |
| R10 | Pharmaceutical production and essential-medicine continuity | MISSING | Prep 12 pharmacy stock; P0-7a (no discard on date; test lots) | Stock + testing only; no production, no priority list | LG-11, LG-12, LG-13, NR-01 |
| R11 | Structural and materials ageing (fatigue, corrosion, seals, leaks) | MISSING | Prep 4 site checklists; [`phase3-gapfill-aging-seals-ink-microfilm.md`](../research-log/phase3-gapfill-aging-seals-ink-microfilm.md) (archive media only) | No structure inspection, leak-rate trending or design-life register | LG-09 |
| R12 | Crop genetic erosion and seed viability / regeneration | PART | Prep 9.5, Prep 17.1; [`phase1-bom-starters.md`](../../05-tools-templates/bom-starters.md) germplasm vault | Vault exists; no viability testing or regeneration cycle | LG-05 |
| R13 | Demographic stability, age structure, dependency ratio | PART | P0-1 bands; Prep 26 / Crisis 21 fission | No age-structure model or birth planning against founder-cohort ageing | LG-15, PG-08 |
| R14 | Knowledge transmission and skill retention across generations | PART | Prep 14 education; Prep 21 handbook format; Prep 22 training; Prep 3 skill matrices | Strong on training and media; no generational skill-loss model | LG-19, LG-20, EB-25 |
| R15 | Gravity effects on development and reproduction | PART | P0-2; [`phase3-gapfill-partial-g.md`](../research-log/phase3-gapfill-partial-g.md); [`phase1-gravity-branch-callouts.md`](../../05-tools-templates/gravity-branch-callouts.md) | Conditional callouts; no reproduction / development data (only relevant off ≈1 g) | existing partial-g rows |
| R16 | Mutation load (and germline radiation where unshielded) | MISSING | Two mentions in [`phase3-gapfill-genetics-policy.md`](../research-log/phase3-gapfill-genetics-policy.md) | No monitoring or medical-load planning | LG-18 |
| R17 | Immunity loss in an isolated population; vaccines | PART | Entry quarantine (R4) | No immunisation stock or plan before contact / reopen | LG-14, LG-23, GO-31 |
| R18 | Pollination | MISSING | Two mentions in [`phase3-gapfill-genetics-policy.md`](../research-log/phase3-gapfill-genetics-policy.md) | No crop-selection or pollination plan | LG-04 |
| R19 | Eldercare and dementia | PART | Crisis 12 long-term care (care-hours, P0-16b/16c) | No dementia planning; founders age as one cohort | LG-16 |
| R20 | Dental care (prevention, restorative, prosthetic) | PART | Prep 12.6 dental emergency kit; P0-22a dental records | Emergency extraction only | LG-17 |
| R21 | Trace-contaminant and toxin build-up (VOCs, N₂O, ethylene, metals) | PART | Prep 7 monitor stack; [`phase2-life-support-jot-notes.md`](../research-log/phase2-life-support-jot-notes.md) | Monitoring only; no long-term accumulation trending or sinks | LG-03 |
| R22 | Microbial ecology and drift (human, built environment) | MISSING | Bio2 soil-respiration notes only | No monitoring plan | LG-22 |
| R23 | Psychology of being born into confinement | PART | [`phase3-gapfill-child-outcomes-isolation.md`](../research-log/phase3-gapfill-child-outcomes-isolation.md); Crisis 13; Crisis 15 | Short-isolation child data only; no born-in data exist | none found |
| R24 | Language drift (handbook readability) | MISSING | Tear sheet: English core + translation | No controlled vocabulary or re-translation cycle | LG-21 |
| R25 | Cultural and mission drift | MISSING | Prep 1 locked mission; Crisis 23 revision | No drift monitoring; no study found | none found |
| R26 | Animal genetic stock redundancy | PART | Prep 18 (production first, optional) | No breeding-stock size rule | none found |
| R27 | Soil health | PART | [`phase3-gapfill-bio2-oxygen.md`](../research-log/phase3-gapfill-bio2-oxygen.md) (soil carbon = O₂ liability) | O₂ angle only; fold into R8 | CE family |

---

## 2. Evidence notes (quotes verbatim; one bullet per new source)

### 2.1 Food system (R5, R8, R12, R18, R21, R27)

- **LG-02** Savary 2019 (expert assessment, 137 pathogens and pests, 5 crops): global yield losses "wheat (21.5% (10.1-28.1%)), rice (30.0% (24.6-40.9%)), maize (22.5% (19.5-41.1%)), potato (17.2% (8.1-21.0%)) and soybean (21.4% (11.0-32.4%))". → plant health is a standing food-security load (Prep 9, Prep 10) — PARTIAL (expert-based, open agriculture).
- **LG-03** Allen 2003 (Biosphere 2 review): "Closed ecological systems have different temporal biogeochemical cycling and ranges of atmospheric components because of their smaller reservoirs of air, water and soil, and higher concentration of biomass"; tracked "trace gases such as nitrous oxide and ethylene"; "much was learned about managing a wide variety of crops using non-chemical means of pest and disease control". → small reservoirs speed up accumulation; closed agriculture needs non-chemical crop protection (Prep 7, Prep 9, Prep 10) — PARTIAL (one facility).
- **LG-04** Klein 2007 (review, primary data from 200 countries): "fruit, vegetable or seed production from 87 of the leading global food crops is dependent upon animal pollination, while 28 crops do not"; "60% of global production comes from crops that do not depend on animal pollination". → staples can be chosen pollinator-free; diet diversity needs a pollination plan (Prep 9) — STRONG.
- **LG-05** Walters 2026 (>100 species, seeds stored 28 ± 7 yr at −18 °C): "Viability and/or RIN was lower in the stored cohort than in the recently harvested cohort in most species"; "deterioration is detected mostly after severe mortality". → stored seed ages even frozen; viability must be tested and stock regrown (Prep 9, Prep 17) — PARTIAL.
- **LG-06** Liu 2021 (review of bioregenerative life support): "China's 'Lunar Palace 365' experiment realized Earth-based closed human survival for a year, with a material closure of >98%". → the best demonstrated closure is one year and still leaks ~2 %; over decades losses compound (inference) → mass balance + make-up reserves (Prep 9) — PARTIAL.
- **LG-07** Zimmermann 2008 (review): "Iodine deficiency is the most common cause of preventable mental impairment worldwide". → trace elements lost from a closed loop harm the next generation's development (Prep 9) — STRONG.

### 2.2 Hardware, energy, manufacturing (R7, R9, R11)

- **LG-08** Jordan & Kurtz 2013 (review, ≈2000 field degradation rates): "a mean of 0.8%/year and a median of 0.5%/year"; "78% of all data, are below a rate of 1%/year". → power output falls every year; capacity must be planned for asset age and replacement (Prep 6) — STRONG.
- **LG-09** NASA OIG 2024 (IG-24-020, ISS at ≈25 years): "On-going cracks and air leaks in the Service Module Transfer Tunnel are a top safety risk"; "in April 2024 NASA identified an increase in the leak rate to its highest level to date"; "upgrades of key replaceable parts may be more difficult to acquire as suppliers decrease or cease production". → the best-maintained habitat shows ageing structure and part scarcity even with resupply (Prep 4, Prep 5, Prep 23) — PARTIAL (one station; audit data, not a rule).
- **LG-10** Metzger 2013 (model, space-industry bootstrapping): "bootstrapping can be achieved with as little as 12 metric tons (MT) landed on the Moon during a period of about 20 years"; strategy "begins with a sub-replicating system and evolves it toward full self-sustainability (full closure) via an in situ technology spiral"; "further analysis is needed". → a self-sustaining industrial base must be planned as a staged technology spiral (Prep 5, Prep 23) — SPECULATIVE (model; robotic, not demonstrated).

### 2.3 Medicine and population health (R6, R10, R16, R17, R19, R20)

- **LG-01** Molina 2015 (194 countries, ecological): caesarean rates "up to 19.1 per 100 live births … and 19.4 per 100 live births … were inversely correlated with maternal mortality ratio … and neonatal mortality rate"; "Higher cesarean delivery rates were not correlated with maternal or neonatal mortality". → about 1 birth in 5–10 needs surgical capacity to keep mothers and newborns alive (Prep 12, Crisis 5) — PARTIAL (ecological).
- **LG-11** Du 2011 (35 formulations, 28 months on ISS vs ground): "nine medications from the ISS and 17 from the ground met the United States Pharmacopeia (USP) acceptance criteria for API content after 28 months"; "The number of medications failing API requirement increased as a function of time in space, independent of expiration date". → stock decays; continuity needs production or a renewable supply (Prep 12) — PARTIAL.
- **LG-12** WHO 2023 news release (data list only): "The recommended changes bring the total number of medicines on the EML and EMLc to 502 and 361, respectively". → scale of a full essential-medicine set; used to size scope only, not as a basis for rules (Prep 12) — PARTIAL (expert-selected list).
- **LG-13** Adamo 2016 (demonstration): a "refrigerator-sized" continuous-flow system "produces sufficient quantities per day to supply hundreds to thousands of oral or topical liquid doses of diphenhydramine hydrochloride, lidocaine hydrochloride, diazepam, and fluoxetine hydrochloride that meet U.S. Pharmacopeia standards". → small-scale synthesis of some medicines is technically possible but needs feedstocks and skills (Prep 12) — PARTIAL (4 drugs, lab demonstration).
- **LG-18** Lynch 2016 (review): relaxed selection gives "an expected genetic deterioration in the baseline human condition, potentially measurable on the timescale of a few generations"; "the price will have to be covered by further investment in various forms of medical intervention". → medical load rises over generations (Prep 17, Prep 12) — PARTIAL (theory).
- **LG-14** Stride 2008 (historical review, St Kilda): islanders "suffered from outbreaks of a respiratory tract infection known as the boat cough every time strangers visited their isolated community"; likely "rhinovirus". → isolation removes immunity even to mild agents; every contact brings outbreaks (Prep 27, Crisis 19, Crisis 24) — PARTIAL (historical).
- **LG-23** Keeling & Grenfell 1997 (model): "the critical community size below which infections like measles do not persist". → small habitats lose endemic infections, so cohorts grow up non-immune (Prep 27, Crisis 24) — PARTIAL (no number in the abstract).
- **LG-16** Prince 2013 (systematic review): dementia prevalence for those aged ≥60 "5%-7% in most world regions". → a founder cohort entering old age together brings a dementia-care load within one generation (Crisis 12) — STRONG.
- **LG-17** Kassebaum 2015 (systematic review): "untreated caries in permanent teeth was the most prevalent condition worldwide, affecting 2.4 billion people"; peaks "at ages 6, 25, and 70 y". → dental care is continuous, not just emergency (Prep 12) — STRONG.

### 2.4 Culture, knowledge, language, microbes (R14, R22, R24)

- **LG-19** Derex 2013 (experiment): "players in larger groups maintained higher cultural complexity"; "when group size increases, cultural knowledge is less deteriorated". → small populations lose skills across generations (Prep 14, Prep 22, Prep 3) — PARTIAL (laboratory game).
- **LG-20** Vaesen 2016 (counter-analysis): population-size models "only support a relationship between demography and culture in implausible conditions" and "conflict with the available archaeological and ethnographic evidence". → the size–skill link is contested; plan for skill loss without assuming a threshold (Prep 14) — PARTIAL.
- **LG-21** Atkinson 2008 (three language families): "10 to 33% of the overall vocabulary differences among these languages arose from rapid bursts of change associated with language-splitting events". → fission speeds language change; the handbook must stay readable across daughter habitats (Prep 21, Prep 26) — PARTIAL.
- **LG-22** Klos 2023 (systematic review, isolation ≥28 days): "inconsistent shifts in abundance of 40 different genera"; "the heterogeneity of studies was high"; the gut ecosystem "returned to baseline levels following exposure". → short isolation alters gut microbes but evidence is inconsistent; no multi-generational data (Prep 10, Prep 12) — PARTIAL.
- **LG-15** Smith 2014 (population-genetics review and modelling): "a properly screened and age- and sex-structured total founding population (Nc) of anywhere from roughly 14,000 to 44,000 people would be sufficient to survive such journeys in good health". → age and sex structure, not just headcount, sets viability; contrasts with PG-08 (98) and the corpus's band network (Prep 3, Prep 26) — PARTIAL (model).

Re-cited (no new rows): **PG-08** Marin & Beluffi 2018 (98 crew under strict breeding rules); **GO-31** Walker 2015 (contact epidemics, mortality falls with time since contact and with immediate care); **GO-28** Warshauer 1989 (newcomers import colds); **EB-25** Kline & Boyd 2010 (population size and tool complexity); **NR-01** Lyon 2006 (shelf life variable).

---

## 3. Searched and not found (stated, not invented)

- Psychology of people born into permanent confinement: no study exists; only short-isolation child data (already in corpus).
- Cultural / mission drift in sealed communities: no outcome study found.
- Breeding-stock size for small livestock populations in closed systems: only breed-level inbreeding studies (not used).
- Seed-regeneration population size and drift in genebanks: PubMed search returned nothing usable.
- Pollinator loss in Biosphere 2: Cohen & Tilman 1996 (*Science*, PMID 8966587) has no abstract in PubMed → not quoted.
- Measles critical community size number: Black 1966 (PMID 5965486) has no abstract → not quoted.

---

## 4. Ranking rule (explicit) and ranked gaps

**Rule (lexicographic; status words COVERED / PART / MISSING are coverage states, not evidence labels):** rank by **(1) Consequence** if unaddressed (3 = can kill many or end the population: life support, food, reproduction; 2 = serious chronic harm or capability loss, not by itself fatal to the population; 1 = quality / efficiency), then **(2) Speed** (3 = days to the first year; 2 = years to one generation ≈30 yr; 1 = several generations), then **(3) Evidence** that it matters (3 / 2 / 1 for the strongest supporting source in §2), then **(4) MISSING before PART**. Remaining ties share a rank. COVERED items are not ranked.

| Rank | Gap | Status | C | S | E | One-line why | Source |
|---|---|---|---|---|---|---|---|
| 1 | Crop pests and plant disease (R5) | PART | 3 | 3 | 2 | One outbreak in a few-crop system can cut 20–30 % of a harvest in a season | LG-02, LG-03 |
| 1 | Obstetric surgery + neonatal care (R6) | PART | 3 | 3 | 2 | ~1 birth in 5–10 needs a caesarean to keep mothers and babies alive; births start in year 1 | LG-01 |
| 3 | Energy-source lifetime (R7) | MISSING | 3 | 2 | 3 | Power output falls ~0.5–0.8 %/yr and equipment wears out; power is life support | LG-08 |
| 4 | Element closure / mass balance (R8) | PART | 3 | 2 | 3 | Best closure shown is >98 % for one year; lost iodine and trace elements damage child development | LG-06, LG-07 |
| 5 | Manufacturing / industrial base (R9) | MISSING | 3 | 2 | 2 | Spares run out; even ISS faces part scarcity; no capacity to make parts | LG-09, LG-10 |
| 5 | Pharmaceutical production (R10) | MISSING | 3 | 2 | 2 | Medicine stock fails potency over time; 502 essential medicines, almost none made in-habitat | LG-11, LG-12, LG-13 |
| 5 | Structural / materials ageing (R11) | MISSING | 3 | 2 | 2 | Cracks and rising leak rates appear at ~25 years even on the best-maintained habitat | LG-09 |
| 8 | Crop genetic erosion / seed viability (R12) | PART | 3 | 2 | 2 | Frozen seed still loses viability over ~30 years; loss is seen only after severe mortality | LG-05 |
| 8 | Demography / age structure (R13) | PART | 3 | 2 | 2 | Viability depends on age and sex structure; founders age as one cohort | LG-15, PG-08 |
| 8 | Knowledge / skill transmission (R14) | PART | 3 | 2 | 2 | Small groups lose skills across generations (link contested) | LG-19, LG-20, EB-25 |
| 8 | Immunity loss / vaccines (R17) | PART | 3 | 2 | 2 | Isolated people get outbreaks at every contact; small groups lose endemic immunity | LG-14, LG-23, GO-31 |
| 8 | Gravity: development + reproduction (R15; only off ≈1 g) | PART | 3 | 2 | 2 | Conditional; no human reproduction data in partial g | existing partial-g rows |
| 13 | Mutation load (R16) | MISSING | 3 | 1 | 2 | Relaxed selection raises inherited disease over a few generations | LG-18 |
| 14 | Pollination (R18) | MISSING | 2 | 3 | 3 | 87 leading crops need animal pollination; staples do not | LG-04 |
| 15 | Eldercare / dementia (R19) | PART | 2 | 2 | 3 | 5–7 % of over-60s have dementia; whole founder cohort ages together | LG-16 |
| 15 | Dental care beyond emergency (R20) | PART | 2 | 2 | 3 | Untreated caries is the most common condition on Earth | LG-17 |
| 17 | Trace-contaminant build-up (R21) | PART | 2 | 2 | 2 | Small reservoirs accelerate accumulation of gases such as N₂O and ethylene | LG-03 |
| 18 | Microbial ecology drift (R22) | MISSING | 2 | 2 | 2 | Isolation shifts gut microbes; evidence inconsistent, no long-term data | LG-22 |
| 19 | Born-in confinement psychology (R23) | PART | 2 | 2 | 1 | No data exist; only short-isolation child outcomes | — |
| 20 | Language drift (R24) | MISSING | 2 | 1 | 2 | Splits speed vocabulary change 10–33 %; handbook readability at risk after fission | LG-21 |
| 21 | Cultural / mission drift (R25) | MISSING | 2 | 1 | 1 | No study found | — |
| 22 | Animal genetic stock (R26) | PART | 1 | 1 | 1 | Animals optional in ed.1 | — |

R27 (soil health) is folded into R8.

---

## 5. Proposed outline additions (no register change; research each would need)

| # | Proposed chapter / section | Gaps | Research needed (outcome / scientific only) |
|---|---|---|---|
| A1 | **New Prep 29 — Plant health and crop biosecurity** (crop diversity floor, plant quarantine for new seed / cuttings, non-chemical crop protection, outbreak response) | R5, R18 | Closed-system crop disease outbreaks (Bio2, Lunar Palace, CELSS crop trials); crop-diversity vs loss studies; hydroponic pathogen spread data; self- vs animal-pollinated staple selection |
| A2 | **Prep 12.7 + Crisis 5 — Obstetric surgery and neonatal care** (caesarean capability, anaesthesia, transfusion / blood, neonatal resuscitation, competence gates) | R6 | Outcome data on non-specialist caesarean (task-sharing studies), neonatal resuscitation training trials, maternal mortality without surgical access |
| A3 | **Prep 6.5 — Energy asset life and replacement** (degradation register, battery calendar life, replacement or manufacture plan) | R7 | Field degradation data by technology (PV, wind, batteries, inverters, fuel cells); failure-rate data |
| A4 | **New Prep 30 — Element and mass-balance closure** (N, P, K, iodine, selenium, trace-element budgets; loss trending; make-up reserves; soil) | R8, R27 | Mass-balance results from MELiSSA, BIOS-3, Lunar Palace 365; trace-element deficiency outcome studies; recovery efficiency of nutrient-recycling processes |
| A5 | **New Prep 31 — Manufacturing, repair and the minimum industrial base** (machine shop, materials stock, technology spiral, repair-before-replace) | R9 | ISS / submarine / Antarctic maintenance and part-failure data; small-scale manufacturing capability studies; additive-manufacturing part reliability data |
| A6 | **New Prep 32 — Medicine continuity and production** (priority list scaled to population, shelf-life testing, small-scale synthesis, biologics such as insulin and oxytocin) | R10 | Stability data (SLEP, spaceflight); demonstrated small-scale synthesis; what can and cannot be made without industry |
| A7 | **New Prep 33 — Structure and equipment ageing** (inspection, non-destructive testing, leak-rate trending, design-life register) | R11 | ISS ageing data; structural fatigue / corrosion field data; seal and polymer ageing (extend the archive-media file) |
| A8 | **Prep 17.6 — Seed viability testing and regeneration cycle** | R12 | Genebank viability decline by species; regeneration population sizes and drift |
| A9 | **New Prep 34 — Demography and age structure** (birth planning against dependency spikes; founder-cohort ageing; band-network migration) | R13, R19 | Demographic models of small populations (Smith, HERITAGE); historical isolates (Tristan da Cunha, Pitcairn, Hutterites) outcome data |
| A10 | **Prep 14.x — Knowledge continuity across generations** (skill-loss audit, master–apprentice ratios, redundancy of rare skills) | R14 | Cultural-transmission experiments; apprenticeship outcome studies; skill-decay data (extend TD family) |
| A11 | **Prep 27 / Crisis 24 — Immunity planning before contact or reopen** (vaccine stock and cold chain, immunisation schedule, serology) | R17 | Virgin-soil outcomes; vaccine stability data; immunity waning in isolated communities |
| A12 | **Prep 17.7 — Mutation load and inherited-disease monitoring** | R16 | Mutation-rate and load studies; radiation dose if shielding is poor |
| A13 | **Crisis 12.x — Dementia and eldercare** | R19 | Dementia care outcome studies; carer burden data |
| A14 | **Prep 12.8 — Preventive and restorative dental programme** | R20 | Fluoride / hygiene programme outcomes; caries progression without care |
| A15 | **Prep 7.x — Long-term trace-contaminant trending and sinks** | R21 | Bio2 / ISS trace-gas time series; plant and filter sink performance |
| A16 | **Prep 10.x — Microbial ecology monitoring** | R22 | Built-environment and human microbiome studies in confinement |
| A17 | **Prep 21.x — Language stability** (controlled vocabulary, glossary, scheduled re-reading / re-translation) | R24 | Language-change rates; plain-language comprehension studies |
| A18 | **Prep 1 / Prep 13 — Born-in generation and mission continuity** | R23, R25 | No data exist → flagged as speculative until any isolate study is found |
| A19 | **Prep 18.x — Animal breeding-stock size** | R26 | Small-population livestock inbreeding data |

---

## 6. Bibliography (LG family; 23 rows / 23 verified)

| ID | Citation | URL | HTTP | Label |
|---|---|---|---|---|
| LG-01 | Molina G, Weiser TG, Lipsitz SR et al. 2015, "Relationship between cesarean delivery rate and maternal and neonatal mortality", *JAMA* 314(21):2263–70, PMID 26624825 | https://pubmed.ncbi.nlm.nih.gov/26624825/ | 200 | PARTIAL |
| LG-02 | Savary S, Willocquet L, Pethybridge SJ et al. 2019, "The global burden of pathogens and pests on major food crops", *Nat Ecol Evol* 3(3):430–9, PMID 30718852 | https://pubmed.ncbi.nlm.nih.gov/30718852/ | 200 | PARTIAL |
| LG-03 | Allen JP, Nelson M, Alling A 2003, "The legacy of Biosphere 2 for the study of biospherics and closed ecological systems", *Adv Space Res* 31(7):1629–39, PMID 14503500 | https://pubmed.ncbi.nlm.nih.gov/14503500/ | 200 | PARTIAL |
| LG-04 | Klein AM, Vaissière BE, Cane JH et al. 2007, "Importance of pollinators in changing landscapes for world crops", *Proc Biol Sci* 274(1608):303–13, PMID 17164193 | https://pubmed.ncbi.nlm.nih.gov/17164193/ | 200 | STRONG |
| LG-05 | Walters C, Heineman KD, Hill L et al. 2026, "Aging and longevity in decades-old genebanked seeds from U.S. endangered plant species", *Am J Bot* 113(3):e70169, PMID 41736378 | https://pubmed.ncbi.nlm.nih.gov/41736378/ | 200 | PARTIAL |
| LG-06 | Liu H, Yao Z, Fu Y, Feng J 2021, "Review of research into bioregenerative life support system(s) which can support humans living in space", *Life Sci Space Res* 31:113–20, PMID 34689943 | https://pubmed.ncbi.nlm.nih.gov/34689943/ | 200 | PARTIAL |
| LG-07 | Zimmermann MB, Jooste PL, Pandav CS 2008, "Iodine-deficiency disorders", *Lancet* 372(9645):1251–62, PMID 18676011 | https://pubmed.ncbi.nlm.nih.gov/18676011/ | 200 | STRONG |
| LG-08 | Jordan DC, Kurtz SR 2013, "Photovoltaic degradation rates — an analytical review", *Prog Photovolt* 21(1):12–29, DOI 10.1002/pip.1182 (NREL preprint read via UNT Digital Library) | https://digital.library.unt.edu/ark:/67531/metadc829954/m2/1/high_res_d/1045052.pdf | 200 | STRONG |
| LG-09 | NASA Office of Inspector General 2024, "NASA's Management of Risks to Sustaining ISS Operations through 2030", IG-24-020 (audit data) | https://oig.nasa.gov/wp-content/uploads/2024/09/ig-24-020.pdf | 200 | PARTIAL |
| LG-10 | Metzger PT, Muscatello A, Mueller RP, Mantovani J 2013, "Affordable, rapid bootstrapping of the space industry and solar system civilization", *J Aerosp Eng* 26(1):18–29, DOI 10.1061/(ASCE)AS.1943-5525.0000236; arXiv:1612.03238 | https://arxiv.org/abs/1612.03238 | 200 | SPECULATIVE |
| LG-11 | Du B, Daniels VR, Vaksman Z et al. 2011, "Evaluation of physical and chemical changes in pharmaceuticals flown on space missions", *AAPS J* 13(2):299–308, PMID 21479701 | https://pubmed.ncbi.nlm.nih.gov/21479701/ | 200 | PARTIAL |
| LG-12 | World Health Organization 2023, news release "WHO endorses landmark public health decisions on Essential Medicines for Multiple Sclerosis" (26 Jul 2023; EML 502 / EMLc 361) | https://www.who.int/news/item/26-07-2023-who-endorses-landmark-public-health-decisions-on-essential-medicines-for-multiple-sclerosis | 200 | PARTIAL |
| LG-13 | Adamo A, Beingessner RL, Behnam M et al. 2016, "On-demand continuous-flow production of pharmaceuticals in a compact, reconfigurable system", *Science* 352(6281):61–7, PMID 27034366 | https://pubmed.ncbi.nlm.nih.gov/27034366/ | 200 | PARTIAL |
| LG-14 | Stride P 2008, "The St Kilda boat cough under the microscope", *J R Coll Physicians Edinb* 38(3):272–9, PMID 19227604 | https://pubmed.ncbi.nlm.nih.gov/19227604/ | 200 | PARTIAL |
| LG-15 | Smith CM 2014, "Estimation of a genetically viable population for multigenerational interstellar voyaging: review and data for Project Hyperion", *Acta Astronaut* 97:16–29, DOI 10.1016/j.actaastro.2013.12.013 (author copy read) | https://pdf.stafforini.com/smith-2014-estimation-of-genetically.pdf | 200 | PARTIAL |
| LG-16 | Prince M, Bryce R, Albanese E et al. 2013, "The global prevalence of dementia: a systematic review and metaanalysis", *Alzheimers Dement* 9(1):63–75, PMID 23305823 | https://pubmed.ncbi.nlm.nih.gov/23305823/ | 200 | STRONG |
| LG-17 | Kassebaum NJ, Bernabé E, Dahiya M et al. 2015, "Global burden of untreated caries: a systematic review and metaregression", *J Dent Res* 94(5):650–8, PMID 25740856 | https://pubmed.ncbi.nlm.nih.gov/25740856/ | 200 | STRONG |
| LG-18 | Lynch M 2016, "Mutation and human exceptionalism: our future genetic load", *Genetics* 202(3):869–75, PMID 26953265 | https://pubmed.ncbi.nlm.nih.gov/26953265/ | 200 | PARTIAL |
| LG-19 | Derex M, Beugin MP, Godelle B, Raymond M 2013, "Experimental evidence for the influence of group size on cultural complexity", *Nature* 503(7476):389–91, PMID 24226775 | https://pubmed.ncbi.nlm.nih.gov/24226775/ | 200 | PARTIAL |
| LG-20 | Vaesen K, Collard M, Cosgrove R, Roebroeks W 2016, "Population size does not explain past changes in cultural complexity", *PNAS* 113(16):E2241–7, PMID 27044082 | https://pubmed.ncbi.nlm.nih.gov/27044082/ | 200 | PARTIAL |
| LG-21 | Atkinson QD, Meade A, Venditti C et al. 2008, "Languages evolve in punctuational bursts", *Science* 319(5863):588, PMID 18239118 | https://pubmed.ncbi.nlm.nih.gov/18239118/ | 200 | PARTIAL |
| LG-22 | Klos B, Steinbach C, Ketel J et al. 2023, "Effects of isolation and confinement on gastrointestinal microbiota — a systematic review", *Front Nutr* 10:1214016, PMID 37492598 | https://pubmed.ncbi.nlm.nih.gov/37492598/ | 200 | PARTIAL |
| LG-23 | Keeling MJ, Grenfell BT 1997, "Disease extinction and community size: modeling the persistence of measles", *Science* 275(5296):65–7, PMID 8974392 | https://pubmed.ncbi.nlm.nih.gov/8974392/ | 200 | PARTIAL |
