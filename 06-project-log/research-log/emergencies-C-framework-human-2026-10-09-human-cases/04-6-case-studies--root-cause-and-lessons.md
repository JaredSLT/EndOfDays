# 6. Case studies — root cause and lessons

| Case | What happened (quoted) | Root cause (quoted / labelled) | Lessons → defaults | ID | Label |
|---|---|---|---|---|---|
| **Apollo 1** (1967) | "16.7 pounds per square inch absolute, 100-percent oxygen atmosphere" → test conditions "extremely hazardous"; "Death of the crew was from asphyxia due to inhalation of toxic gases due to fire" | Hatch "could not be opened prior to rupture"; "No procedures for this type of emergency had been established"; "Emergency fire, rescue and medical teams were not in attendance" | Write a card for every hazardous test (C-DP-27); egress must work in seconds; standby rescue for hazardous work; oxygen-enriched atmospheres = fire design case | EC-14 | STRONG (official board) |
| **Apollo 13** (1970) | Tank failure → lost O₂ / power; "necessary to use the LM as a 'lifeboat'" | "not the result of a chance malfunction in a statistical sense, but rather resulted from an unusual combination of mistakes, coupled with a somewhat deficient and unforgiving design"; fix: "adding a third tank in a different bay" | Common-cause check (C-HA-4); lifeboat power-down (C-CF-5); plan cell (C-CF-8); CO₂ adapter improvisation = LA-27 (existing) | EC-12, EC-13 | STRONG |
| **Soyuz 11** (1971) | "the capsule's air escaped in less than one minute"; "They were not wearing pressure suits" | Valve opened at separation; manual closing "took several minutes" | Protection must be worn during high-risk phases (suits/masks staged and worn, not stowed); "would have survived… if they had been properly wearing" suits (with Columbia) | EC-21, EC-22 | STRONG |
| **Mir fire** (Feb 1997) | Oxygen candle fire; it "cut off access to one of the two Soyuz escape vehicles"; "Linenger's first mask failed to activate quickly enough" | Fire in fan-mixed volume; escape path single-sided | Two routes to two refuges (C-DP-4); test masks, stage spares at each refuge (C-DP-35 below); train everyone equally (C-DP-30, EC-20) | EC-17, EC-18, EC-20 | PARTIAL–STRONG |
| **Mir collision** (Jun 1997) | Progress hit Spektr; crew met "masses of tubes and cables that had been routed through the hatch" and covers "tied out of the way" | Hatch obstructed by routine convenience | No cables through hatches; covers free (C-DP-2, C-DP-3) | EC-19 | PARTIAL |
| **Skylab 4** (1973–74) | Workload dispute misread as "strike"; solved by "an inflight operations conference" | Overloaded timeline; poor two-way talk | Answer workload complaints fast with the crew (C-HO-24) | EC-49 | PARTIAL |
| **USS Thresher** (1963) | Lost with 129 aboard; "The crew was unable to access vital equipment to stop the flooding" | "Fourteen percent of the joints tested showed sub- standard joint integrity"; deficient specs, building, maintenance, procedures | Independent certification; hard requirements; access to isolation valves; inspect, don't sample (C-DP-14) | EC-10 | STRONG (Navy testimony on Court of Inquiry; court record itself blocked) |
| **Piper Alpha** (1988) | 165 of 226 aboard + 2 rescuers died; refuge failed by smoke; "To remain in the accommodation meant certain death" | Permit-to-work failure; handover failure; fire pumps on manual; control system lost | Tested refuge + endurance + leave-criteria (C-DP-7..10); permit & handover (GO-01 existing); automatic protection (C-DP-13); succession (C-HO-14) | EC-11 | STRONG (official inquiry; OCR mirror) |
| **Texas City** (2005) | "Explosions and fires killed 15 people and injured another 180"; "All fatalities occurred in or around the trailers" | False indications; "The redundant high level alarm did not activate"; fatigue "12-hour shifts for 29 or more consecutive days"; "lacked a reporting and learning culture"; "Procedures Did Not Reflect Actual Practice" | Dissimilar indications (C-DP-20); occupied spaces away from hazards; fatigue limits (Crisis 1 existing); just culture (Crisis 22 existing); real procedures (C-HO-32) | EC-15 | STRONG |
| **Deepwater Horizon** (2010) | "Eleven crew members died" | "The explosive loss of the Macondo well could have been prevented"; "systematic failures in risk management"; "the root causes are systemic" | Hazard review (C-HA-1); management of change; independent authority (C-DP-14) | EC-16 | STRONG |
| **Columbia** (2003) | Decompression during breakup; crew "would have only had about 40 seconds to don gloves and helmets" | Organisational (TD-27, existing) | Protective gear worn in high-risk phases | EC-22; TD-27 | STRONG |
| **Biosphere 2** (1991–93) | O₂ fell 21 → 14% (CE-07) | Hidden slow cascade (soil respiration + concrete) | Trend slow variables (C-CF-6) | CE-07 (existing) | STRONG |
| **Comandante Ferraz, Antarctica** (2012) | Fire "started in a machine room housing energy generators before destroying the entire station"; "Two die" | Not established in source (news report) | Generator rooms = separate fire compartments away from living space | EC-64 | PARTIAL (news) |
| **Milford Haven** (1994) | "275 alarms" in last 11 min | Alarm flood | Alarm rationalisation (C-DP-17..22) | EC-25 | STRONG (HSE) |
| **US Airways 1549** (2009) | Checklist "long and complicated"; 9 of 15 Part-1 steps done | Card not designed for low-altitude phase | Phase-specific short cards (C-DP-23..26) | EC-30 | STRONG (FAA from NTSB) |
| **United 232 / 811** (1989) | Captains credited CRM training | — | Crew coordination training (C-DP-32) | EC-35 | PARTIAL |
| **Germanwings 9525** (2015) | Co-pilot hid unfitness | "probable fear of losing his right to fly" | Non-punitive self-report (C-HO-7) | EC-43 | STRONG (official) |
| **Kursk** (2000), **Salyut 7** (1985), Soviet Soyuz 11 primary report, other Antarctic official reports | — | — | **GAP**: no official report reached (Part 3 §11) | — | — |

