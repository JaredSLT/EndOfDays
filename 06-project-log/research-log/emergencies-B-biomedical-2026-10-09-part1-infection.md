# Emergencies track B — Part 1: infectious outbreak, water contamination, foodborne outbreak (2026-10-09)

*Jot notes only. Research log; not chapter text. Parent file: [emergencies-B-biomedical-2026-10-09.md](emergencies-B-biomedical-2026-10-09.md) (ranking, defaults summary, bibliography rows, placement). Tags [E]/[T]/[S] and MUST/SHOULD/MAY per [how to read](../../00-front-matter/how-to-read.md). Every quote is verbatim from the PubMed abstract (or PMC full text where marked) and was checked by script. 'Existing' = already in the wiki; not repeated, only deepened.*

---

## B1. Infectious outbreak spreading through shared air

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L12 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b1-1"></a>

##### B1.1 What happens — infectious outbreak (shared air)

- **Mechanism.** One infectious person puts infectious particles into the shared air. Everyone breathing that air takes a dose. In a sealed habitat the same air is recirculated, so one case can reach every compartment on the same air loop.
  - Wells–Riley (named in EB2-04): risk of infection P = 1 − exp(−I·q·p·t / Q). I = infectors, q = infectious 'quanta' per hour, p = breathing rate, t = exposure time, Q = clean-air supply. The model is published method; the numbers below are an illustration only — **SPECULATIVE**.
  - Illustration (assumed numbers, not data): 1 infector, q = 10 quanta/h, p = 0.5 m³/h, t = 8 h, module 500 m³. Clean-air delivery 500 m³/h (1 air change/h equivalent) → dose 0.08 → P ≈ 7.7 %. At 2,000 m³/h (4 equivalent changes/h) → dose 0.02 → P ≈ 2 %. Lesson: risk falls in proportion to clean-air delivery per person.
  - **Sealed-habitat trap (SPECULATIVE, reasoned):** EB2-04 estimates the "rebreathed fraction" from CO₂, assuming outdoor air dilutes it. In a sealed habitat CO₂ is removed by scrubbers, not by dilution. Low CO₂ therefore does **not** mean clean air. Pathogen removal comes only from filtration, UV and surface die-off. Do not use CO₂ readings as an infection-risk gauge.
- **Evidence that shared recirculated air spreads disease:**
  - EB2-01 Riley 1978 (measles school): "The index case was a girl in second grade who produced 28 secondary cases in 14 different classrooms. Organisms recirculated by the ventilating system were strongly implicated." — PARTIAL (school, not sealed habitat; strong mechanism).
  - EB2-01: "the index case produced approximately 93 units of airborne infection (quanta) per minute" — one 'super-spreader' can seed a whole air loop.
  - EB2-02 Li 2007 (systematic review, 40 studies): "There is strong and sufficient evidence to demonstrate the association between ventilation, air movements in buildings and the transmission/spread of infectious diseases such as measles, tuberculosis, chickenpox, influenza, smallpox and SARS." — STRONG (association).
  - EB2-02: "There is insufficient data to specify and quantify the minimum ventilation requirements in hospitals, schools, offices, homes and isolation rooms" → minimum clean-air rate for a habitat = MISSION TIEBREAK.
  - EB2-03 Moser 1979 (airliner on ground, ventilation off 3 h, 54 people): "Within 72 hours, 72 per cent of the passengers became ill" and "The airplane ventilation system was inoperative during the delay and this may account for the high attack rate." — PARTIAL. **Habitat lesson:** a power or fan failure during an outbreak raises spread; outbreak = protect air-handling power (link Crisis 29 load-shed order).
