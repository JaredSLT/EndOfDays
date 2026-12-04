# B1.2 Immediate actions — infectious outbreak (shared air)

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