Extra default from the Mir fire mask failure:
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-35 | **MUST** stage tested breathing masks for 125% of the population at each refuge and in each compartment, check them monthly and practise donning them in drills (*P0-32g 2026-10-09: separate stock line from infection PPE (B1-13)*) | EC-18 ("first mask failed to activate quickly enough"); EC-17 | PARTIAL ; 125% = MISSION TIEBREAK |
| C-DP-36 | **MUST** wear (not stow) protective gear during planned high-risk operations (hull work, hazardous tests, pressure changes) | EC-21, EC-22 | STRONG (Soyuz 11 + Columbia) |
| C-DP-37 | **MUST** put generator, battery and fuel rooms in their own fire compartments, away from sleeping areas | EC-64; EC-15 (trailers near hazard) | PARTIAL |
<!-- /src -->

---

## 7. Recovery

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L239 | applies: Crisis 22 | skip: 0 -->
<a id="src-ec-7-1"></a>

##### 7.1 After-action review → link Crisis 22 (not repeated)
- AAR / debrief evidence: TD-19 (meta-analysis, +~25% performance), TD-20 — existing. Hotwash after every incident — existing.
- Additions: every real emergency AAR **MUST** produce (a) card changes, (b) hazard-analysis re-run trigger (C-HA-1), (c) a check of whether reserve-time estimates were right (C-CF-2) — MISSION TIEBREAK.
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L247 | applies: Crisis 10; Crisis 22 | skip: 0 -->
<a id="src-ec-7-2"></a>

##### 7.2 Psychological first aid vs debriefing
- PFA evidence: "No controlled studies were found"; PFA is "widely supported by expert opinion and rational conjecture" (EC-53) — PARTIAL (weak evidence).
- Newer review (EC-54): "12 studies with a total of 1,437 participants"; "Only one study was a randomized controlled trial"; findings "suggest a positive impact of PFA" — PARTIAL (high bias risk).
- Principles (EC-55, expert consensus from evidence): promoting "1) a sense of safety, 2) calming, 3) a sense of self- and community efficacy, 4) connectedness, and 5) hope" — PARTIAL (consensus).
- Compulsory single-session debriefing: no benefit / possible harm (GO-15, GO-16, existing) — STRONG; already a rule in Crisis 22.

| # | Default | Evidence | Label |
|---|---|---|---|
| C-RC-1 | **SHOULD** give PFA-style support after any emergency: safety, calm, practical help, contact with loved ones, information, hope | EC-53, EC-54, EC-55 | PARTIAL |
| C-RC-2 | **MUST NOT** make emotional debriefing compulsory (existing rule; reaffirmed) | GO-15, GO-16 | STRONG |
| C-RC-3 | **SHOULD** check on involved people at about 1 week and 1 month and refer to clinical care if distress persists | EC-55 | MISSION TIEBREAK (timing) |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L263 | applies: Crisis 1; Crisis 22 | skip: 0 -->
<a id="src-ec-7-3"></a>