- **Clean-air tools that worked:**
  - EB2-06 Escombe 2009 (TB ward, guinea-pig air sampling, 535 days): "35% (106/304) of guinea pigs in the control group developed TB infection, and this was reduced to 14% (43/303) by ionizers, and to 9.5% (29/307) by UV lights"; "UV lights prevented 70% of TB infection". Conclusion: "Provided there is adequate mixing of room air, upper-room UV light is an effective, low-cost intervention" — STRONG (real ward, measured infection).
  - EB2-05 Escombe 2007: open windows gave "median ventilation of 28 air changes/hour (ACH), more than double that of mechanically ventilated negative-pressure rooms ventilated at the 12 ACH"; Wells–Riley predicted "39% of susceptible individuals would become infected following 24 h of exposure" in mechanically ventilated rooms — PARTIAL (no outside air in a sealed habitat; the 12 ACH figure is the hospital reference point).
  - EB2-08 Lindsley 2021 (simulated room): two HEPA cleaners "reduced overall exposure to simulated exhaled aerosol particles by up to 65% without universal masking"; "universal masking reduced the combined mean aerosol concentration by 72%"; combined "by up to 90%"; "most effective when they were close to the aerosol source" — PARTIAL (simulation).
- **Silent spread (why symptom watch alone fails):**
  - EB2-11 Kasper 2020 (aircraft carrier, 4,779 crew): "1271 crew members (26.6% of the crew) tested positive"; "more than 1000 infections were identified within 5 weeks"; "76.9% (978 of 1271) had no symptoms at the time that they tested positive"; "Crew members who worked in confined spaces appeared more likely to become infected." — STRONG (whole-crew follow-up).
  - EB2-09 Mizumoto 2020 (Diamond Princess, 3,711 aboard): "The estimated asymptomatic proportion was 17.9%"; "Most infections occurred before the quarantine start." — PARTIAL (model).
  - Existing GO-25 (Rocklöv): isolation and quarantine prevented many cases; early evacuation would have been far better → already drives the 'smallest separate-air cohorts early' rule (P0-25f). Not repeated.
  - EB2-10 Moriarty 2020 (cruise ships): "more than 800 laboratory-confirmed cases among passengers and crew, including 10 deaths. Transmission occurred across multiple voyages" → infection persists in the closed system between "voyages"; cleaning and a gap are needed before re-use of a cohort space — PARTIAL.
- **Vaccination is not a wall:** EB2-12 Earhart 2001 (navy ship): outbreak "despite 95% of the crew's having been appropriately vaccinated"; "Virus isolated from ill crew members was antigenically distinct from the vaccination strain. With an attack rate of 42%" — PARTIAL. Pre-sealing vaccination (existing P0-31 rule) reduces but does not remove risk; strains drift.
- **Isolated populations lose immunity:**
  - EB2-15 Nygaard 2023 (1918–20 influenza, remote Sámi areas): "areas dominated by Sámi experienced 3-5 times higher mortality than the country's average"; "geographic isolation caused higher mortality among the elderly in the first and second waves, and among children in the first wave." — PARTIAL (historical; confounded by poverty, housing).
  - Existing GO-27/GO-28 (Antarctic colds after isolation; newcomers import colds). **Habitat lesson (SPECULATIVE extrapolation):** after years sealed, the population is immunologically naive. A pathogen arriving later (reopen, newcomer, a dormant agent) may hit every age group hard. Plan severity for all ages, not only the old.
- **Biosphere 2 health record (the only long sealed-habitat human record):**
  - EB2-13 Walford 1996: "Major medical problems encountered during the 2 yr included adaptation to a low-calorie (1800-2200 kcal.d-1 per person) but otherwise nutritionally adequate diet, with substantial weight loss (18% for men, 10% for women), and a declining oxygen atmosphere (down to 14.2%)." — PARTIAL (8 people). Infectious outbreak is **not** among the major problems the abstract names. With 8 people and no newcomers, absence of outbreaks is expected and does not prove sealed habitats are safe from them.
  - EB2-14 Lassinger 2004: a participant developed "an unusual gait disorder and progressive motor neuron disease after residing for 2 years within Biosphere 2"; authors "postulate that this unusual syndrome resulted from chronic hypoxia possibly coupled with carbon monoxide and nitrous oxide exposure" — SPECULATIVE (single case, causation unproven). Relevant to B6 (CO) and to life-support monitoring.
