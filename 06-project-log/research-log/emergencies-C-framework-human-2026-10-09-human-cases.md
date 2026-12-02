# Research log — Emergencies track C · Part 2: human / organizational emergencies · case studies · recovery

| Field | Value |
|---|---|
| **Date** | 2026-10-09 (America/Toronto) |
| **Part of** | [Part 1](emergencies-C-framework-human-2026-10-09.md) (key, framework, cascades, card) · [Part 3](emergencies-C-framework-human-2026-10-09-sources.md) (roll-up, placement, bibliography, gaps, quote check) |
| **Scope rule** | Hard topics at **process level only**: who decides, who is told, how people are kept safe, how the habitat recovers. No weapons use, tactics, entry methods or interrogation. Use of force, detention and justice stay in Crisis 8/9 and Prep 16/24. |
| **Reading key** | Part 1 §0 (MUST/SHOULD/MAY · STRONG/PARTIAL/SPECULATIVE · [E]/[T]/[S] · MISSION TIEBREAK) |

Per-item frame: **What happens → Immediate [E]/[T]/[S] → Contain + people safety → Fix + recover → Prevent + drill → Case evidence → Defaults.**

---

## 5. Human and organizational emergencies

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L19 | applies: Crisis 9; Prep 16 | skip: 0 -->
<a id="src-ec-5-1"></a>

##### 5.1 Sabotage and insider threat
**What happens.**
- US Secret Service / CERT Insider Threat Study, 49 sabotage cases (EC-42):
  - "In 92% of the cases a specific event or a series of events triggered the insiders' actions" — mostly work-related (termination, dispute, demotion or transfer). (EC-42)
  - "Eighty-five percent of the insiders held a grievance prior to the incident". (EC-42)
  - "Eighty-four percent of the incidents were motivated at least in part by a desire to seek revenge". (EC-42)
  - "Eighty percent of the insiders came to the attention of someone for behavior of concern or behavior that was inappropriate prior to the incidents". (EC-42)
  - "In 37% of the cases the insider's planning activity was noticeable". (EC-42)
  - Access after leaving: "had been terminated or had resigned but their access was not disabled 27%". (EC-42)
  - Single custodian: an administrator "centralized the software… on a single server and then intimidated a coworker into giving him the only backup tapes"; another "made sure that he possessed the only copy of the source code". (EC-42)
  - Study conclusion: "Backup and recovery procedures must be followed and periodically tested". (EC-42)
- Label: **PARTIAL** (IT sabotage in US organisations, 49 cases; mechanism transfers to any role holding critical controls).

**Immediate actions.**
- [E] Report anything that looks deliberate to the incident lead; do not confront.
- [T] Treat the failure first as a technical emergency (Part 1 card): protect breath, isolate, switch to backup.
- [T] Lead restricts access to the affected system to a named pair; preserve logs and physical evidence (Crisis 26).
- [S] Process-level review of who had access; Crisis 9 fair-process rules apply to any suspect (no punishment before review).

**Contain + people safety.** Assume a second action is possible until access is reviewed (MISSION TIEBREAK); two-person presence at critical controls during the event; keep the suspected person safe and supervised under Crisis 9 rules, not isolated without review.

**Fix + recover.** Restore from tested backups held by more than one custodian; re-verify every barrier the person could touch; after-action review that looks at grievance handling, not only security.

