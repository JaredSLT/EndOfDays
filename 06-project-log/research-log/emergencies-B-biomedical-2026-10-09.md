# Emergencies track B — biological and medical emergencies (research log, 2026-10-09)

*Jot notes only. Research log, not chapter text; no existing wiki file was edited. Scope (user's words): "what happens when things go wrong and how best to fix the problem and keep people safe / the problem contained", for biological and medical emergencies in a sealed habitat of ~50–150 people with no outside help, no evacuation and no telemedicine. Medicine and hazards are kept at decision and process level: no step-by-step surgery, no synthesis.*

## 0. Conventions

- Tags: [E] everyone, [T] trained responder, [S] specialist/medic — as in [how to read](../../00-front-matter/how-to-read.md). Times: minutes / first hour / first day.
- Defaults: **MUST / SHOULD / MAY**, each with evidence ID and label **STRONG / PARTIAL / SPECULATIVE**; evidence gaps decided as **MISSION TIEBREAK** for survival plus health and wellbeing, taking the cautious end of ranges (P0-29, P0-29a).
- Sources: new family **EB2-** (§6). Every quote is verbatim from the PubMed abstract (EB2-59 from PMC full text) and was machine-checked: 217 quote fragments across the four part files, 0 mismatches (script `/workspace/ebsrc/verify.py` on the box; abstracts in `/workspace/ebsrc/abs/`).
- 'Existing' = already in the wiki and not repeated (each section lists what it builds on).

## 1. Files

| File | Covers |
|---|---|
| [Part 1](emergencies-B-biomedical-2026-10-09-part1-infection.md) | B1 airborne outbreak (Wells–Riley, cohorting, isolation without a hospital, PPE supply and reuse, outbreak investigation; Diamond Princess, ships, Biosphere 2, 1918 remote influenza) · B2 water contamination · B3 foodborne outbreak |
| [Part 2](emergencies-B-biomedical-2026-10-09-part2-mci-medical.md) | B4 mass casualty (START/SALT accuracy, surge, overtriage) · B5 no-doctor emergencies: background rates, airway, cardiac arrest/heart attack, bleeding, burns, fractures, anaphylaxis, sepsis, stroke, appendicitis, dental abscess |
| [Part 3](emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md) | B6 poisoning (CO, cleaner gases, methanol, swallowed poisons) · B7 psychiatric emergencies (suicide, psychosis/agitation, mass panic) · B8 loss of the medic |
| [Part 4](emergencies-B-biomedical-2026-10-09-part4-mould-pest.md) | B9 mould/allergen bloom · B10 pests in food stores |

Each emergency has the same 8 parts: what happens · immediate actions (minutes/hour/day, [E]/[T]/[S]) · containment · safety · fix/recovery/"over" criteria · prevention + Prep counterpart, drills, supplies · case studies · defaults table.

## 2. Hazard ranking

### 2.1 Rule used (MISSION TIEBREAK — method, SPECULATIVE)

- **Score = Likelihood × Severity × Speed × Reach, each 1–3, × 1.5 if the event can disable the medic team or life-support crews at the same time.**
  - Likelihood, over 10 years for 50–150 people: 3 = expected at least once; 2 = plausible; 1 = rare (<10 %).
  - Severity, worst realistic outcome for those affected: 3 = death or permanent disability likely without action; 2 = serious illness, recoverable; 1 = minor.
  - Speed (time to harm): 3 = minutes; 2 = hours; 1 = days or more.
  - Reach: 3 = whole habitat or a whole air/water loop; 2 = a group or zone; 1 = one person.
- **Ties:** higher severity first, then whichever is harder to contain.
- The scores are judgement anchored in the evidence cited; they rank attention and drill time, not exact risk.

### 2.2 Table

| Rank | Hazard | L | S | Sp | R | ×1.5 | Score | Key anchor |
|---|---|---|---|---|---|---|---|---|
| 1 | Airborne respiratory outbreak (B1) | 3 | 2 | 2 | 3 | yes | 54 | Attack rates 26.6–72 % (EB2-11, EB2-12, EB2-03); one loop reaches everyone |
| 2 | Water contamination (B2) | 3 | 2 | 3 | 3 | — | 54 | Walkerton, Milwaukee (EB2-20, EB2-21) |
| 3 | Foodborne outbreak (B3) | 3 | 2 | 3 | 3 | — | 54 | Norovirus 48 % of single-cause outbreaks (EB2-24) |
| 4 | CO / toxic gas in shared air (B6) | 1 | 3 | 3 | 3 | yes | 40.5 | 36 % asleep (EB2-62); 72 hurt by mixed cleaners (EB2-67) |
| 5 | Mass casualty event (B4) | 1 | 3 | 3 | 3 | yes | 40.5 | Overtriage ↔ deaths (EB2-31) |
| 6 | Severe bleeding (B5.3) | 3 | 3 | 3 | 1 | — | 27 | 90.9 % of survivable deaths (EB2-34); injuries 45 % of Antarctic cases (EB2-55) |
| 7 | Loss of the medic (B8) | 2 | 3 | 1 | 3 | yes | 27 | Rogozov (EB2-54); single doctor (EB2-57) |
| 8 | Sepsis (B5.7) | 3 | 3 | 2 | 1 | — | 18 | OR 1.04 per hour delay (EB2-45) |
| 9 | Cardiac arrest / heart attack (B5.2) | 2 | 3 | 3 | 1 | — | 18 | PAD trial (EB2-32); rises with age |
| 10 | Anaphylaxis (B5.6) | 2 | 3 | 3 | 1 | — | 18 | Arrest in 5–30 min (EB2-44) |
| 11 | Airway / choking (B5.1) | 2 | 3 | 3 | 1 | — | 18 | Bystander removal OR 6.0 (EB2-38) |
| 12 | Suicide (B7) | 2 | 3 | 3 | 1 | — | 18 | 5.2 % psychiatric incidence (EB2-75) |
| 13 | Methanol cluster (B6) | 1 | 3 | 2 | 3 | — | 18 | Mass outbreak (EB2-64) |
| 14 | Burns (B5.4) | 3 | 2 | 3 | 1 | — | 18 | Grafting OR 0.6 with cooling (EB2-40) |
| 15 | Mould/allergen bloom (B9) | 3 | 2 | 1 | 3 | — | 18 | +30–50 % respiratory outcomes (EB2-76) |
| 16 | Pests in food stores (B10) | 3 | 2 | 1 | 3 | — | 18 | 10.3 % loss unsealed (EB2-80) |
| 17 | Mass panic (B7) | 1 | 2 | 3 | 3 | — | 18 | Rare; solidarity usual (EB2-74) |
| 18 | Cleaner-gas mixing, minor (B6) | 2 | 1 | 3 | 3 | — | 18 | 200/216 resolve in 6 h (EB2-68) |
| 19 | Appendicitis (B5.9) | 2 | 3 | 2 | 1 | — | 12 | Lifetime risk 6.7–8.6 % (EB2-52) |
| 20 | Stroke (B5.8) | 2 | 3 | 2 | 1 | — | 12 | Organised care (EB2-46) |
| 21 | Open fracture (B5.5) | 2 | 2 | 3 | 1 | — | 12 | Antibiotics RR 0.41 (EB2-42) |
| 22 | Acute psychosis/agitation (B7) | 2 | 2 | 2 | 1 | — | 8 | Rapid tranquillisation evidence (EB2-72) |
| 23 | Dental abscess (B5.10) | 3 | 1 | 2 | 1 | — | 6 | 13 % of Antarctic cases (EB2-55); escalates if spreading |
| 24 | Closed fracture (B5.5) | 3 | 1 | 2 | 1 | — | 6 | Injuries most common (EB2-55) |

- Notes: the top three are 'one failure, everyone sick' events in shared air, water and food → drill priority. CO and MCI score lower on likelihood only; their speed and reach justify standing equipment (alarms, MCI cache). Single-person emergencies rank lower individually, but together they are the bulk of the workload (≈3.9 recorded conditions per person-year in Antarctic wintering, EB2-55, derived) → the 'train everyone' defaults matter more than any one row.
- Age shift (Prep 34): as the population ages, cardiac arrest and stroke move up (Likelihood 2 → 3 → score 27); re-score every 5 years (MISSION TIEBREAK).

# 3. Key defaults (summary; full tables in the part files)

| ID | Default | Evidence | Label |
|---|---|---|---|
| B1-1 | **MUST** treat ≥2 linked cases in 72 h as an outbreak and act at once | EB2-19, EB2-09 | PARTIAL / MISSION TIEBREAK |
| B1-2 | **MUST** keep ventilation, filters and UV on the same power tier as CO₂ removal in an outbreak | EB2-03, EB2-02 | STRONG / PARTIAL |
| B1-3 | **MUST NOT** use CO₂ as an infection gauge in a scrubbed habitat | EB2-04 (method) | SPECULATIVE |
| B1-4 | **MUST** build a HEPA isolation room; **SHOULD** be able to build an expedient HEPA + curtain zone | EB2-07 | PARTIAL |
| B1-7 | **MUST** give carers fitted respirators, not cloth masks | EB2-18 | STRONG (vs cloth) |
| B1-13 | **MUST** stock PPE for ≥2 outbreaks per 10 years at a 72 % attack rate (*P0-32g: adopted as PPE floor*) | EB2-03, EB2-11, EB2-12 | MISSION TIEBREAK |
| B2-2 | **MUST** physically lock contaminated taps | EB2-25 | PARTIAL |
| B3-1 | **MUST** exclude ill food workers ≥48 h after symptoms stop | EB2-24 | PARTIAL |
| B4-1 | **MUST** use one triage system (SALT preferred) and re-triage repeatedly | EB2-27, EB2-29, EB2-30 | PARTIAL |
| B5-2 | **MUST** train every able adult in bleeding control, choking and AED; 90-day refreshers (*P0-32f: adopted; 22.7-2 floor kept*) | EB2-36, EB2-32, EB2-61 | STRONG / PARTIAL |
| B5-4 | **MUST** stock tourniquets widely (1 per 2 people + every bunk/work area) | EB2-33, EB2-35 | STRONG |
| B5-5 | **SHOULD** give TXA early for major trauma bleeding | EB2-37 | STRONG |
| B5-9 | **MUST** cool burns 20 min under running water within 3 h | EB2-40 | STRONG |
| B5-11 | **MUST** stock adrenaline auto-injectors at every zone point; no IV adrenaline except [S] | EB2-44 | STRONG |
| B5-12 | **MUST** give antibiotics within 1 h of suspected sepsis | EB2-45 | STRONG |
| B5-14 | **SHOULD** use antibiotics-first for appendicitis; expect ~1 in 3 to fail or recur | EB2-50, EB2-51 | STRONG (PARTIAL transfer) |
| B5-15 | **MUST** treat dental abscess by drainage/extraction; antibiotics only if spreading | EB2-53 | PARTIAL |
| B6-1 | **MUST** fit independent CO alarms in every sleeping area (*P0-32h: merged with C2-T10*) | EB2-62 | PARTIAL |
| B6-2 | **MUST** treat CO with evacuation + normal-pressure oxygen; no hyperbaric plan needed | EB2-63 | STRONG |
| B6-4 | **MUST** ban mixing cleaners; store bleach apart from ammonia | EB2-67 | PARTIAL |
| B6-5 | **MUST** stock a methanol antidote; treat a case as a cluster | EB2-64 | PARTIAL |
| B7-1 | **MUST** restrict lethal means habitat-wide | EB2-69 | STRONG |
| B7-2 | **MUST** give safety plan + scheduled follow-up after a suicide crisis | EB2-70, EB2-71 | PARTIAL / STRONG |
| B7-5 | **MUST** limit rapid tranquillisation to [S] with protocol and airway kit | EB2-72 | STRONG |
| B7-6 | **MUST** give honest, clear information in emergencies | EB2-74 | PARTIAL |
| B8-1 | **MUST** keep a medical succession list ≥3 deep per critical skill, split across air zones | EB2-54, EB2-57 | MISSION TIEBREAK |
| B9-2 | **MUST** contain repairs that raise mould/dust and move at-risk people first | EB2-79 | STRONG |
| B10-1 | **MUST** store dry food hermetically in separate lots | EB2-80, EB2-81 | PARTIAL |
| B10-3 | **MUST NOT** use phosphine or toxic fumigants inside the envelope | EB2-84 | PARTIAL + MISSION TIEBREAK |
| B5-17 | Prophylactic appendectomy before sealing → *decided P0-32k (see add-on file)* | EB2-52, EB2-54 | **OPEN — user decision** |

## 4. Gaps (not settled by evidence found in this pass)

- **No verified per-person-year medical event rate for spaceflight.** IMM papers (EB2-59, EB2-60) give model results and qualitative statements in the parts read; Summers and Lugg Antarctic reviews had no abstracts. Antarctic rate used instead (EB2-55, derived ≈3.9/person-year, selected healthy adults → likely an underestimate for a mixed-age population).
- **Respirator reuse limits:** EB2-17 (Fischer) gives the principle only; reuse-cycle counts need the full-text methods (not read).
- **Habitat ventilation minimum for infection control** (clean-air delivery per person) — no source sets one for a sealed loop; Wells–Riley illustration is SPECULATIVE.
- **Surgical airway by non-physicians; burn fluid replacement without IV; oral resuscitation for burns** — no outcome evidence verified.
- **Freezing as a stored-pest kill method** (time/temperature) — not verified.
- **Adrenaline shelf life past label** — not verified; not extended.
- **Inhaler/spacer stock levels; bedside sepsis screen for lay use; CO pulse-oximetry limit; 'do not induce vomiting'; suicide warning-sign list; wet-cleaning of rodent droppings** — standard practice, sources not verified in this pass (marked SPECULATIVE in place).
- **Moisture threshold for "dry" after mould remediation** — not set.
- **Walking blood bank / transfusion** for MCI — out of scope here; links to the existing caesarean/obstetric gap.
- **Prophylactic appendectomy before sealing** — a values decision for the user (B5.9), not a tiebreak.
- **Hazard scores** are a structured judgement, not measured risk.

## 5. Blocked or unavailable sources

- No web fetch or write was blocked by safety review.
- PubMed web pages return HTTP **203** to scripted requests (the same code recorded throughout the existing bibliography); all 84 PMIDs were confirmed through NCBI E-utilities (HTTP 200).
- No abstract on PubMed (used by title only, or dropped):
  - Rogozov 2009 (EB2-54) — title/case only.
  - Armstrong 1995 hantavirus (EB2-83) — title only.
  - Frykberg 2002 MCI review — replaced by Frykberg & Tepas 1988 (EB2-31).
  - Edgar submarine COVID-19 outbreak (PMID 36130118) — dropped (no abstract to quote).
  - Torjussen — dropped (no abstract).
  - Summers / Lugg Antarctic medicine reviews — dropped (no abstracts).
- Full text read only for EB2-59 (PMC open access); everything else is abstract-level.

# 6. Proposed bibliography rows (new family EB2-)

*Format matches `03-research-appendix/bibliography.md`. HTTP = code returned by the PubMed page to a scripted request (203, as elsewhere in the bibliography); every PMID was also confirmed by E-utilities. Proposed for a new 'EB2' section after 'BA'. Not yet added.*

| ID | Citation | URL | HTTP | Strength | Notes |
|---|---|---|---|---|---|
| <a id="eb2-01"></a>EB2-01 | Riley EC, Murphy G, Riley RL 1978, "Airborne spread of measles in a suburban elementary school", *Am J Epidemiol* 107(5):421-32, DOI 10.1093/oxfordjournals.aje.a112560, PMID 665658 | https://pubmed.ncbi.nlm.nih.gov/665658/ | 203 | PARTIAL (model + case) | Wells–Riley origin; measles school outbreak; B1 |
| <a id="eb2-02"></a>EB2-02 | Li Y, Leung GM, Tang JW et al. 2007, "Role of ventilation in airborne transmission of infectious agents in the built environment - a multidisciplinary systematic review", *Indoor Air* 17(1):2-18, DOI 10.1111/j.1600-0668.2006.00445.x, PMID 17257148 | https://pubmed.ncbi.nlm.nih.gov/17257148/ | 203 | STRONG (systematic review) | Ventilation and airborne transmission; B1 |
| <a id="eb2-03"></a>EB2-03 | Moser MR, Bender TR, Margolis HS et al. 1979, "An outbreak of influenza aboard a commercial airliner", *Am J Epidemiol* 110(1):1-6, DOI 10.1093/oxfordjournals.aje.a112781, PMID 463858 | https://pubmed.ncbi.nlm.nih.gov/463858/ | 203 | PARTIAL (outbreak report) | Airliner influenza, 72 % attack rate with ventilation off; B1 |
| <a id="eb2-04"></a>EB2-04 | Rudnick SN, Milton DK 2003, "Risk of indoor airborne infection transmission estimated from carbon dioxide concentration", *Indoor Air* 13(3):237-45, DOI 10.1034/j.1600-0668.2003.00189.x, PMID 12950586 | https://pubmed.ncbi.nlm.nih.gov/12950586/ | 203 | PARTIAL (cohort) | Rebreathed-air fraction via CO₂ and infection; why CO₂ fails as gauge in a scrubbed habitat; B1 |
| <a id="eb2-05"></a>EB2-05 | Escombe AR, Oeser CC, Gilman RH et al. 2007, "Natural ventilation for the prevention of airborne contagion", *PLoS Med* 4(2):e68, DOI 10.1371/journal.pmed.0040068, PMID 17326709 | https://pubmed.ncbi.nlm.nih.gov/17326709/ | 203 | PARTIAL (field measurement) | Natural ventilation in clinical rooms; B1 |
| <a id="eb2-06"></a>EB2-06 | Escombe AR, Moore DA, Gilman RH et al. 2009, "Upper-room ultraviolet light and negative air ionization to prevent tuberculosis transmission", *PLoS Med* 6(3):e43, DOI 10.1371/journal.pmed.1000043, PMID 19296717 | https://pubmed.ncbi.nlm.nih.gov/19296717/ | 203 | STRONG (controlled animal model) | Upper-room UV and negative ionisation vs TB transmission; B1 |
| <a id="eb2-07"></a>EB2-07 | Mead K, Johnson DL 2004, "An evaluation of portable high-efficiency particulate air filtration for expedient patient isolation in epidemic and emergency response", *Ann Emerg Med* 44(6):635-45, DOI 10.1016/j.annemergmed.2004.07.451, PMID 15573040 | https://pubmed.ncbi.nlm.nih.gov/15573040/ | 203 | PARTIAL (simulated aerosol) | Expedient HEPA + curtain zone-within-zone isolation; B1 |
| <a id="eb2-08"></a>EB2-08 | Lindsley WG, Derk RC, Coyle JP et al. 2021, "Efficacy of Portable Air Cleaners and Masking for Reducing Indoor Exposure to Simulated Exhaled SARS-CoV-2 Aerosols - United States, 2021", *MMWR Morb Mortal Wkly Rep* 70(27):972-976, DOI 10.15585/mmwr.mm7027e1, PMID 34237047 | https://pubmed.ncbi.nlm.nih.gov/34237047/ | 203 | PARTIAL (simulation) | Portable HEPA / ventilation reduces aerosol exposure; B1 |
| <a id="eb2-09"></a>EB2-09 | Mizumoto K, Kagaya K, Zarebski A et al. 2020, "Estimating the asymptomatic proportion of coronavirus disease 2019 (COVID-19) cases on board the Diamond Princess cruise ship, Yokohama, Japan, 2020", *Euro Surveill* 25(10):2000180, DOI 10.2807/1560-7917.ES.2020.25.10.2000180, PMID 32183930 | https://pubmed.ncbi.nlm.nih.gov/32183930/ | 203 | PARTIAL (model) | Diamond Princess asymptomatic proportion; B1 |
| <a id="eb2-10"></a>EB2-10 | Moriarty LF, Plucinski MM, Marston BJ et al. 2020, "Public Health Responses to COVID-19 Outbreaks on Cruise Ships - Worldwide, February-March 2020", *MMWR Morb Mortal Wkly Rep* 69(12):347-352, DOI 10.15585/mmwr.mm6912e3, PMID 32214086 | https://pubmed.ncbi.nlm.nih.gov/32214086/ | 203 | PARTIAL (surveillance) | Cruise ship COVID-19 outbreaks, Diamond Princess; B1 |
| <a id="eb2-11"></a>EB2-11 | Kasper MR, Geibe JR, Sears CL et al. 2020, "An Outbreak of Covid-19 on an Aircraft Carrier", *N Engl J Med* 383(25):2417-2426, DOI 10.1056/NEJMoa2019375, PMID 33176077 | https://pubmed.ncbi.nlm.nih.gov/33176077/ | 203 | PARTIAL (cohort) | USS Theodore Roosevelt attack rate 26.6 %; confined-space crew; B1 |
| <a id="eb2-12"></a>EB2-12 | Earhart KC, Beadle C, Miller LK et al. 2001, "Outbreak of influenza in highly vaccinated crew of U.S. Navy ship", *Emerg Infect Dis* 7(3):463-5, DOI 10.3201/eid0703.010320, PMID 11384530 | https://pubmed.ncbi.nlm.nih.gov/11384530/ | 203 | PARTIAL (outbreak report) | Influenza in a highly vaccinated US Navy ship crew, 42 % attack rate; B1 |
| <a id="eb2-13"></a>EB2-13 | Walford RL, Bechtel R, MacCallum T et al. 1996, "'Biospheric medicine' as viewed from the two-year first closure of Biosphere 2", *Aviat Space Environ Med* 67(7):609-17, PMID 8830939 | https://pubmed.ncbi.nlm.nih.gov/8830939/ | 203 | PARTIAL (case series, 8 crew) | Biosphere 2 two-year closure medicine; B1 sealed-habitat case |
| <a id="eb2-14"></a>EB2-14 | Lassinger BK, Kwak C, Walford RL et al. 2004, "Atypical parkinsonism and motor neuron syndrome in a Biosphere 2 participant: a possible complication of chronic hypoxia and carbon monoxide toxicity?", *Mov Disord* 19(4):465-9, DOI 10.1002/mds.20076, PMID 15077246 | https://pubmed.ncbi.nlm.nih.gov/15077246/ | 203 | Case report | Biosphere 2 participant: possible chronic hypoxia/CO harm; B1 sealed-habitat case |
| <a id="eb2-15"></a>EB2-15 | Nygaard IH, Dahal S, Chowell G et al. 2023, "Age-specific mortality and the role of living remotely: The 1918-20 influenza pandemic in Kautokeino and Karasjok, Norway", *Int J Circumpolar Health* 82(1):2179452, DOI 10.1080/22423982.2023.2179452, PMID 36876885 | https://pubmed.ncbi.nlm.nih.gov/36876885/ | 203 | PARTIAL (historical population study) | 1918–20 influenza in remote Sámi areas: 3–5× mortality; age-specific pattern; B1 |
| <a id="eb2-16"></a>EB2-16 | Verbeek JH, Rajamaki B, Ijaz S et al. 2020, "Personal protective equipment for preventing highly infectious diseases due to exposure to contaminated body fluids in healthcare staff", *Cochrane Database Syst Rev* 5(5):CD011621, DOI 10.1002/14651858.CD011621.pub5, PMID 32412096 | https://pubmed.ncbi.nlm.nih.gov/32412096/ | 203 | STRONG (Cochrane) | PPE donning/doffing to prevent contamination of staff; B1 |
| <a id="eb2-17"></a>EB2-17 | Fischer RJ, Morris DH, van Doremalen N et al. 2020, "Effectiveness of N95 Respirator Decontamination and Reuse against SARS-CoV-2 Virus", *Emerg Infect Dis* 26(9):2253-5, DOI 10.3201/eid2609.201524, PMID 32491983 | https://pubmed.ncbi.nlm.nih.gov/32491983/ | 203 | PARTIAL (lab) | Reuse/decontamination of N95 respirators; B1 |
| <a id="eb2-18"></a>EB2-18 | MacIntyre CR, Seale H, Dung TC et al. 2015, "A cluster randomised trial of cloth masks compared with medical masks in healthcare workers", *BMJ Open* 5(4):e006577, DOI 10.1136/bmjopen-2014-006577, PMID 25903751 | https://pubmed.ncbi.nlm.nih.gov/25903751/ | 203 | STRONG (RCT) | Cloth masks vs medical masks in health workers; B1 |
| <a id="eb2-19"></a>EB2-19 | Reingold AL 1998, "Outbreak investigations--a perspective", *Emerg Infect Dis* 4(1):21-7, DOI 10.3201/eid0401.980104, PMID 9452395 | https://pubmed.ncbi.nlm.nih.gov/9452395/ | 203 | PARTIAL (method/process) | Outbreak investigation steps; B1/B3 |
| <a id="eb2-20"></a>EB2-20 | Hrudey SE, Payment P, Huck PM et al. 2003, "A fatal waterborne disease epidemic in Walkerton, Ontario: comparison with other waterborne outbreaks in the developed world", *Water Sci Technol* 47(3):7-14, PMID 12638998 | https://pubmed.ncbi.nlm.nih.gov/12638998/ | 203 | PARTIAL (case analysis) | Walkerton waterborne outbreak; B2 |
| <a id="eb2-21"></a>EB2-21 | Mac Kenzie WR, Hoxie NJ, Proctor ME et al. 1994, "A massive outbreak in Milwaukee of cryptosporidium infection transmitted through the public water supply", *N Engl J Med* 331(3):161-7, DOI 10.1056/NEJM199407213310304, PMID 7818640 | https://pubmed.ncbi.nlm.nih.gov/7818640/ | 203 | PARTIAL (outbreak report) | Milwaukee Cryptosporidium outbreak, turbidity; B2 |
| <a id="eb2-22"></a>EB2-22 | Hoxie NJ, Davis JP, Vergeront JM et al. 1997, "Cryptosporidiosis-associated mortality following a massive waterborne outbreak in Milwaukee, Wisconsin", *Am J Public Health* 87(12):2032-5, DOI 10.2105/ajph.87.12.2032, PMID 9431298 | https://pubmed.ncbi.nlm.nih.gov/9431298/ | 203 | PARTIAL (outbreak follow-up) | Cryptosporidiosis deaths after Milwaukee; B2 |
| <a id="eb2-23"></a>EB2-23 | Clasen TF, Alexander KT, Sinclair D et al. 2015, "Interventions to improve water quality for preventing diarrhoea", *Cochrane Database Syst Rev* 2015(10):CD004794, DOI 10.1002/14651858.CD004794.pub3, PMID 26488938 | https://pubmed.ncbi.nlm.nih.gov/26488938/ | 203 | STRONG (Cochrane) | Household water treatment vs diarrhoea; B2 |
# 6. Proposed bibliography rows (new family EB2-) (2)

| ID | Citation | URL | HTTP | Strength | Notes |
|---|---|---|---|---|---|
| <a id="eb2-24"></a>EB2-24 | Hall AJ, Wikswo ME, Pringle K et al. 2014, "Vital signs: foodborne norovirus outbreaks - United States, 2009-2012", *MMWR Morb Mortal Wkly Rep* 63(22):491-5, PMID 24898166 | https://pubmed.ncbi.nlm.nih.gov/24898166/ | 203 | PARTIAL (CDC surveillance) | Foodborne norovirus outbreaks: 48 % of single-cause outbreaks; food workers; B3 |
| <a id="eb2-25"></a>EB2-25 | Franer K, Meijerink H, Hyllestad S 2020, "Compliance with a boil water advisory after the contamination of a municipal drinking water supply system in Norway", *J Water Health* 18(6):1084-1090, DOI 10.2166/wh.2020.152, PMID 33328377 | https://pubmed.ncbi.nlm.nih.gov/33328377/ | 203 | PARTIAL (survey) | Norway boil-water advisory compliance 92.3 %; B2 |
| <a id="eb2-26"></a>EB2-26 | Kahn CA, Schultz CH, Miller KT et al. 2009, "Does START triage work? An outcomes assessment after a disaster", *Ann Emerg Med* 54(3):424-30, 430.e1, DOI 10.1016/j.annemergmed.2008.12.035, PMID 19195739 | https://pubmed.ncbi.nlm.nih.gov/19195739/ | 203 | PARTIAL (one real event) | START at train crash: overtriage 79/148; B4 |
| <a id="eb2-27"></a>EB2-27 | Bazyar J, Farrokhi M, Salari A et al. 2022, "Accuracy of Triage Systems in Disasters and Mass Casualty Incidents; a Systematic Review", *Arch Acad Emerg Med* 10(1):e32, DOI 10.22037/aaem.v10i1.1526, PMID 35573710 | https://pubmed.ncbi.nlm.nih.gov/35573710/ | 203 | PARTIAL (systematic review) | All triage systems <90 % accuracy; B4 |
| <a id="eb2-28"></a>EB2-28 | Marcussen CE, Bräuner KB, Alstrøm H et al. 2022, "Accuracy of prehospital triage systems for mass casualty incidents in trauma register studies - A systematic review and meta-analysis of diagnostic test accuracy studies", *Injury* 53(8):2725-2733, DOI 10.1016/j.injury.2022.05.006, PMID 35660101 | https://pubmed.ncbi.nlm.nih.gov/35660101/ | 203 | PARTIAL (meta-analysis) | START vs Triage Sieve sensitivity; B4 |
| <a id="eb2-29"></a>EB2-29 | McKee CH, Heffernan RW, Willenbring BD et al. 2020, "Comparing the Accuracy of Mass Casualty Triage Systems When Used in an Adult Population", *Prehosp Emerg Care* 24(4):515-524, DOI 10.1080/10903127.2019.1641579, PMID 31287350 | https://pubmed.ncbi.nlm.nih.gov/31287350/ | 203 | PARTIAL (ED cohort) | SALT highest accuracy, lowest under-triage; B4 |
| <a id="eb2-30"></a>EB2-30 | Silvestri S, Field A, Mangalat N et al. 2017, "Comparison of START and SALT triage methodologies to reference standard definitions and to a field mass casualty simulation", *Am J Disaster Med* 12(1):27-33, DOI 10.5055/ajdm.2017.0255, PMID 28822212 | https://pubmed.ncbi.nlm.nih.gov/28822212/ | 203 | PARTIAL (simulation) | SALT under-triage 9 % vs START 20 %; B4 |
| <a id="eb2-31"></a>EB2-31 | Frykberg ER, Tepas JJ 3rd 1988, "Terrorist bombings. Lessons learned from Belfast to Beirut", *Ann Surg* 208(5):569-76, DOI 10.1097/00000658-198811000-00005, PMID 3056287 | https://pubmed.ncbi.nlm.nih.gov/3056287/ | 203 | PARTIAL (ecological) | Overtriage vs critical mortality r² 0.845; B4 |
| <a id="eb2-32"></a>EB2-32 | Hallstrom AP, Ornato JP, Weisfeldt M et al. 2004, "Public-access defibrillation and survival after out-of-hospital cardiac arrest", *N Engl J Med* 351(7):637-46, DOI 10.1056/NEJMoa040566, PMID 15306665 | https://pubmed.ncbi.nlm.nih.gov/15306665/ | 203 | STRONG (RCT) | Public-access defibrillation: survival 30/128 vs 15/107; B5.2 |
| <a id="eb2-33"></a>EB2-33 | Kragh JF Jr, Walters TJ, Baer DG et al. 2009, "Survival with emergency tourniquet use to stop bleeding in major limb trauma", *Ann Surg* 249(1):1-7, DOI 10.1097/SLA.0b013e31818842ba, PMID 19106667 | https://pubmed.ncbi.nlm.nih.gov/19106667/ | 203 | STRONG (prospective, military) | Tourniquets: survival 87 % vs 0 % when indicated; B5.3 |
| <a id="eb2-34"></a>EB2-34 | Eastridge BJ, Mabry RL, Seguin P et al. 2012, "Death on the battlefield (2001-2011): implications for the future of combat casualty care", *J Trauma Acute Care Surg* 73(6 Suppl 5):S431-7, DOI 10.1097/TA.0b013e3182755dcc, PMID 23192066 | https://pubmed.ncbi.nlm.nih.gov/23192066/ | 203 | STRONG (military registry) | Haemorrhage 90.9 % of potentially survivable deaths; 67.3 % truncal; B5.3 |
| <a id="eb2-35"></a>EB2-35 | Teixeira PGR, Brown CVR, Emigh B et al. 2018, "Civilian Prehospital Tourniquet Use Is Associated with Improved Survival in Patients with Peripheral Vascular Injury", *J Am Coll Surg* 226(5):769-776.e1, DOI 10.1016/j.jamcollsurg.2018.01.047, PMID 29605726 | https://pubmed.ncbi.nlm.nih.gov/29605726/ | 203 | PARTIAL (retrospective) | Civilian tourniquets adjusted OR 5.86; B5.3 |
| <a id="eb2-36"></a>EB2-36 | Kotwal RS, Montgomery HR, Kotwal BM et al. 2011, "Eliminating preventable death on the battlefield", *Arch Surg* 146(12):1350-8, DOI 10.1001/archsurg.2011.213, PMID 21844425 | https://pubmed.ncbi.nlm.nih.gov/21844425/ | 203 | STRONG (military cohort) | Train all personnel; non-medics gave substantial care; B5/B8 |
| <a id="eb2-37"></a>EB2-37 | CRASH-2 trial collaborators (Shakur H, Roberts I et al.) 2010, "Effects of tranexamic acid on death, vascular occlusive events, and blood transfusion in trauma patients with significant haemorrhage (CRASH-2): a randomised, placebo-controlled trial", *Lancet* 376(9734):23-32, DOI 10.1016/S0140-6736(10)60835-5, PMID 20554319 | https://pubmed.ncbi.nlm.nih.gov/20554319/ | 203 | STRONG (RCT) | Tranexamic acid in trauma RR 0.91; B5.3 |
| <a id="eb2-38"></a>EB2-38 | Couper K, Abu Hassan A, Ohri V et al. 2020, "Removal of foreign body airway obstruction: A systematic review of interventions", *Resuscitation* 156:174-181, DOI 10.1016/j.resuscitation.2020.09.007, PMID 32949674 | https://pubmed.ncbi.nlm.nih.gov/32949674/ | 203 | PARTIAL (ILCOR review, very low certainty) | Choking: early bystander removal OR 6.0; harms incl. blind finger sweeps; B5.1 |
| <a id="eb2-39"></a>EB2-39 | Benger JR, Lazaroo MJ, Clout M et al. 2020, "Randomized trial of the i-gel supraglottic airway device versus tracheal intubation during out of hospital cardiac arrest (AIRWAYS-2): Patient outcomes at three and six months", *Resuscitation* 157:74-82, DOI 10.1016/j.resuscitation.2020.09.026, PMID 33010371 | https://pubmed.ncbi.nlm.nih.gov/33010371/ | 203 | STRONG (RCT) | Supraglottic airway vs intubation by paramedics: no difference; B5.1 |
| <a id="eb2-40"></a>EB2-40 | Griffin BR, Frear CC, Babl F et al. 2020, "Cool Running Water First Aid Decreases Skin Grafting Requirements in Pediatric Burns: A Cohort Study of Two Thousand Four Hundred Ninety-five Children", *Ann Emerg Med* 75(1):75-85, DOI 10.1016/j.annemergmed.2019.06.028, PMID 31474480 | https://pubmed.ncbi.nlm.nih.gov/31474480/ | 203 | STRONG (large cohort) | Burns: 20 min cool running water within 3 h, grafting OR 0.6; B5.4 |
| <a id="eb2-41"></a>EB2-41 | Griffin B, Cabilan CJ, Ayoub B et al. 2022, "The effect of 20 minutes of cool running water first aid within three hours of thermal burn injury on patient outcomes: A systematic review and meta-analysis", *Australas Emerg Care* 25(4):367-376, DOI 10.1016/j.auec.2022.05.004, PMID 35688782 | https://pubmed.ncbi.nlm.nih.gov/35688782/ | 203 | PARTIAL–STRONG (systematic review) | Burns first aid review; B5.4 |
| <a id="eb2-42"></a>EB2-42 | Gosselin RA, Roberts I, Gillespie WJ 2004, "Antibiotics for preventing infection in open limb fractures", *Cochrane Database Syst Rev* 2004(1):CD003764, DOI 10.1002/14651858.CD003764.pub2, PMID 14974035 | https://pubmed.ncbi.nlm.nih.gov/14974035/ | 203 | STRONG (Cochrane) | Antibiotics for open fractures RR 0.41, NNT 13; B5.5 |
| <a id="eb2-43"></a>EB2-43 | Marchiori JGT, Nunes APF 2024, "TIME UNTIL THE START OF ANTIBIOTIC PROPHYLAXIS AND THE RISK OF OPEN FRACTURE INFECTION: A SYSTEMATIC REVIEW", *Acta Ortop Bras* 32(2):e263176, DOI 10.1590/1413-785220243202e263176, PMID 38933354 | https://pubmed.ncbi.nlm.nih.gov/38933354/ | 203 | PARTIAL (systematic review) | Antibiotic timing in open fractures unresolved; B5.5 |
| <a id="eb2-44"></a>EB2-44 | Pumphrey RS 2000, "Lessons for management of anaphylaxis from a study of fatal reactions", *Clin Exp Allergy* 30(8):1144-50, DOI 10.1046/j.1365-2222.2000.00864.x, PMID 10931122 | https://pubmed.ncbi.nlm.nih.gov/10931122/ | 203 | STRONG (national fatality register) | Fatal anaphylaxis: arrest times 5/15/30 min; adrenaline before arrest 14 %; B5.6 |
| <a id="eb2-45"></a>EB2-45 | Seymour CW, Gesten F, Prescott HC et al. 2017, "Time to Treatment and Mortality during Mandated Emergency Care for Sepsis", *N Engl J Med* 376(23):2235-2244, DOI 10.1056/NEJMoa1703058, PMID 28528569 | https://pubmed.ncbi.nlm.nih.gov/28528569/ | 203 | STRONG (large cohort) | Sepsis: OR 1.04 per hour delay to antibiotics; B5.7 |
# 6. Proposed bibliography rows (new family EB2-) (3)

| ID | Citation | URL | HTTP | Strength | Notes |
|---|---|---|---|---|---|
| <a id="eb2-46"></a>EB2-46 | Langhorne P, Ramachandra S 2020, "Organised inpatient (stroke unit) care for stroke: network meta-analysis", *Cochrane Database Syst Rev* 4(4):CD000197, DOI 10.1002/14651858.CD000197.pub4, PMID 32324916 | https://pubmed.ncbi.nlm.nih.gov/32324916/ | 203 | STRONG (Cochrane) | Organised inpatient stroke care, death OR 0.76; B5.8 |
| <a id="eb2-47"></a>EB2-47 | Sandercock PA, Counsell C, Tseng MC et al. 2014, "Oral antiplatelet therapy for acute ischaemic stroke", *Cochrane Database Syst Rev* 2014(3):CD000029, DOI 10.1002/14651858.CD000029.pub3, PMID 24668137 | https://pubmed.ncbi.nlm.nih.gov/24668137/ | 203 | STRONG (Cochrane) | Aspirin in acute ischaemic stroke, NNT 79; B5.8 |
| <a id="eb2-48"></a>EB2-48 | Yang S, Choo YJ, Chang MC 2021, "The Preventive Effect of Dysphagia Screening on Pneumonia in Acute Stroke Patients: A Systematic Review and Meta-Analysis", *Healthcare (Basel)* 9(12):1764, DOI 10.3390/healthcare9121764, PMID 34946490 | https://pubmed.ncbi.nlm.nih.gov/34946490/ | 203 | PARTIAL (meta-analysis) | Dysphagia screening, pneumonia OR 0.60; B5.8 |
| <a id="eb2-49"></a>EB2-49 | Baigent C, Collins R, Appleby P et al. 1998, "ISIS-2: 10 year survival among patients with suspected acute myocardial infarction in randomised comparison of intravenous streptokinase, oral aspirin, both, or neither. The ISIS-2 (Second International Study of Infarct Survival) Collaborative Group", *BMJ* 316(7141):1337-43, DOI 10.1136/bmj.316.7141.1337, PMID 9563981 | https://pubmed.ncbi.nlm.nih.gov/9563981/ | 203 | STRONG (RCT) | Aspirin for suspected MI, 26 fewer deaths/1000; B5.2 |
| <a id="eb2-50"></a>EB2-50 | CODA Collaborative (Flum DR, Davidson GH, Monsell SE et al.) 2020, "A Randomized Trial Comparing Antibiotics with Appendectomy for Appendicitis", *N Engl J Med* 383(20):1907-1919, DOI 10.1056/NEJMoa2014320, PMID 33017106 | https://pubmed.ncbi.nlm.nih.gov/33017106/ | 203 | STRONG (RCT) | CODA: antibiotics noninferior; 29 % appendectomy by 90 d; B5.9 |
| <a id="eb2-51"></a>EB2-51 | Salminen P, Tuominen R, Paajanen H et al. 2018, "Five-Year Follow-up of Antibiotic Therapy for Uncomplicated Acute Appendicitis in the APPAC Randomized Clinical Trial", *JAMA* 320(12):1259-1265, DOI 10.1001/jama.2018.13201, PMID 30264120 | https://pubmed.ncbi.nlm.nih.gov/30264120/ | 203 | STRONG (RCT follow-up) | APPAC: 39.1 % recurrence at 5 years; B5.9 |
| <a id="eb2-52"></a>EB2-52 | Addiss DG, Shaffer N, Fowler BS et al. 1990, "The epidemiology of appendicitis and appendectomy in the United States", *Am J Epidemiol* 132(5):910-25, DOI 10.1093/oxfordjournals.aje.a115734, PMID 2239906 | https://pubmed.ncbi.nlm.nih.gov/2239906/ | 203 | STRONG (population data) | Lifetime appendicitis risk 8.6 % / 6.7 %; B5.9 |
| <a id="eb2-53"></a>EB2-53 | Cope AL, Francis N, Wood F et al. 2024, "Systemic antibiotics for symptomatic apical periodontitis and acute apical abscess in adults", *Cochrane Database Syst Rev* 5(5):CD010136, DOI 10.1002/14651858.CD010136.pub4, PMID 38712714 | https://pubmed.ncbi.nlm.nih.gov/38712714/ | 203 | PARTIAL (Cochrane, small trials) | Dental abscess: operative first; antibiotics only if spreading; B5.10 |
| <a id="eb2-54"></a>EB2-54 | Rogozov V, Bermel N 2009, "Auto-appendectomy in the Antarctic: case report", *BMJ* 339:b4965, DOI 10.1136/bmj.b4965, PMID 20008968 | https://pubmed.ncbi.nlm.nih.gov/20008968/ | 203 | Case report (title-level; no abstract) | Rogozov auto-appendectomy; single-doctor failure; B5.9/B8 |
| <a id="eb2-55"></a>EB2-55 | Otani S, Ohno G, Shimoeda N et al. 2004, "Morbidity and health survey of wintering members in Japanese Antarctic research expedition", *Int J Circumpolar Health* 63 Suppl 2:165-8, DOI 10.3402/ijch.v63i0.17890, PMID 15736644 | https://pubmed.ncbi.nlm.nih.gov/15736644/ | 203 | PARTIAL (cohort, selected adults) | Antarctic morbidity 4,760 conditions / 1,236 people; B5.0 |
| <a id="eb2-56"></a>EB2-56 | Brown SP, Mongold SM, Powell TL et al. 2023, "Antarctic Evacuation: A Retrospective Epidemiological Study of Medical Evacuations on US Military Aircraft in Antarctica", *Med J (Ft Sam Houst Tex)* (Per 23-1/2/3):41-46, PMID 36607297 | https://pubmed.ncbi.nlm.nih.gov/36607297/ | 203 | PARTIAL (case series) | Antarctic evacuation reasons; B5.0 |
| <a id="eb2-57"></a>EB2-57 | Iserson KV 2019, "Remote Health Care at U.S. Antarctic Stations: A Comparison with Standard Emergency Medical Practice", *J Emerg Med* 56(5):544-550, DOI 10.1016/j.jemermed.2019.01.009, PMID 30890375 | https://pubmed.ncbi.nlm.nih.gov/30890375/ | 203 | PARTIAL (review) | Antarctic physician roles; single point of failure; B5.0/B8 |
| <a id="eb2-58"></a>EB2-58 | Wallace JM, Harris KM, Stankovich J et al. 2020, "Emergency first aid readiness in Antarctica: Australian Antarctic expeditioners' first aid credentials and self-efficacy", *Emerg Med Australas* 32(1):67-74, DOI 10.1111/1742-6723.13339, PMID 31268242 | https://pubmed.ncbi.nlm.nih.gov/31268242/ | 203 | PARTIAL (survey) | >1/3 expeditioners lacked current first-aid certificates; B5.0/B8 |
| <a id="eb2-59"></a>EB2-59 | Antonsen EL, Myers JG, Boley L et al. 2022, "Estimating medical risk in human spaceflight", *NPJ Microgravity* 8(1):8, DOI 10.1038/s41526-022-00193-9, PMID 35361776 | https://pubmed.ncbi.nlm.nih.gov/35361776/ | 203 | PARTIAL (model; PMC full text read) | NASA IMM: risk rises with duration; selection benefit fades; B5.0/B8 |
| <a id="eb2-60"></a>EB2-60 | Walton ME, Kerstman EL 2020, "Quantification of Medical Risk on the International Space Station Using the Integrated Medical Model", *Aerosp Med Hum Perform* 91(4):332-342, DOI 10.3357/AMHP.5432.2020, PMID 32493555 | https://pubmed.ncbi.nlm.nih.gov/32493555/ | 203 | PARTIAL (model) | IMM ISS estimates; earlier risk underestimated; B5.0 |
| <a id="eb2-61"></a>EB2-61 | Anderson GS, Gaetz M, Masse J 2011, "First aid skill retention of first responders within the workplace", *Scand J Trauma Resusc Emerg Med* 19:11, DOI 10.1186/1757-7241-19-11, PMID 21303536 | https://pubmed.ncbi.nlm.nih.gov/21303536/ | 203 | PARTIAL (cohort) | First-aid skill decay within 90 days; B5.0/B8 |
| <a id="eb2-62"></a>EB2-62 | Yoon SS, Macdonald SC, Parrish RG 1998, "Deaths from unintentional carbon monoxide poisoning and potential for prevention with carbon monoxide detectors", *JAMA* 279(9):685-7, DOI 10.1001/jama.279.9.685, PMID 9496987 | https://pubmed.ncbi.nlm.nih.gov/9496987/ | 203 | PARTIAL (descriptive) | CO deaths: 36 % asleep; detectors might prevent ~half; B6 |
| <a id="eb2-63"></a>EB2-63 | Buckley NA, Juurlink DN, Isbister G et al. 2011, "Hyperbaric oxygen for carbon monoxide poisoning", *Cochrane Database Syst Rev* 2011(4):CD002041, DOI 10.1002/14651858.CD002041.pub3, PMID 21491385 | https://pubmed.ncbi.nlm.nih.gov/21491385/ | 203 | STRONG (Cochrane) | HBO for CO not established; B6 |
| <a id="eb2-64"></a>EB2-64 | Zakharov S, Pelclova D, Navratil T et al. 2015, "Fomepizole versus ethanol in the treatment of acute methanol poisoning: Comparison of clinical effectiveness in a mass poisoning outbreak", *Clin Toxicol (Phila)* 53(8):797-806, DOI 10.3109/15563650.2015.1059946, PMID 26109326 | https://pubmed.ncbi.nlm.nih.gov/26109326/ | 203 | PARTIAL (observational) | Methanol: fomepizole and ethanol similarly effective; B6 |
| <a id="eb2-65"></a>EB2-65 | Chyka PA, Seger D, Krenzelok EP et al. 2005, "Position paper: Single-dose activated charcoal", *Clin Toxicol (Phila)* 43(2):61-87, DOI 10.1081/clt-200051867, PMID 15822758 | https://pubmed.ncbi.nlm.nih.gov/15822758/ | 203 | PARTIAL (expert position) | Activated charcoal not routine; ≤1 h; protected airway; B6 |
| <a id="eb2-66"></a>EB2-66 | Rodgers GB 1996, "The safety effects of child-resistant packaging for oral prescription drugs. Two decades of experience", *JAMA* 275(21):1661-5, PMID 8637140 | https://pubmed.ncbi.nlm.nih.gov/8637140/ | 203 | PARTIAL (time series) | Child-resistant packaging −45 % child deaths; B6 |
| <a id="eb2-67"></a>EB2-67 | Pascuzzi TA, Storrow AB 1998, "Mass casualties from acute inhalation of chloramine gas", *Mil Med* 163(2):102-4, PMID 9503902 | https://pubmed.ncbi.nlm.nih.gov/9503902/ | 203 | PARTIAL (case series) | Bleach + ammonia: 72 soldiers; B6 |
| <a id="eb2-68"></a>EB2-68 | Mrvos R, Dean BS, Krenzelok EP 1993, "Home exposures to chlorine/chloramine gas: review of 216 cases", *South Med J* 86(6):654-7, DOI 10.1097/00007611-199306000-00013, PMID 8506487 | https://pubmed.ncbi.nlm.nih.gov/8506487/ | 203 | PARTIAL (poison centre series) | Home chlorine/chloramine: 200/216 resolved in 6 h; B6 |
| <a id="eb2-69"></a>EB2-69 | Zalsman G, Hawton K, Wasserman D et al. 2016, "Suicide prevention strategies revisited: 10-year systematic review", *Lancet Psychiatry* 3(7):646-59, DOI 10.1016/S2215-0366(16)30030-X, PMID 27289303 | https://pubmed.ncbi.nlm.nih.gov/27289303/ | 203 | STRONG (systematic review) | Means restriction: analgesics −43 %, jump sites −86 %; B7 |
# 6. Proposed bibliography rows (new family EB2-) (4)

| ID | Citation | URL | HTTP | Strength | Notes |
|---|---|---|---|---|---|
| <a id="eb2-70"></a>EB2-70 | Stanley B, Brown GK, Brenner LA et al. 2018, "Comparison of the Safety Planning Intervention With Follow-up vs Usual Care of Suicidal Patients Treated in the Emergency Department", *JAMA Psychiatry* 75(9):894-900, DOI 10.1001/jamapsychiatry.2018.1776, PMID 29998307 | https://pubmed.ncbi.nlm.nih.gov/29998307/ | 203 | PARTIAL (cohort comparison) | Safety Planning + follow-up: 45 % fewer suicidal behaviours; B7 |
| <a id="eb2-71"></a>EB2-71 | Motto JA, Bostrom AG 2001, "A randomized controlled trial of postcrisis suicide prevention", *Psychiatr Serv* 52(6):828-33, DOI 10.1176/appi.ps.52.6.828, PMID 11376235 | https://pubmed.ncbi.nlm.nih.gov/11376235/ | 203 | STRONG (RCT) | Caring contacts letters: lower suicide while contact continued; B7 |
| <a id="eb2-72"></a>EB2-72 | Huf G, Alexander J, Gandhi P et al. 2016, "Haloperidol plus promethazine for psychosis-induced aggression", *Cochrane Database Syst Rev* 11(11):CD005146, DOI 10.1002/14651858.CD005146.pub3, PMID 27885664 | https://pubmed.ncbi.nlm.nih.gov/27885664/ | 203 | STRONG (Cochrane) | Rapid tranquillisation: haloperidol + promethazine; midazolam respiratory arrest 1/151; B7 |
| <a id="eb2-73"></a>EB2-73 | Brenig D, Gade P, Voellm B 2023, "Is mental health staff training in de-escalation techniques effective in reducing violent incidents in forensic psychiatric settings? - A systematic review of the literature", *BMC Psychiatry* 23(1):246, DOI 10.1186/s12888-023-04714-y, PMID 37046228 | https://pubmed.ncbi.nlm.nih.gov/37046228/ | 203 | PARTIAL (low-quality review) | De-escalation training: no proven reduction in violence; B7 |
| <a id="eb2-74"></a>EB2-74 | Drury J, Cocking C, Reicher S 2009, "Everyone for themselves? A comparative study of crowd solidarity among emergency survivors", *Br J Soc Psychol* 48(Pt 3):487-506, DOI 10.1348/014466608X357893, PMID 18789185 | https://pubmed.ncbi.nlm.nih.gov/18789185/ | 203 | PARTIAL (qualitative) | Crowd solidarity, not panic; B7 |
| <a id="eb2-75"></a>EB2-75 | Palinkas LA, Glogower F, Dembert M et al. 2004, "Incidence of psychiatric disorders after extended residence in Antarctica", *Int J Circumpolar Health* 63(2):157-68, DOI 10.3402/ijch.v63i2.17702, PMID 15253482 | https://pubmed.ncbi.nlm.nih.gov/15253482/ | 203 | PARTIAL (cohort) | Antarctic winter-over DSM-IV incidence 5.2 %; B7 |
| <a id="eb2-76"></a>EB2-76 | Fisk WJ, Lei-Gomez Q, Mendell MJ 2007, "Meta-analyses of the associations of respiratory health effects with dampness and mold in homes", *Indoor Air* 17(4):284-96, DOI 10.1111/j.1600-0668.2007.00475.x, PMID 17661925 | https://pubmed.ncbi.nlm.nih.gov/17661925/ | 203 | STRONG (meta-analysis, observational) | Dampness/mould: 30–50 % more respiratory outcomes; B9 |
| <a id="eb2-77"></a>EB2-77 | Kercsmar CM, Dearborn DG, Schluchter M et al. 2006, "Reduction in asthma morbidity in children as a result of home remediation aimed at moisture sources", *Environ Health Perspect* 114(10):1574-80, DOI 10.1289/ehp.8742, PMID 17035145 | https://pubmed.ncbi.nlm.nih.gov/17035145/ | 203 | PARTIAL–STRONG (small RCT) | Moisture remediation: exacerbations 1/29 vs 11/33; B9 |
| <a id="eb2-78"></a>EB2-78 | Novikova N, De Boever P, Poddubko S et al. 2006, "Survey of environmental biocontamination on board the International Space Station", *Res Microbiol* 157(1):5-12, DOI 10.1016/j.resmic.2005.07.010, PMID 16364606 | https://pubmed.ncbi.nlm.nih.gov/16364606/ | 203 | PARTIAL (survey) | ISS microbial survey: Aspergillus, Penicillium; material biodegradation; B9 |
| <a id="eb2-79"></a>EB2-79 | Vonberg RP, Gastmeier P 2006, "Nosocomial aspergillosis in outbreak settings", *J Hosp Infect* 63(3):246-54, DOI 10.1016/j.jhin.2006.02.014, PMID 16713019 | https://pubmed.ncbi.nlm.nih.gov/16713019/ | 203 | STRONG (systematic review of outbreaks) | Construction-linked aspergillosis; <1 CFU/m³ infects high-risk; B9 |
| <a id="eb2-80"></a>EB2-80 | Baributsa D, Bakoye ON, Ibrahim B et al. 2020, "Performance of Five Postharvest Storage Methods for Maize Preservation in Northern Benin", *Insects* 11(8):541, DOI 10.3390/insects11080541, PMID 32824419 | https://pubmed.ncbi.nlm.nih.gov/32824419/ | 203 | PARTIAL (field trial) | Hermetic storage: no loss vs 10.3 % in woven bags; B10 |
| <a id="eb2-81"></a>EB2-81 | Kharel K, Mason LJ, Murdock LL et al. 2019, "Efficacy of Hypoxia Against Tribolium castaneum (Coleoptera: Tenebrionidae) Throughout Ontogeny", *J Econ Entomol* 112(3):1463-1468, DOI 10.1093/jee/toz019, PMID 31115471 | https://pubmed.ncbi.nlm.nih.gov/31115471/ | 203 | PARTIAL (lab, one species) | <2 % O₂ for ≥15 d kills all T. castaneum stages; B10 |
| <a id="eb2-82"></a>EB2-82 | Bingham GV, Hagstrum DW 2023, "Importance of Sanitation for Stored-Product Pest Management", *Insects* 15(1):3, DOI 10.3390/insects15010003, PMID 38276817 | https://pubmed.ncbi.nlm.nih.gov/38276817/ | 203 | PARTIAL (review) | Sanitation in stored-product pest management; B10 |
| <a id="eb2-83"></a>EB2-83 | Armstrong LR, Zaki SR, Goldoft MJ et al. 1995, "Hantavirus pulmonary syndrome associated with entering or cleaning rarely used, rodent-infested structures", *J Infect Dis* 172(4):1166, DOI 10.1093/infdis/172.4.1166, PMID 7561206 | https://pubmed.ncbi.nlm.nih.gov/7561206/ | 203 | Title-level only (no abstract) | Hantavirus from cleaning rodent-infested structures; B10 |
| <a id="eb2-84"></a>EB2-84 | Afandiyev INO 2022, "Mass Occupational Phosphine Poisoning of a Dry-Cargo Ship Crew: A Case Report", *Iran J Public Health* 51(6):1428-1431, DOI 10.18502/ijph.v51i6.9700, PMID 36447969 | https://pubmed.ncbi.nlm.nih.gov/36447969/ | 203 | PARTIAL (case report) | Phosphine fumigant: 3 crew deaths, no antidote; B10 |

# 7. Proposed placement (nothing moved yet; for the user to approve) — *merged 2026-10-09 (P0-32); chapter numbers rerouted to the real chapter map (see audit §13)*

| Target | What to add | From |
|---|---|---|
| Crisis 5 (medical crisis operations) | B5 no-doctor emergency pathways B5.1–B5.10; sepsis 1 h rule; stroke organised care; appendicitis antibiotics-first; background rates | Part 2 |
| Crisis 6 (outbreak/quarantine) | B1 outbreak trigger, expedient isolation, PPE reuse, investigation; B3 foodborne | Part 1 |
| Crisis 10 / 11 (behavioural health / conflict) | B7 suicide crisis, psychosis/agitation, panic communication | Part 3 |
| Crisis 2 / 3 (structure, air) | CO/toxic gas response (B6); leak → mould response (B9) | Parts 3–4 |
| Crisis 7 (food shortage) | Food-store pest trigger (B10-6) | Part 4 |
| Crisis 17 (water) | B2 water contamination response | Part 1 |
| Crisis 22 (drills) | Night CO drill; 'medic is a casualty' MCI drill; water drill; mould tabletop | Parts 1–4 |
| Crisis 25 (mass casualty, if it is the MCI chapter; else the existing MCI home) | B4 triage choice, re-triage, surge cache | Part 2 |
| Prep 3 (selection/crew) | ≥2 [S]-capable people; certificate checks at sealing (EB2-58) | Parts 2–3 |
| Prep 7 (closed air) | CO alarms in sleeping areas; outbreak ventilation power tier; no CO₂ as infection gauge | Parts 1, 3 |
| Prep 8 / 21 (structure, materials) | Condensation design, cleanable wet-room materials | Part 4 |
| Prep 9 (waste) | Bagged outbreak and mould waste | Parts 1, 4 |
| Prep 10 (behavioural health prep) | Means restriction, safety-plan training | Part 3 |
| Prep 12 (medical kits) | AEDs, tourniquets, TXA, auto-injectors, supraglottic airways, methanol antidote, MCI cache, rapid tranquillisation kit | Parts 2–3 |
| Prep 13 (records) | Paper backup records; at-risk register | Parts 3–4 |
| Prep 19 / 23 (stock) | PPE at 72 % attack rate ×2; MCI cache 25 % casualties | Parts 1–2 |
| Prep 22 (training) | Everyone: bleeding, choking, AED; 90-day refreshers; succession ≥3 deep | Parts 2–3 |
| Prep 25 (food) | Hermetic lots; low-oxygen treatment; no fumigants inside | Part 4 |
| Prep 32 (medicine supply) | Antidote and adrenaline expiry tracking | Parts 2–3 |
| Prep 35 (daily living) | Approved cleaning-product list; galley burn kits; child-resistant storage | Parts 2–3 |
| Register / tiebreaks | New P0 rows for MUSTs above; MISSION TIEBREAK rows (counts, intervals, depth rule); open user decision on prophylactic appendectomy | All |
| Bibliography | EB2-01..EB2-84 (§6) | — |