- **Warning signs.** Two or more people with fever, cough or vomiting within 72 h in the same air zone, work team, or meal group; a rise in sick-call numbers above the zone baseline; absenteeism from a shift. Asymptomatic share can be 18–77 % (EB2-09, EB2-11), so a cluster is always bigger than it looks.
- **Timeline to danger.** Influenza-like agents: most infections within 72 h of a shared exposure (EB2-03). Large crowded crew: >1,000 infections in 5 weeks (EB2-11). Incubation spread by pathogen: existing QE-10 (under 1 day to ~12.5 days). Medic team infected = care capacity collapses within the first week (SPECULATIVE).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L47 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b1-2"></a>

##### B1.2 Immediate actions — infectious outbreak (shared air)

- **First minutes [E]**
  - Anyone with fever + cough, vomiting or diarrhoea: put on a mask, tell the duty medic, stay in own quarters or the nearest designated sick room. Do not go to the galley or shared rooms.
  - Wash hands with soap (existing GO-35).
  - Do not switch off fans or air handlers 'to stop spread': airflow with filtration lowers dose (EB2-02, EB2-03).
- **First hour [T]**
  - Duty medic confirms a possible cluster (≥2 linked cases, or 1 case of a severe/unknown illness).
  - Activate Crisis 6 + Crisis 5 under one incident command (existing Pattern A).
  - Move the sick into the isolation room or expedient isolation zone (B1.3). Masks for everyone in the affected air zone.
  - List contacts: same quarters, same shift, same meal sitting, same air zone in the past 72 h (or incubation window if known).
  - Turn on all portable HEPA units and upper-room UV in the affected zone; check the main air loop filters are seated (Crisis 3 air fault tree).
  - Close dampers between air zones if the design allows, **only** if this keeps CO₂ removal and O₂ supply working in every zone (air life support outranks infection control; Crisis 3 order).
  - Protect power to fans, HEPA and UV (Crisis 29 load-shed: put them on the same tier as CO₂ removal during an outbreak — MISSION TIEBREAK).
- **First day [T/S]**
  - Start an outbreak log and line list (B1.6 outbreak investigation steps).
  - Split exposed people into the smallest separate-air cohorts that the habitat can support (existing P0-25f; EB2-09 shows most spread happens before control starts, so speed matters).
  - Assign care roles: one carer per cohort where possible; carers do not move between cohorts.
  - Split the medical team across zones so one exposure cannot remove all of them (B8).
  - Food delivered to cohorts; meals no longer shared across cohorts.
  - Check PPE stock and burn rate (B1.4); start reuse rules if stock < 30 days at current burn (MISSION TIEBREAK).
  - Tell everyone what is known, what is not, and the next update time (B7 panic evidence: information prevents disorder).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L74 | applies: Crisis 6; Prep 7 | skip: 0 -->
<a id="src-eb-b1-3"></a>

##### B1.3 Containment: isolation rooms and negative pressure without a hospital — infectious outbreak (shared air)

- **Ranking of options (best → fallback):** pre-built quarantine module with its own filtered air (existing P0-25) → dedicated isolation room with HEPA exhaust → expedient 'zone-within-zone' curtain enclosure → cohort-in-place with masks + HEPA + UV.
- **Expedient isolation evidence:** EB2-07 Mead 2004: "A portable high-efficiency particulate air filtration unit and full-length plastic curtains established a 'zone-within-zone' protective environment"; "The best-performing designs showed no measurable source migration out of the inner isolation zone and mean respirable particle counts up to 87% lower at the health care worker position(s)"; built in "fewer than 3 person-hours" — PARTIAL (simulated aerosol, hospital room). → the habitat can make an isolation zone from stock parts in hours.
- **'Negative pressure' in a sealed habitat (SPECULATIVE design logic):**
  - There is no outside to exhaust to. Negative pressure means: a fan pulls air **out of** the isolation room through a HEPA filter and returns the filtered air to the corridor or main loop, so air leaks **into** the room through door gaps, never out.
  - Check direction with a tissue or smoke at the door gap at every shift [E]. Record it.
  - The room's exhaust filter is a contaminated item: change only in PPE, bag, and treat as infectious waste (Prep 10 hazardous waste).
  - Put upper-room UV in the isolation room and in the corridor next to it (EB2-06), out of direct line of sight; UV lamp hours tracked like water UV lamps (Crisis 3 water monitoring).
  - Patient wears a mask when anyone enters, if they can tolerate it (EB2-08: source masking 72 %).