**Prevent + drill.**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-1 | **MUST** run a fair, prompt grievance channel with a written response time, because insider attacks follow work-related grievances and triggering events | EC-42 (92% triggered; 85% grievance; 84% revenge) | PARTIAL |
| C-HO-2 | **MUST** treat reported concerning behaviour as a welfare matter first (offer support, review workload/role) with a confidential route to the welfare lead | EC-42 (80% noticed beforehand) | PARTIAL |
| C-HO-3 | **MUST** change access (codes, keys, accounts, tool-store rights) the same day a person's role ends or changes | EC-42 (27% kept access after leaving) | PARTIAL |
| C-HO-4 | **MUST NOT** let any one person be the only holder of a backup, a master code, a source file or the only know-how for a life-support control; ≥2 custodians in different households | EC-42; Fogbank (§5.8, EC-52) | PARTIAL |
| C-HO-5 | **MUST** test restore-from-backup on a schedule (records, control software, seed bank, spare-parts list) | EC-42 | PARTIAL |
| C-HO-6 | **SHOULD** require two people for actions that can disable a life-support loop (shutting a main valve, changing setpoints beyond limits, venting) except when one person must act alone to save life | EC-42; SUBSAFE discipline EC-10 | MISSION TIEBREAK |
| C-HO-7 | **SHOULD** make health self-reporting for safety-critical roles non-punitive with income/role protection and peer support | EC-43 | PARTIAL |

**Case: Germanwings 9525 (BEA, EC-43).**
- Contributing factors listed by BEA:
  - "the co-pilot's probable fear of losing his right to fly as a professional pilot if he had reported his decrease in medical fitness"; (EC-43)
  - the "lack of specific insurance covering the risks of loss of income"; (EC-43)
  - "the lack of clear guidelines… on when a threat to public safety outweighs the requirements of medical confidentiality". (EC-43)
- BEA describes peer-support programmes offering "peer support and advice in a 'safe zone'… in a non-punitive fashion". (EC-43)
- → For a sealed habitat: protect the income/role of anyone who reports their own unfitness; write the confidentiality-vs-safety threshold **before** it is needed (link Prep 16, Crisis 9). PARTIAL.
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L65 | applies: Crisis 8 | skip: 0 -->
<a id="src-ec-5-2"></a>

##### 5.2 Violent incident in progress (process only; link Crisis 8 and 9)
**What happens.** Short, chaotic minutes; the main risks are injury, bleeding, people trapped with the threat, and an over-reaction afterwards.
- No habitat or closed-community outcome study was found. Hostage/barricade data (§5.3) and de-escalation evidence (EB-07, existing) are the closest analogs → most of this section = MISSION TIEBREAK.
- Bleeding control: civilian tourniquet use "has occurred without a large amount or high quality of data" (EC-65) — PARTIAL; skills already in Crisis 5 / Prep 22.

**Process (jot).**
- [E] Move away from the threat, warn others (universal card steps 1–2), close doors behind you, gather at a refuge away from the threat, be counted.
- [E] Do not crowd the scene; care for the injured once safe.
- [T] Incident lead names: who handles the person (Crisis 8 trained team only), who runs first aid, who keeps the log, who speaks to the community.
- [T] Life-support watch continues (somebody must still watch air/power — distractions cause the second emergency).
- [S] Use of force, restraint and detention: **Crisis 8 / 9 rules only** (central locked store NR-10; review within 24 h / 72 h; 14-day cap).
- After: evidence preserved (Crisis 26), fair hearing (Crisis 9; procedural justice GO-18..20), support for everyone (§7), threat review by welfare + safety, not by one person.

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-8 | **MUST** keep one person on life-support watch throughout any violent incident | Part 1 §3.8 (cascades); EC-11 (command lost) | MISSION TIEBREAK |
| C-HO-9 | **MUST** give everyone [E] the same first moves as any emergency (warn, move away, close doors, be counted) — no separate violence script for [E] | Part 1 §4; EC-29 (fewer memory items under stress) | MISSION TIEBREAK |
| C-HO-10 | **MUST** route every violent incident to a recorded after-action and a Crisis 9 fair process | EB-07, GO-18..20 (existing); EC-42 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L88 | applies: Crisis 8; Crisis 9 | skip: 0 -->
<a id="src-ec-5-3"></a>

