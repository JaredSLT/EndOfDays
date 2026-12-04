# Research jot notes (2)
### Build before sealing — life-support research (P0-31)

#### From [`life-support-food-medicine-2026-10-09-food.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-food.md)

<!-- src: life-support-food-medicine-2026-10-09-food.md L252 | applies: Prep 23; Prep 9; Prep 17 | skip: 0 -->
<a id="src-lsfm-food-seeds-reserve"></a>

##### Prep 17 §17.6 / Prep 23 §23.2 — Seed longevity and reserve sizing [T/S]

###### Evidence

- **LF-38** Solberg et al. 2020 (systematic review): "under ambient conditions, half-life is short, from 5 to 10 years, while under more optimal conditions, which for orthodox seeds is at low humidity and low temperature, half-life is more in the 40-60 years range" — STRONG
- **LF-38** Solberg 2020: "cereal rye, onion, garden lettuce, pepper, and some of the forage grasses are more short-lived" → regrow these first — STRONG
- **LF-39** Guzzon et al. 2021 (CIMMYT maize, ~48 years): germination "averaging 81.4 %" at −3 °C vs "averaging 92.1 %" at −15 °C — STRONG
- Re-cite LG-05 (Walters 2026) and Prep 17 §7 genebank standards — link, do not duplicate
- **LF-01** BVAD: potato 132 d is the longest staple cycle (above)
- **LF-04** Biosphere 2: pests "forced the use of alternative crops" → a real partial-loss event in a sealed system

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST store the seed archive dry and cold (freezer level where power allows); SHOULD keep a second archive at the coldest stable spot without power | LF-38, LF-39 | STRONG |
| 2 | MUST grow out and re-save short-lived seed (lettuce, onion, pepper, rye) on a short cycle; test germination of every lot yearly | LF-38 | STRONG |
| 3 | MUST size the food reserve to: decontamination time + replant + the longest staple cycle (≈132 d) + harvest/processing → ≥ 180 days of full rations independent of crops | LF-01 | MISSION TIEBREAK — SPECULATIVE; applied by user decision P0-31b 2026-10-09: replaces the 90-day ration figure (E90) for food in Prep 9 and Prep 23; sits inside the Prep 23 12-month consumable bridge, which holds no rations (*prior: FLAG — exceeds Prep 9/23 E90*) |
| 4 | SHOULD hold a fast-crop seed kit (lettuce, radish, sprouts) sized for 3 full replantings | LF-01 | SPECULATIVE |
<!-- /src -->

### Operate & fix — emergencies research (P0-32)

#### From [`emergencies-B-biomedical-2026-10-09-part1-infection.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part1-infection.md)

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L92 | applies: Crisis 6; Prep 23 | skip: 0 -->
<a id="src-eb-b1-4"></a>

##### B1.4 PPE supply and reuse — infectious outbreak (shared air)

- **Evidence**
  - EB2-16 Verbeek 2020 (Cochrane, 24 studies): "In simulation studies, median contamination rates were 25% for the intervention and 67% for the control groups." Better doffing: "following CDC doffing guidance, a one-step glove and gown removal, double-gloving, spoken instructions during doffing, and using glove disinfection may reduce contamination"; "Face-to-face training in PPE use may reduce errors more than folder-based training." Certainty low to very low — PARTIAL. (Existing GO-14 feedback-practice rule stays; this adds spoken doffing instructions and double gloves.)
  - EB2-16: "Extra sanitation of gloves before doffing with quaternary ammonium or bleach may decrease contamination, but not alcohol-based hand rub."
  - EB2-17 Fischer 2020: "N95 respirators can be decontaminated and reused, but the integrity of respirator fit and seal must be maintained." — PARTIAL (lab study; abstract does not give which methods; methods table to be read in full text — gap).
  - EB2-18 MacIntyre 2015 (cluster RCT, 1,607 health workers): "the rate of ILI statistically significantly higher in the cloth mask arm (relative risk (RR)=13.00"; "Penetration of cloth masks by particles was almost 97% and medical masks 44%"; "cloth masks should not be recommended for HCWs, particularly in high-risk situations" — STRONG (RCT).
- **Defaults (proposed)**
  - Carers of infectious patients use fitted respirators (N95/FFP2 or better), not cloth. Cloth masks only for well people in low-risk settings when stock runs out (EB2-18).
  - Reuse: label each respirator to one person; rotate ≥ 3 per person (rest period; MISSION TIEBREAK — rotation number SPECULATIVE); discard if strap, nose clip, seal or fit check fails (EB2-17). No reuse after a splash or a contaminating procedure.
  - Reusable elastomeric respirators and washable gowns are the long-horizon answer, because disposables run out — MISSION TIEBREAK (no outcome study found for indefinite isolation).
  - A trained 'doffing buddy' reads the steps aloud for every doffing (EB2-16 spoken instruction).