- **Cohorting rules (process, PARTIAL):** confirmed cases together; suspected separately; exposed-well separately; never put a suspected case in with confirmed cases. INTERNAL vs ENTRY cohorts stay separate (existing Crisis 6.2 label rule).
- **Movement:** one-way routes; no shared bathrooms between cohorts where avoidable; if shared, clean between cohorts.
- **Surfaces:** clean high-touch surfaces daily; existing hygiene rules (no spray cleaners routinely, Prep 35) still apply; disinfectant only for outbreak use, never mixed (B6 chloramine).
<!-- /src -->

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

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L110 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b1-5"></a>

##### B1.5 Keeping people safe — infectious outbreak (shared air)

- Existing care-in-quarantine rules (Crisis 6 §4.3) stand: food, water, light, contact, no loss of credits.
- Chronic medicines continue in isolation; check stocks follow the person.
- Children isolated with a carer, never alone (Crisis 13).
- Watch for mental-health harm from long holds (existing EB-35); daily check-in call.
- Protect the medic team first among the well: split shifts, PPE priority, rest (B8).
- Severe illness: Crisis 5 triage rules (existing EB-13/EB-14 limits on scoring). Sepsis pathway B5.7.
- Deaths: existing Crisis 11 infectious-death rules (GO-36, NR-18).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L124 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b1-6"></a>

##### B1.6 Fix, outbreak investigation, recovery and "over" — infectious outbreak (shared air)

- **Outbreak investigation steps (process; EB2-19 Reingold 1998 frames the purpose: investigations "can help identify the source of ongoing outbreaks and prevent additional cases" — PARTIAL, perspective piece).** Standard field-epidemiology sequence (PARTIAL; process consensus, not trial-tested):
  1. Confirm it is real (more cases than the usual baseline for this zone and season).
  2. Write a case definition (symptoms + time + place), with confirmed / probable / suspected.
  3. Find cases actively (ask every cohort daily; check sick-call log; check absent workers).
  4. Line list + epidemic curve by day of onset + map by air zone, quarters, work team, meal sitting, water outlet.
  5. Form a hypothesis (air zone? one food? one water outlet? one person?).
  6. Test the hypothesis: compare ill vs well exposure (attack rate per exposure). With 50–150 people, a simple 2×2 table is enough.
  7. Control measures **in parallel** from step 1 — do not wait for proof.
  8. Sample (air filter swabs, water, food lots) where a test exists; portable DNA sequencer MAY help identify (existing NX-25).
  9. Record and hotwash (existing Crisis 6.5, Crisis 22).
- **Fix:** replace main air-loop filters after the outbreak, in PPE (filters hold pathogens); clean and leave cohort spaces empty before reuse (EB2-10 cross-voyage spread); check UV lamp output.
- **Over:** existing P0-25g rule (2× maximum incubation as floor, ≥95 % modelled confidence, staged reopening, surveillance). Not repeated.
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L143 | applies: Prep 7; Prep 12; Prep 23; Crisis 22 | skip: 0 -->
<a id="src-eb-b1-7"></a>

##### B1.7 Prevention and preparedness — infectious outbreak (shared air)