##### 5.3 Hostage or barricade (process + negotiation evidence; no tactics)
**What happens.** A person holds others or themselves in a space and threatens harm. Most such incidents in police data end without injury when time is used.
- HOBAS (US police nonrandom database; 5,035 incidents by 2007): "82% of the incidents were resolved with no injury to the subject"; "In 97% of the incidents in their database, no one was injured" (EC-44, Mohandie & Meloy reporting HOBAS) — **PARTIAL** (nonrandom, police-reported, no comparison group).
- FBI programme history (EC-45): in 1990 the programme moved "to focus on active listening skills (ALS), copied from the mental health counseling" field; success rate reported "in the mid- to high-90th percentile" — **PARTIAL** (self-reported by the programme's former chief).
- Most US barricade subjects demanded nothing negotiable: they wanted police to "go away and leave me/us alone" (EC-45) → negotiation is about emotion and time, not bargaining.

**Process (jot).**
- [E] Leave the area, close doors, be counted, do not negotiate yourself.
- [T] Contain at a distance: keep others out, keep the space's life support running unless it endangers others (do not cut air to the space — MISSION TIEBREAK).
- [S] Trained negotiator (≥2 trained per habitat; one talks, one coaches/records). Active listening: listen, label emotions, paraphrase, slow down. No deadlines from our side.
- [T] Lead decides; the negotiator does not hold decision authority (keeps the talker able to say *I need to check*) — MISSION TIEBREAK (no outcome evidence found).
- [S] Medical and welfare ready for everyone at the end, including the subject.
- After: Crisis 9 fair process; support (§7); AAR.

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-11 | **MUST** train ≥2 people in crisis negotiation / active listening, in different households | EC-45, EC-44 | PARTIAL ; ≥2 = MISSION TIEBREAK |
| C-HO-12 | **MUST** default to contain-and-talk with no imposed deadline; force only under Crisis 8 rules when life is in immediate danger | EC-44, EC-45 | PARTIAL |
| C-HO-13 | **SHOULD** separate the negotiator from the decision-maker | — | MISSION TIEBREAK |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L112 | applies: Crisis 1; Prep 24 | skip: 0 -->
<a id="src-ec-5-4"></a>

##### 5.4 Leadership incapacitation and succession
**What happens.** The lead is injured, killed, absent, or the command post is lost; people wait for orders that never come.
- Piper Alpha (EC-11): "The system for control in the event of a major emergency was rendered almost entirely inoperative"; "At no stage was there 3 [sic] systematic attempt to lead men to escape from the accommodation."
- Shared leadership meta-analysis (EC-46): "overall positive relationship (ρ = .34)" with team effectiveness; "the effects of shared leadership are stronger when the work of team members is more complex" — **STRONG** (meta-analysis, 42 samples; normal work, not emergencies).
- Designated vs emergent leadership in CPR (EB-24, existing) and leadership instructions (EB-23, existing) — reuse, not repeat.
- ISS: crews must be able to act "without assistance from mission control" (EC-23).

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-14 | **MUST** keep a posted succession list ≥3 deep for incident lead, spread across households, shifts and compartments; updated at every roster change | EC-11 | PARTIAL ; depth = MISSION TIEBREAK |
| C-HO-15 | **MUST** use automatic succession: if the lead is silent or unreachable for 5 min in an emergency, the next on the list announces *I have the lead* | EC-11 | MISSION TIEBREAK (timer) |
| C-HO-16 | **MUST** train every adult [E] to act on the card without orders (gather, count, isolate) | EC-23; EC-11 | PARTIAL |
| C-HO-17 | **SHOULD** practise shared leadership in normal work (rotating lead roles) so that leading is familiar | EC-46 | STRONG (general) / PARTIAL (transfer) |
| C-HO-18 | **MUST** keep a second command point (status board + cards + comms) in a different compartment from the first | EC-11 | PARTIAL |
| C-HO-19 | **MUST** include *lead lost* in the twice-yearly compound drill (Part 1 C-CF-10) | EC-11 | MISSION TIEBREAK |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L132 | applies: Crisis 14; Crisis 4 | skip: 0 -->
<a id="src-ec-5-5"></a>

##### 5.5 Mass panic — myth vs evidence
- Quarantelli (EC-39): "panic flight is very rare"; panic is "statistically quite rare, usually involve only a handful of persons, and are of short duration"; "prosocial rather than antisocial behavior predominates even in such contexts" — **STRONG** (decades of field studies; review).
- Drury et al. (EC-40): "shared identity in an emergency crowd enhances expressions of solidarity and reduces 'panic' behaviour" — PARTIAL (survivor interviews).
- NIST WTC (EC-41): "In WTC 1, the median time to initiate evacuation was 3 minutes for occupants from the ground floor to floor 76, and 5 minutes for occupants near the impact region"; survivor: "seemed calm, and walked at a steady pace, no sense of panic." — STRONG (large survivor sample).
- Freezing / delay (EC-33) and waiting in a failing refuge (EC-11) are the real killers.

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-20 | **MUST NOT** withhold information *to prevent panic*; give facts, the danger, the action and the next update time | EC-39, EC-40, EC-41 | STRONG |
| C-HO-21 | **MUST** plan and drill for **delay and freezing**: specific orders (e.g. *Go to refuge B now, close doors*), named helpers for children, elders and injured | EC-41, EC-33, EC-11 | PARTIAL |
| C-HO-22 | **SHOULD** build shared identity (all-hands drills, shared tasks) because it increases mutual help in emergencies | EC-40 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L148 | applies: Prep 24; Crisis 1 | skip: 0 -->
<a id="src-ec-5-6"></a>

##### 5.6 Mutiny, factional breakdown and governance crisis
**What happens.** A group refuses orders or splits; life-support decisions stall.
- Skylab 4 (EC-49): popular "strike" story was false: "no strike or mutiny took place"; the scheduling dispute was solved in "an inflight operations conference", after which "there were no further incidents about the timeline, and the crew's productivity remarkably increased" — PARTIAL (single case; agency history).
- Conflict meta-analyses: "strong and negative correlations between relationship conflict, team performance, and team member satisfaction" (EC-48); "Stable negative relationships were found between relationship and process conflict and group outcomes", while task conflict was not strongly negative (EC-47) — **STRONG** (meta-analyses).
- Biosphere 2 factions (CE-02, existing) — reuse.
- Existing wiki: Crisis 1 Patterns A/B/C; force Pattern A for 72 h + mediation on life-support deadlock (Prep 24) — **not repeated**.

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-23 | **MUST** keep life-support watch, rations and medical care outside any dispute: every faction keeps them running (written *neutral services* rule) | Part 1 §3.9; CE-02 | MISSION TIEBREAK |
| C-HO-24 | **MUST** answer workload and schedule complaints at a meeting within 48 h, with the complainers in the room | EC-49 | PARTIAL ; 48 h = MISSION TIEBREAK |
| C-HO-25 | **SHOULD** steer disagreements to the task (what, how) and stop personal (relationship) conflict early via mediation | EC-47, EC-48 | STRONG (association) |
| C-HO-26 | **MUST** route any refusal of orders into the existing Crisis 1 / Prep 24 deadlock rule, not to force, unless life is in immediate danger (Crisis 8) | existing | — (link) |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L166 | applies: Crisis 26; Crisis 14 | skip: 0 -->
<a id="src-ec-5-7"></a>

##### 5.7 Loss of communications or records
- Hospital EHR downtime (EC-50): "166 US hospitals experienced a total of 701 days of downtime in 43 events between 2012 and 2018"; "Almost half (48.8%)… involved some form of cyber-attacks"; staff are "rapidly forced to use rarely-practiced, paper-based methods".
- During downtime "laboratory testing results were delayed by an average of 62%", and "the archival data were incomplete due to inconsistencies in the downtime paper records" (EC-51) — PARTIAL (2 hospitals).
- Apollo 1 (EC-14): the communication system was found "unsatisfactory".
- Piper Alpha (EC-11): central control and communications lost together.

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-27 | **MUST** keep paper versions of all emergency cards, the population roster, the medical list (allergies, medicines) and life-support setpoints at each refuge and command point; refresh monthly | EC-50, EC-51 | PARTIAL |
| C-HO-28 | **MUST** drill a full *screens dark* day at least yearly using paper forms and runners | EC-50, EC-51 | PARTIAL ; yearly = MISSION TIEBREAK |
| C-HO-29 | **MUST** keep ≥2 dissimilar communication paths between every compartment and the command point (e.g. wired intercom + runner + sound signal) | EC-14, EC-11 | PARTIAL |
| C-HO-30 | **MUST** use pre-printed downtime forms with fixed fields so paper records can be merged back later | EC-51 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L183 | applies: Prep 3; Prep 22; Crisis 11 | skip: 0 -->
<a id="src-ec-5-8"></a>

##### 5.8 Critical-knowledge loss after deaths (or departures)
- Fogbank (EC-52, NNSA FAQ quoting GAO-09-385): GAO said NNSA "had lost knowledge of how to manufacture the material because it had kept few records of the process when the material was made in the 1980s and almost all staff with expertise on production had retired or left the agency"; NNSA replied it "did not lose the knowledge" but that "the retirement or departure of the staff" did "complicate the task" — PARTIAL (both views recorded; GAO original blocked, §11).
- Texas City (EC-15): "Procedures Did Not Reflect Actual Practice" → written procedures that differ from what experts really do lose the expert knowledge when the expert goes.
- Skill decay (TD-01, existing) — reuse.

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-31 | **MUST** keep every life-critical skill ≥2 deep (≥3 for air, water, power, medical), with trainees named | EC-52 | PARTIAL ; depth = MISSION TIEBREAK |
| C-HO-32 | **MUST** write procedures as actually done (observed walk-through with the expert) and re-check them yearly | EC-15, EC-52 | PARTIAL |
| C-HO-33 | **MUST** after a death of a skill holder: within 7 days freeze and copy their notes and logs, debrief their trainees and co-workers on what the person did, and update the skills matrix (Prep 3) | EC-52 | MISSION TIEBREAK |
| C-HO-34 | **SHOULD** record short video/voice explanations of tricky tasks by the expert (stored with paper backup notes) | EC-52 | SPECULATIVE |
<!-- /src -->

---

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L201 | applies: Crisis 22 | skip: 0 -->
<a id="src-ec-6"></a>

##### 6. Case studies — root cause and lessons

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

##### 7.3 Return to normal operations
- No outcome source found on staged return in closed habitats → MISSION TIEBREAK.
| # | Default | Evidence | Label |
|---|---|---|---|
| C-RC-4 | **MUST** declare return to normal only when: hazard removed and verified by readings, barriers restored and tested, refuge restocked, masks recharged, cards updated or flagged, and the lead and LS watch agree in writing | EC-11 (refuge failure), EC-15 (barrier not tested) | MISSION TIEBREAK |
| C-RC-5 | **MUST** keep a heightened watch (extra readings, 2-person checks) for 72 h after a major event, because second failures and fatigue errors cluster after the event | EC-15 (fatigue), EC-08 | SPECULATIVE |
| C-RC-6 | **SHOULD** give responders rest before routine duties (link Crisis 1 watch limits) | GO-05 (existing) | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L275 | applies: Crisis 23 | skip: 0 -->
<a id="src-ec-7-4"></a>

##### 7.4 Updating the handbook → link Crisis 23
- Every AAR change goes through Crisis 23 revision flow; card versions stamped; old cards removed from every location the same day (C-DP-25; EC-30 inconsistent ditching guidance).
| # | Default | Evidence | Label |
|---|---|---|---|
| C-RC-7 | **MUST** replace superseded cards at every posting location the same day and log the swap | EC-30 | PARTIAL |
| C-RC-8 | **MUST** re-teach changed memory items to everyone [E] at the next drill | EC-29 | PARTIAL |
<!-- /src -->