- **Stock sizing (MISSION TIEBREAK, cautious end):** stock for at least 2 full outbreaks per 10 years. One outbreak = 2 carers per sick person per shift × 3 shifts × 14 days per case wave × an attack rate of 72 % of the population. Observed attack rates run from 26.6 % (EB2-11) through 42 % (EB2-12) to 72 % (EB2-03); the cautious end is 72 % (P0-29a). Prep 23 to turn this into counts per person.
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L172 | applies: Crisis 6; Prep 7; Prep 23 | skip: 0 -->
<a id="src-eb-b1-9"></a>

##### B1.9 Defaults (proposed) — infectious outbreak (shared air)

| # | Default | Evidence | Label |
|---|---|---|---|
| B1-1 | **MUST** treat ≥2 linked febrile, respiratory or gastrointestinal cases within 72 h as an outbreak and start isolation, contact listing and the line list in the first hour, without waiting for proof | EB2-09, EB2-11, EB2-03 | STRONG (silent spread); timing MISSION TIEBREAK — SPECULATIVE |
| B1-2 | **MUST** keep fans, filters and UV running during an outbreak and give them the same power tier as CO₂ removal | EB2-03, EB2-02, EB2-06 | PARTIAL; power tier MISSION TIEBREAK — SPECULATIVE |
| B1-3 | **MUST NOT** use CO₂ level as a measure of infection risk in a sealed habitat | EB2-04 (method assumes outdoor dilution) | SPECULATIVE (reasoned) |
| B1-4 | **MUST** build a dedicated isolation room with HEPA exhaust before sealing; **SHOULD** be able to build an expedient HEPA + curtain zone in ≤ 3 h | EB2-07, EB2-02 | PARTIAL |
| B1-5 | **SHOULD** fit upper-room UV with mixing fans in clinic, isolation room and shared rooms | EB2-06 | STRONG (TB ward) |
| B1-6 | **SHOULD** mask the source patient and all people in the affected zone; portable HEPA close to the patient | EB2-08 | PARTIAL |
| B1-7 | **MUST** give carers fitted respirators, not cloth masks | EB2-18 | STRONG against cloth masks (RCT); respirator over medical mask = MISSION TIEBREAK (cautious) |
| B1-8 | **MAY** reuse respirators per person with rotation and a fit/seal check; **MUST** discard on failed fit or contamination | EB2-17 | PARTIAL; rotation number MISSION TIEBREAK — SPECULATIVE |
| B1-9 | **SHOULD** use a doffing buddy reading the steps aloud, and double gloves, for infectious care | EB2-16 | PARTIAL (low certainty) |
| B1-10 | **MUST** split the medical team across separate air zones during an outbreak | Kasper confined-space finding EB2-11; B8 | MISSION TIEBREAK — SPECULATIVE |
| B1-11 | **MUST** plan outbreak severity for all age groups after long isolation | EB2-15, GO-27, GO-28 | PARTIAL |
| B1-12 | **MUST** run the 9-step outbreak investigation in parallel with control | EB2-19 | PARTIAL (process) |
| B1-13 | **MUST** stock PPE for ≥2 full outbreaks per 10 years at a 72 % attack rate (cautious end of 26.6–72 %) (*P0-32g 2026-10-09: adopted as the floor of the single PPE inventory; entry / reopen / fission draws on top*) | EB2-12, EB2-03, EB2-11 ranges | MISSION TIEBREAK — SPECULATIVE |
| B1-14 | **SHOULD** change main-loop filters (in PPE) and rest cohort spaces after an outbreak before reuse | EB2-10 | PARTIAL |
<!-- /src -->

#### From [`emergencies-B-biomedical-2026-10-09-part4-mould-pest.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part4-mould-pest.md)

<!-- src: emergencies-B-biomedical-2026-10-09-part4-mould-pest.md L188 | applies: Crisis 7; Prep 9; Prep 23 | skip: 0 -->
<a id="src-eb-b10-8"></a>

##### B10.8 Defaults (proposed) — pests in food stores

| # | Default | Evidence | Label |
|---|---|---|---|
| B10-1 | **MUST** store dry food in hermetic, pest-proof containers in separate lots | EB2-80 | PARTIAL |
| B10-2 | **SHOULD** treat infested or incoming dry food at <2 % O₂ for ≥15 days | EB2-81 | PARTIAL (one species) |
| B10-3 | **MUST NOT** use phosphine or any toxic fumigant inside the sealed envelope | EB2-84 | PARTIAL (case) + MISSION TIEBREAK |
| B10-4 | **MUST** keep a sanitation schedule for food stores | EB2-82 | PARTIAL |
| B10-5 | **MUST** clean rodent-contaminated areas wet, with respirator and gloves; no dry sweeping | EB2-83 (title) | PARTIAL / SPECULATIVE |
| B10-6 | **MUST** link any significant food-store loss to the Crisis 7 calorie triggers | — | MISSION TIEBREAK |
<!-- /src -->