- **Prep counterpart:** Prep 7 (air: HEPA on main loop, isolation-room exhaust, UV), Prep 10 (hygiene), Prep 12 (isolation room, PPE), Prep 23 (PPE stock), Prep 25 (quarantine module).
- **Design (Prep 7) MISSION TIEBREAK:** each air zone able to run on its own filtration; a dedicated isolation room with HEPA exhaust returning to the main loop; upper-room UV in clinic, isolation room, galley and sleeping corridors; spare portable HEPA units = 1 per 10 people + 2 (cautious).
- **Drills:** existing quarterly quarantine drill (P0-20c) + practise building an expedient isolation zone in ≤ 3 h (EB2-07 benchmark) once a year; tissue test for airflow direction at every drill.
- **Supply list (no costs):** fitted respirators (disposable + elastomeric with spare filters), fit-test kit, surgical masks, gloves (2 sizes per person), washable gowns + disposable gowns, eye protection, portable HEPA units + spare filters, upper-room UV fixtures + spare lamps + UV meter, clear plastic sheeting + tape + zip doors, tissue/smoke test sticks, thermometers (non-contact + clinical), pulse oximeters, soap, hand rub (existing Prep 32), bleach for outbreak cleaning only, infectious-waste bags, line-list forms and epidemic-curve sheets (printed).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L154 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b1-8"></a>

##### B1.8 Case studies (summary) — infectious outbreak (shared air)

| Case | What happened | Lesson | Source |
|---|---|---|---|
| School measles 1974 | 1 child → 28 cases in 14 classrooms via recirculated air | Recirculated air links every room on the loop | EB2-01 |
| Airliner 1977 | Ventilation off 3 h; 72 % ill in 72 h | Fan failure during an outbreak multiplies spread | EB2-03 |
| Navy ship 1996 | 42 % attack despite 95 % vaccinated | Vaccination before sealing is not enough | EB2-12 |
| Diamond Princess 2020 | 634 positive by 20 Feb; most infected before quarantine | Act on the first cluster, not on confirmation | EB2-09, GO-25 |
| USS Theodore Roosevelt 2020 | 26.6 % infected; 76.9 % symptom-free at test | Symptom watch misses most cases | EB2-11 |
| Cruise ships 2020 | Spread across multiple voyages | Clean and rest a space before reusing it | EB2-10 |
| Antarctic stations | Colds after 17 weeks sealed; newcomers import colds | Isolation is not sterility | GO-27, GO-28 |
| 1918 remote Sámi | 3–5× national mortality; elderly and children hit | Isolated populations lose immunity | EB2-15 |
| Biosphere 2 | Main problems diet and falling O₂; one later neurological case | The only long human sealed record had no named outbreak with 8 people | EB2-13, EB2-14 |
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

---

## B2. Contamination of the water supply

*Existing and not repeated: Crisis 3 §3.8 / Crisis 6 §6.6 'unsafe drinking water' fault tree, monitoring schedule, degraded modes, rebuild; LW-13/LW-14 positive test → treat as contaminated; never ration below 5.3 L/p/d (EB-27). This section adds the outbreak side: detection from people, cut-off, alternate supply, and evidence from real waterborne disasters.*

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L201 | applies: Crisis 3; Crisis 6 | skip: 0 -->
<a id="src-eb-b2-1"></a>

##### B2.1 What happens — water-supply contamination

