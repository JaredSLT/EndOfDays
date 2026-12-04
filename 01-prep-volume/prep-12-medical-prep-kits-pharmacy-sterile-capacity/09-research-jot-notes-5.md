# Research jot notes (5)
### Operate & fix — emergencies research (P0-32)

#### From [`emergencies-B-biomedical-2026-10-09-part2-mci-medical.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part2-mci-medical.md)

<!-- src: emergencies-B-biomedical-2026-10-09-part2-mci-medical.md L106 | applies: Crisis 5; Prep 12 | skip: 0 -->
<a id="src-eb-b4-8"></a>

##### B4.8 Defaults (proposed) — mass casualty, few medics

| # | Default | Evidence | Label |
|---|---|---|---|
| B4-1 | **MUST** pick one MCI triage system before sealing and train every [T] responder in it; **SHOULD** pick SALT (life-saving interventions first; lower under-triage) | EB2-29, EB2-30, EB2-27 | PARTIAL |
| B4-2 | **MUST** re-triage every casualty repeatedly; no first tag is final | EB2-27, EB2-26 | PARTIAL; 15-min interval MISSION TIEBREAK — SPECULATIVE |
| B4-3 | **MUST** keep [S] carers on immediate patients and give bleeding control, airway positioning and burn cooling to [T]/[E] responders | EB2-31, EB2-36 | PARTIAL |
| B4-4 | **MUST** keep a separate MCI cache sized for 25 % of the population as casualties at once | — | MISSION TIEBREAK — SPECULATIVE |
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part2-mci-medical.md L123 | applies: Crisis 5; Prep 12 | skip: 0 -->
<a id="src-eb-b5-0"></a>

##### B5.0 How often things go wrong (background rates) — medical emergency, no doctor

- EB2-55 Otani 2004 (Japanese Antarctic wintering teams 1956–2001, 1,236 people): "The total number of diseases was 4,760. The ratios of surgical-orthopedic, internal medical, and dental cases were 45%, 23%, and 13%"; "Only one death from a blizzard was recorded." — PARTIAL (selected healthy adults). **Derived (calculation):** 4,760 / 1,236 ≈ 3.9 recorded conditions per person per wintering year. A habitat of 100 people should expect hundreds of minor-to-moderate medical events per year, most of them injuries.
- EB2-56 Brown 2023 (US evacuations from Antarctica): "Reasons for evacuation included traumatic brain/head injury, behavioral health concerns, extremity injuries, pregnancy, and various other medical/surgical concerns." In a sealed habitat, every one of these must be handled inside.
- EB2-57 Iserson 2019: Antarctic doctors provide "out- and inpatient medical and dental care, performing laboratory tests and imaging" and "disaster planning, teaching, food service inspection, and public health officer" duties → one doctor is a single point of failure (B8).
- EB2-59 Antonsen 2022 (NASA Integrated Medical Model, PMC full text): "Medical risk in a mission is strongly correlated to both distance from Earth and mission duration"; "As missions extend beyond several months, the results suggest that the relative benefits from selecting very healthy people do not mitigate the potential for more and varied medical events with increasing time." — PARTIAL (model). → selection screening helps early; after months, capability (kit + trained people) matters more.
- EB2-60 Walton & Kerstman 2020 (IMM on ISS): evacuation and loss-of-life probabilities "were underestimated" by earlier sources — PARTIAL → plan with model-based estimates, not optimism.
- EB2-58 Wallace 2020 (Australian Antarctic expeditioners): "Over one-third of participants did not hold current first aid certificates at expedition commencement"; "confidence decreased as first aid scenarios became more complex." — PARTIAL.
- EB2-61 Anderson 2011 (257 workplace first-aiders): "many skills deteriorate rapidly over the course of the first 90 days"; suggests refreshing "every 90 days." — PARTIAL. (Existing rule 22.7-2: CPR/first-aid refresh at ≤6-month intervals, DL-74/DL-75. This evidence supports the cautious end: short skill refreshers every 90 days.)
- **What trained non-physicians achieve (overall):** EB2-36 Kotwal 2011 (75th Ranger Regiment, 419 casualties): "none were potentially survivable through additional prehospital medical intervention"; "Substantial prehospital care was provided by nonmedical personnel"; system "trains all personnel in Tactical Combat Casualty Care" — STRONG (military; different injury mix).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part2-mci-medical.md L241 | applies: Crisis 5; Prep 12 | skip: 0 -->
<a id="src-eb-b5-9"></a>

##### B5.9 Appendicitis (and other acute abdomen) — medical emergency, no doctor

