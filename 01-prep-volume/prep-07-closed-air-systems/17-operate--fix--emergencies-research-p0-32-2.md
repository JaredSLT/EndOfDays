# Operate & fix — emergencies research (P0-32) (2)
#### From [`emergencies-B-biomedical-2026-10-09-part1-infection.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part1-infection.md)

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

#### From [`emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md)

<!-- src: emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md L105 | applies: Crisis 2; Crisis 5; Prep 7; Prep 35 | skip: 0 -->
<a id="src-eb-b6-8"></a>

##### B6.8 Defaults (proposed) — poisoning

| # | Default | Evidence | Label |
|---|---|---|---|
| B6-1 | **MUST** fit independent audible CO alarms in every sleeping area and every space with a heat/electrical fire risk (*P0-32h 2026-10-09: merged with C2-T10 into one CO-alarm rule*) | EB2-62 | PARTIAL; placement MISSION TIEBREAK |
| B6-2 | **MUST** evacuate the space first and treat CO with high-flow normal-pressure oxygen; do not plan around hyperbaric oxygen | EB2-63 | STRONG ('not established') |
| B6-3 | **MUST** check everyone who shared the air, not only the sick | EB2-62, EB2-67 | PARTIAL / SPECULATIVE |
| B6-4 | **MUST** ban mixing cleaning products; store bleach apart from ammonia products | EB2-67, EB2-68 | PARTIAL |
| B6-5 | **MUST** stock a methanol antidote (fomepizole, with ethanol as backup) and treat a methanol case as a cluster | EB2-64 | PARTIAL |
| B6-6 | **MUST NOT** give activated charcoal routinely; [S] may consider it within 1 h only with an intact or protected airway | EB2-65 | PARTIAL |
| B6-7 | **MUST** keep medicines and chemicals in child-resistant containers in locked stores | EB2-66 | PARTIAL |
<!-- /src -->