- **Mechanism.** Faecal or chemical contamination enters the drinking water (cross-connection with urine/greywater, filter or membrane breach, disinfectant loss, biofilm, contaminated reserve tank). In a closed loop, every user drinks from the same source, so attack rates can be very high and the source keeps recirculating until found.
- **Evidence**
  - EB2-21 Mac Kenzie 1994 (Milwaukee): "There were marked increases in the turbidity of treated water at the city's southern water-treatment plant from March 23 until April 9"; "We estimate that 403,000 people had watery diarrhea attributable to this outbreak"; "Water-quality standards and the testing of patients for cryptosporidium were not adequate to detect this outbreak." — STRONG. → turbidity rise is an early warning; standard tests can miss parasites (existing note: chlorine alone does not kill Cryptosporidium).
  - EB2-21: "The median duration of illness was 9 days (range, 1 to 55)"; "The median maximal number of stools per day was 12" → a waterborne outbreak takes people off work for over a week and surges the waste system (existing 1.5 L/event sizing).
  - EB2-22 Hoxie 1997: deaths with cryptosporidiosis rose from 4 to 54 in the 2 years after, "of whom 85% had acquired immunodeficiency syndrome (AIDS)"; "Waterborne outbreaks of cryptosporidium infection can result in significant mortality, particularly among immunocompromised populations." — STRONG → protect the immunocompromised first (boiled/reserve water for them at the first sign).
  - EB2-20 Hrudey 2003 (Walkerton): "An estimated 2,300 people became seriously ill and seven died"; recurring themes "uncomfortably reminiscent of waterborne outbreaks that have occurred elsewhere" — STRONG (inquiry-based review).
  - EB2-23 Clasen 2015 (Cochrane, 55 studies, >84,000 people): point-of-use "filtration systems probably reduce diarrhoea by around a half (RR 0.48"; home chlorination "RR 0.77"; SODIS "RR 0.62"; "larger effects were seen in trials with higher adherence, and trials that provided a safe storage container." — STRONG (moderate quality for filtration).
  - EB2-25 Franer 2020 (Norway boil-water advisory): "Effective compliance with the BWA was thus 92.3%"; "The main reason for non-compliance was perceived low or no risk of getting sick from the water (34.2%)." — PARTIAL → explain the risk; ~8 % won't comply unless the habitat removes the choice (shut contaminated taps).
- **Warning signs.** From water: turbidity up, chlorine residual down, H₂S strip or E. coli positive, odour/taste/colour change, conductivity/TOC drift (existing monitoring). From people: diarrhoea/vomiting in people who share nothing but water; cases spread across all zones on the same day.
- **Timeline.** Bacterial: hours–3 days. Cryptosporidium: illness lasts ~9 days (EB2-21). Chemical: minutes–hours.
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L218 | applies: Crisis 3; Crisis 6 | skip: 0 -->
<a id="src-eb-b2-2"></a>

##### B2.2 Immediate actions — water-supply contamination

- **First minutes [E]:** on a failed water test or a cluster with no shared food: stop drinking from the suspect outlet; switch to boiled or reserve water (existing rule); tag the taps 'DO NOT DRINK'.
- **First hour [T]:**
  - Close isolation valves to the suspect string/tank; physically shut or tag contaminated taps so non-compliance cannot happen (EB2-25).
  - Give the immunocompromised, pregnant, infants and the very old sealed reserve water first (EB2-22).
  - Start the line list with 'which outlet, which tank, when' (B1.6 steps).
  - Sample water: suspect outlet, upstream tanks, reserve, each treatment stage. Keep a retained sample.
  - ORS to anyone with diarrhoea who can drink (existing LM-07 rule).
- **First day [T/S]:**
  - Follow the existing 'unsafe drinking water' fault tree to the source.
  - Point-of-use filter + safe closed container per household if the main string is suspect (EB2-23).
  - Surge waste handling (existing 1.5 L/event; dedicated toilets for the ill).
  - Daily public update: what is safe to drink, where, until when (EB2-25).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L237 | applies: Crisis 3; Crisis 6 | skip: 0 -->
<a id="src-eb-b2-3"></a>

##### B2.3 Containment — water-supply contamination

- Cut off the source before cleaning anything downstream.
- Do not return the contaminated string to service until the fix and two clear tests (existing [S] second sign-off).
- Assume biofilm downstream: shock-chlorinate stores and lines (existing).
- Waste from cases: treat as outbreak excreta; no crop use until treatment time met (existing P0-31i).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L248 | applies: Crisis 3; Crisis 6 | skip: 0 -->
<a id="src-eb-b2-4"></a>