- **Evidence**
  - EB2-52 Addiss 1990: "the lifetime risk of appendicitis is 8.6% for males and 6.7% for females"; "an estimated 36 incidental procedures are performed to prevent one case of appendicitis" — STRONG (population data). → in a sealed population of 100 over a lifetime, expect 6–9 cases.
  - EB2-50 CODA 2020 (1,552 adults): "antibiotics were noninferior to appendectomy"; "In the antibiotics group, 29% had undergone appendectomy by 90 days"; complications higher with an appendicolith ("20.2 vs. 3.6 per 100") — STRONG (RCT; diagnosis by CT, which the habitat lacks).
  - EB2-51 Salminen 2018 (APPAC, CT-confirmed uncomplicated cases): "the likelihood of late recurrence within 5 years was 39.1%" — STRONG.
  - EB2-54 Rogozov 2009 (BMJ case report, "Auto-appendectomy in the Antarctic"): the sole expedition doctor developed appendicitis and operated on himself — case only; shows the single-doctor failure mode (B8).
- **Immediate actions:** hour [T] — pain moving to the lower right abdomen, fever, vomiting, pain on movement → nothing by mouth until [S] review; antibiotics-first pathway per protocol (EB2-50, EB2-51); ultrasound if a trained operator exists. Day [S] — signs of rupture/sepsis (rigid abdomen, high fever, falling BP) → sepsis pathway (B5.7) and the surgery decision under Prep 12 gates. Expect ~1 in 3 to need surgery or recur (EB2-50, EB2-51) → the habitat needs [S] surgical capability or must accept that risk explicitly.
- **Prevention decision — closed (P0-32k, 2026-10-09):** not an open user decision. The general-population prophylactic-appendectomy MUST NOT in Current defaults stands. Antarctic practice is precedent only.
- **Supplies:** antibiotics for the antibiotics-first pathway (stewardship stock), portable ultrasound [S], surgical kit (existing Prep 12).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part2-mci-medical.md L267 | applies: Crisis 5; Prep 12; Prep 22 | skip: 0 -->
<a id="src-eb-b5-11"></a>

##### B5.11 Defaults (proposed) — medical emergency, no doctor

| # | Default | Evidence | Label |
|---|---|---|---|
| B5-1 | **MUST** plan medical capacity for ≈4 recorded conditions per person per year, most of them injuries | EB2-55 (derived) | PARTIAL |
| B5-2 | **MUST** train every able adult in bleeding control, choking response and AED use, with skill refreshers every 90 days (*P0-32f 2026-10-09: adopted; Prep 22 rule 22.7-2 ≤6-month full refresher stays as the floor*) | EB2-36, EB2-32, EB2-61, EB2-38 | STRONG (bleeding/AED); PARTIAL (interval) |
| B5-3 | **MUST** place AEDs so any point can be reached and returned from in ≤2 min, plus a spare | EB2-32 | STRONG (AED benefit); placement MISSION TIEBREAK — SPECULATIVE |
| B5-4 | **MUST** stock tourniquets at 1 per 2 people + 1 at every bunk/work area and the MCI cache; apply before shock | EB2-33, EB2-35 | STRONG; count MISSION TIEBREAK — SPECULATIVE |
| B5-5 | **SHOULD** give TXA early for significant trauma bleeding per [T/S] protocol | EB2-37 | STRONG |
| B5-6 | **MUST** teach packing and pressure for trunk/junctional bleeding (tourniquets cannot help most survivable bleeding deaths) | EB2-34 | STRONG |
| B5-7 | **SHOULD** stock supraglottic airways and train [T] in them rather than relying on intubation | EB2-39 | STRONG |
| B5-8 | **MUST NOT** use blind finger sweeps for choking | EB2-38 | PARTIAL |
| B5-9 | **MUST** give 20 min of cool running water within 3 h for burns and never ration burn-cooling water | EB2-40, EB2-41 | STRONG |
| B5-10 | **MUST** give antibiotics for open fractures | EB2-42 | STRONG; timing PARTIAL (EB2-43) |
| B5-11 | **MUST** stock adrenaline auto-injectors at every zone point, clinic and galley; **MUST NOT** give IV adrenaline except [S] | EB2-44 | STRONG; counts MISSION TIEBREAK — SPECULATIVE |
| B5-12 | **MUST** give the first antibiotic dose within 1 h of suspected sepsis | EB2-45 | STRONG |
| B5-13 | **MUST** run organised stroke care (positioning, swallow screen, early rehab) from day 1; aspirin is an [S] decision without imaging | EB2-46, EB2-48, EB2-47 | STRONG / PARTIAL; aspirin rule MISSION TIEBREAK — SPECULATIVE |
| B5-14 | **SHOULD** use antibiotics-first for suspected appendicitis where surgery is unavailable, expecting ~1 in 3 to fail or recur | EB2-50, EB2-51 | STRONG (diagnosis by CT in trials → PARTIAL transfer) |
| B5-15 | **MUST** treat dental abscess by drainage or extraction first; antibiotics only for spreading or systemic infection | EB2-53 | PARTIAL |
| B5-16 | **SHOULD** give aspirin for suspected heart attack per stocked protocol | EB2-49 | STRONG |
| B5-17 | Prophylactic appendectomy before sealing → decided P0-32k 2026-10-09: not for the general population. The general-population MUST NOT stands | EB2-52, EB2-54 | decided; not an open user decision |
<!-- /src -->