##### B2.4 Keeping people safe — water-supply contamination

- Never ration below 5.3 L/p/d accessible for drink + food during the switch (existing EB-27).
- Boiling: energy cost — prefer filtration + chlorination at point of use for volume; reserve boiling for infants and the immunocompromised if power is tight (SPECULATIVE trade-off).
- Watch dehydration in children and elders daily.
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L258 | applies: Crisis 3; Crisis 6 | skip: 0 -->
<a id="src-eb-b2-5"></a>

##### B2.5 Fix, recovery, over — water-supply contamination

- Fix the root cause (cross-connection, breach, dose pump, biofilm).
- Over: (a) source fixed and verified, (b) two consecutive clear E. coli tests at every outlet on that string ≥ 24 h apart, (c) no new cases for 2× the longest incubation of the suspected agent (existing P0-25g logic). Numeric test spacing = MISSION TIEBREAK — SPECULATIVE.
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L267 | applies: Prep 8; Crisis 22 | skip: 0 -->
<a id="src-eb-b2-6"></a>

##### B2.6 Prevention and preparedness — water-supply contamination

- **Prep counterpart:** Prep 8 (two dissimilar treatment lines, reserve, tests), Prep 10 (no cross-connection with urine/greywater).
- **Drill:** yearly "contaminated water" functional drill: valve isolation, tagging, switch to reserve, point-of-use filters out of store, within 1 h (MISSION TIEBREAK).
- **Supply list:** point-of-use filters (≥1 per household + spares), safe-storage containers with tap, chlorine test kit, E. coli test kits, H₂S strips, turbidity tube/meter, 'DO NOT DRINK' tags and tap locks, reserve water (existing 90-day rule), ORS (existing).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L277 | applies: Crisis 3; Crisis 6 | skip: 0 -->
<a id="src-eb-b2-7"></a>

##### B2.7 Case studies — water-supply contamination

| Case | Lesson | Source |
|---|---|---|
| Milwaukee 1993 | Turbidity warned for 2+ weeks; routine tests missed the parasite; 403,000 ill | EB2-21 |
| Milwaukee deaths | Immunocompromised died most | EB2-22 |
| Walkerton 2000 | 2,300 seriously ill, 7 died; failures repeat across outbreaks | EB2-20 |
| Norway boil advisory | 92 % complied; non-compliers thought risk was low | EB2-25 |
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L290 | applies: Crisis 3; Crisis 6; Prep 8 | skip: 0 -->
<a id="src-eb-b2-8"></a>

##### B2.8 Defaults (proposed) — water-supply contamination

| # | Default | Evidence | Label |
|---|---|---|---|
| B2-1 | **MUST** treat a sustained rise in treated-water turbidity as a contamination warning and switch drinking to the alternate supply until explained | EB2-21 | STRONG |
| B2-2 | **MUST** physically shut or lock contaminated taps, not rely on notices alone | EB2-25 | PARTIAL |
| B2-3 | **MUST** give the immunocompromised, infants, pregnant people and elders reserve or boiled water first | EB2-22 | PARTIAL (observational mortality data) |
| B2-4 | **MUST** stock point-of-use filters and safe-storage containers for every household | EB2-23 | STRONG |
| B2-5 | **SHOULD** declare a water outbreak over only after source fix, two clear tests ≥24 h apart, and no new cases for 2× incubation | existing P0-25g logic | MISSION TIEBREAK — SPECULATIVE |
| B2-6 | **SHOULD** run a yearly 1-hour contaminated-water functional drill | — | MISSION TIEBREAK — SPECULATIVE |
<!-- /src -->

---

## B3. Foodborne outbreak

*Existing and not repeated: botulism (LF-34), aflatoxin and mouldy grain (LF-36), canning rules, Prep 35 kitchen hygiene, DL-19 kitchen pathogens.*

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L311 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b3-1"></a>

##### B3.1 What happens — foodborne outbreak

- **Mechanism.** One contaminated food lot or one infected food worker exposes everyone who eats that sitting. In a habitat with one central galley, a single shift's meal can expose most of the population.
- **Evidence:** EB2-24 Hall 2014 (CDC, 1,008 outbreaks): norovirus caused "48% of all foodborne outbreaks with a single known cause"; "food workers were implicated as the source in 70%"; "most resulted from food contaminated during preparation (92%) and food consumed raw (75%)"; recommended "excluding ill staff members from working until ≥48 hours after symptom resolution" — STRONG (surveillance, large n).
- **Warning signs.** Vomiting/diarrhoea in several people 12–72 h after the same meal sitting (norovirus-type); neurological signs (double vision, drooping eyelids, difficulty swallowing) after preserved food = botulism (existing Crisis 5 rule).
- **Timeline.** Hours (toxins) to 1–3 days (viral, bacterial).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L322 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b3-2"></a>

##### B3.2 Immediate actions — foodborne outbreak

- **Minutes [E]:** stop serving the suspect dish; keep the leftovers (label, chill, do not discard); ill food workers leave the galley at once.
- **Hour [T]:** list who ate what at the last 3 sittings; compare ill vs well (attack rate per food — B1.6 step 6); hold suspect lots; ORS for the ill.
- **Day [T/S]:** deep-clean galley (vomit is infectious; clean in gloves + mask, bleach for outbreak only); identify the lot or worker; trace the lot to stores; check other servings from the same lot.
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L332 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b3-3"></a>

##### B3.3 Containment and safety — foodborne outbreak

- Ill food workers excluded until ≥48 h after symptoms stop (EB2-24).
- Shift kitchen work to a healthy back-up team (Prep 3 skill matrix needs ≥2 trained cooks per sitting — existing redundancy logic).
- If a whole stored lot is suspect: quarantine it; calorie check; Crisis 7 rationing review if the lot is a large share of stores (mirror of crop rule >20 %).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L342 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b3-4"></a>

##### B3.4 Fix, recovery, over — foodborne outbreak

- Over: no new cases for 2× the longest incubation of the suspected agent; galley cleaned; the cause recorded. Hotwash.
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L350 | applies: Prep 9; Prep 23; Prep 35 | skip: 0 -->
<a id="src-eb-b3-5"></a>

##### B3.5 Prevention, preparedness, supplies — foodborne outbreak

- **Prep counterpart:** Prep 35 (kitchen), Prep 9 (food), Prep 23 (lot tracking).
- Kitchen workers report vomiting/diarrhoea before shift; no penalty for reporting (existing just-culture rule, Crisis 22).
- Keep a retained sample of each cooked batch for 72 h, chilled (MISSION TIEBREAK — SPECULATIVE; common catering practice, no outcome study found).
- Lot numbers on all stored food so a bad lot can be traced.
- **Supplies:** food thermometers, labelled sample containers, lot labels, gloves, bleach (outbreak only), ORS.
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L362 | applies: Crisis 6; Prep 9 | skip: 0 -->
<a id="src-eb-b3-6"></a>

##### B3.6 Defaults (proposed) — foodborne outbreak

| # | Default | Evidence | Label |
|---|---|---|---|
| B3-1 | **MUST** exclude ill food workers until ≥48 h after symptoms stop, with no loss of credits | EB2-24 | PARTIAL (surveillance) |
| B3-2 | **MUST** keep suspect leftovers and run a who-ate-what comparison on the first day | EB2-24, EB2-19 | PARTIAL |
| B3-3 | **SHOULD** keep a chilled retained sample of each cooked batch for 72 h | — | MISSION TIEBREAK — SPECULATIVE |
| B3-4 | **MUST** label stored food by lot so a bad lot can be traced and held | — | MISSION TIEBREAK — SPECULATIVE |
<!-- /src -->
