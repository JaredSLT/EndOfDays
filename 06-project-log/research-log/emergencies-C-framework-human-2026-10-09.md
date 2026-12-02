# Research log — Emergencies track C: general framework · compound & cascading failures · human / organizational emergencies

| Field | Value |
|---|---|
| **Date** | 2026-10-09 (America/Toronto) |
| **Track** | Emergency analysis → C (framework, cascades, human/org) |
| **Status** | Jot notes · research record · **merged into chapters 2026-10-09** (user decision [P0-32](../../04-decisions/register.md#p0-32)); universal card at the front of Crisis 0 and in `05-tools-templates/` |
| **Files** | Part 1 (this file): §0–§4 framework, cascades, priority order, universal card · [Part 2](emergencies-C-framework-human-2026-10-09-human-cases.md): §5 human/org emergencies, §6 case studies, §7 recovery · [Part 3](emergencies-C-framework-human-2026-10-09-sources.md): §8 defaults roll-up, §9 placement, §10 bibliography rows (EC-), §11 gaps / blocked, §12 quote check |
| **Reuses existing IDs** | GO-01..GO-05, GO-15, GO-16 (checklists, handover, debriefing) · EB-22..EB-24 (ICS, leadership) · TD-01, TD-19, TD-20 (skill decay, AAR) · TD-27, TD-28 (Columbia, Challenger) · CE-02, CE-07 (Biosphere 2) · LW-01 (BVAD metabolic rates) · LA-27 (Apollo 13 LiOH, title-level) · DL-13 (pan-fire casualty data) |
| **New IDs** | EC-01 … EC-65 (Part 3 §10) |
| **Quote check** | Every quoted string in Parts 1–2 checked by script against cached source text in `/workspace/ec-src/` (outside the wiki). Result: Part 3 §12 |
| **Not duplicated** | Crisis 0 locked order (P0-12..12c), Crisis 1 handover / watch limits, Crisis 4 accountability, Crisis 8/9 force & detention, Crisis 22 drill cadence / AAR / no compulsory debrief, Crisis 2/3 fault trees FT-1..FT-n, Crisis 29/30 power & breach. This file adds the *cross-hazard* layer above them. |

## 0. Reading key
- Bindingness: **MUST / SHOULD / MAY** (locked meanings, how-to-read §1.2).
- Labels:
  - **STRONG**: repeated operational outcome, controlled test data, meta-analysis, or plain physics/physiology.
  - **PARTIAL**: real analog that differs materially (hospital, aviation, offshore, single case, review with weak base).
  - **SPECULATIVE**: inference, arithmetic on assumptions, or no direct evidence.
- **MISSION TIEBREAK** = evidence cannot decide → survival plus health and wellbeing, cautious end (P0-29, P0-29a). Always SPECULATIVE. Candidates for `04-decisions/tiebreaks.md`.
- Depth tags: [E] everyone · [T] trained watch-stander / responder · [S] specialist (design authority, negotiator, clinician, LS engineer).
- Precedent rule: laws, codes, standards, agency guidance (OSHA, EEMUA, NIMS, FAA ACs, Safety Case regime) = precedent only. Their **data** (e.g. FAA hypoxia times measured in chambers; NIOSH IDLH values) are used as data and labelled.
- Hard topics: process level only. No weapons use, no tactics, no entry methods.
- Units: metric first; imperial in ( ).
- `→` = inference drawn from the quote.

---

## 1. Headline findings (jot)

- **People die in emergencies mostly from smoke, waiting and freezing — not from panic.**
  - Piper Alpha: of 135 recovered bodies, the principal cause of death in 109 was "inhalation of smoke and fire"; 79 of those were recovered from the accommodation, where men had gathered to wait (EC-11).
  - Disaster sociology: panic is "statistically quite rare" (EC-39); WTC median delay before starting to leave was 3–5 min (EC-41); "freezing" is a frequently cited behaviour (EC-33).
  - → Plan for **delay, freezing and waiting for instructions**. Give early, specific, short orders. Train the first three actions until automatic.
- **A refuge that can fail without a leave-trigger is a trap.** Piper Alpha's accommodation acted as an untested refuge; "To remain in the accommodation meant certain death", and survivors were those who "decided on their own initiative to get out" (EC-11). Cullen's main recommendation was a designed "temporary safe refuge" with a specified endurance time (EC-11).
  - → Every refuge needs a stated, tested endurance time **and** written abandonment criteria.
- **Closing doors buys survival.** Full-scale house fire: closed bedroom ≈ 38 °C (100 °F) and 600 ppm CO vs open bedroom ≈ 260 °C (500 °F) and 6,000 ppm CO (EC-37). Strong test data.
- **Cascades start with "an unusual combination of mistakes" plus an "unforgiving design"** (Apollo 13 Board, EC-12). Common-cause siting (both O₂ tanks on one shelf; fire pumps on manual in Piper) turned one failure into many.
- **Alarm floods disable operators.** Milford Haven: two operators faced 275 alarms in the last 11 minutes (EC-25). ICU monitors: 88.8% of annotated arrhythmia alarms were false (EC-28); reported false-alarm range 72–99% (EC-26). Texas City: the redundant high-level alarm "did not activate" and the level indicator read falling while the tower overfilled (EC-15).
- **Long checklists fail under time pressure.** US Airways 1549 crew completed 9 of 15 steps of Part 1 and none of Parts 2–3 of a checklist designed for high altitude (EC-30). Stress narrows attention ("tunneling") and cuts working memory (EC-29).
- **Volume buys time; reserve time is the decision variable.** ISS crews compute time to minimum safe pressure (TRes) and stop leak-hunting at ≤10 min (EC-24); a leak that takes 6.5 h to bleed ISS down would take <10 min on Orion (≈2% of the volume) (EC-24).
- **Time-to-incapacitation sets the triage order** (§3.3): breathable atmosphere threats act in seconds–minutes (pressure, smoke, toxic gas) or hours–days (failed scrubbers, in a large volume); heat illness in tens of minutes once a person collapses; water in days; food in weeks (46–73 days in 1981 hunger strikers) (EC-56, EC-58, EC-37, EC-62, EC-59, EC-60).
- **Insider sabotage usually announces itself.** 80% of insiders "came to the attention of someone" before the attack; 92% were triggered by a specific (mostly work-related) event; revenge motivated 84% (EC-42). → grievance handling and fair process are safety systems.
- **Hazard-analysis tools help teams think but their scores are unreliable.** FMEA teams missed the most commonly reported real failure; multiplying ordinal scores is "mathematically flawed" (EC-02, EC-03). Prospective hindsight (pre-mortem) improves identification of failure reasons by 30% (EC-07, secondary). HRO programmes: outcome evidence "low" strength (EC-09).
- **Independent, disciplined barriers work.** Before SUBSAFE, 16 US submarines lost to non-combat causes in 1915–1963 (≈1 per 3 years); since 1963, no SUBSAFE-certified submarine lost (EC-10). Complacency "fostered by past success" was the named enemy (EC-10).

---

## 2. Hazard-analysis methods a habitat can run itself (Prep 2 / Prep 22 / Prep 33 / Crisis 23)

<!-- src: emergencies-C-framework-human-2026-10-09.md L54 | applies: Prep 28 | skip: 0 -->
<a id="src-ec-2-1"></a>

##### 2.1 Evidence (quoted)

| Method | What it is (jot) | Evidence on effectiveness (quoted) | ID | Label |
|---|---|---|---|---|
| **FMEA** (failure mode & effects) | List each part / step → how it can fail → effect → detection | "other healthcare professionals identified potential failures missed by the FMEA teams"; "the FMEA groups failed to include failures related to omitted doses; yet these were the failures most commonly reported"; "the concept of multiplying ordinal scales to prioritise failures is mathematically flawed" | EC-02 | PARTIAL (one hospital, 2 teams) |
| FMEA (review) | — | "there is little evidence to support its use for the quantitative prioritisation of process failures. It lacks both reliability and validity, and is very time consuming"; "the stage of FMEA involving multidisciplinary mapping process seems valuable" | EC-03 | PARTIAL (narrative review) |
| **HAZOP** (hazard & operability study) | Guide-word walk-through of each line/node: *no flow / more / less / reverse / other than* | HAZOP explores "the effects of any deviations from design conditions" (definition from the first HAZOP literature review; no outcome comparison reported in the abstract) | EC-04 | SPECULATIVE for effectiveness (method description only) |
| **Bow-tie** | Threats → barriers → top event → recovery barriers → consequences | "The bowtie method is becoming more popular, but it lacks a consistent approach"; "Qualitative bowties use simpler cause–effect scenarios with barriers to communicate the risk to an audience" | EC-05 | PARTIAL (review; no outcome data) |
| **Fault-tree analysis (FTA)** | Top event → AND/OR gates → basic events → minimal cut sets | NASA handbook includes "An extended discussion of modeling common cause failures and human errors in FTA"; after Challenger "the importance of PRA and FTA in systems risk and reliability analysis was realized" | EC-06 | PARTIAL (agency method handbook; engineering practice, no comparative trial) |
| **Pre-mortem** | *Imagine it is a year from now and the habitat has failed. Write down why.* | Mitchell, Russo & Pennington 1989 (as reported by Klein): "prospective hindsight— imagining that an event has already occurred—increases the ability to correctly identify reasons for future outcomes by 30%" | EC-07 | PARTIAL (secondary report of a lab study; host is a course mirror of HBR) |
| Normal-accident caution | Adding safeguards adds complexity | "typical precautions, by adding to complexity, may help create new categories of accidents" | EC-08 | PARTIAL (theory; publisher summary) |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L70 | applies: Prep 28 | skip: 0 -->
<a id="src-ec-2-2"></a>

##### 2.2 What it settles / does not
- **Settled (PARTIAL):** structured group mapping finds hazards; teams **miss** failures that real incident data show; numeric risk-priority scores (severity × probability × detection) are not valid for ranking.
- **Not settled:** no comparative outcome trial of FMEA vs HAZOP vs bow-tie vs FTA vs pre-mortem. Choice of method = MISSION TIEBREAK.
- → Use each method for what it does well: FMEA/HAZOP to **find**, FTA to **find common causes and single points**, bow-tie to **teach and post**, pre-mortem to **break optimism**. Feed every method with the habitat's own incident and near-miss log (EC-02 lesson).
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L79 | applies: Prep 28 | skip: 0 -->
<a id="src-ec-2-3"></a>

##### 2.3 Small-team how-to (jot; process = MISSION TIEBREAK, SPECULATIVE)
- **Team:** 4–6 people: the operator who runs it, the person who repairs it, one outsider to that system, a scribe, a chair who does not own the system. (Outsider rule follows EC-02: others found failures the team missed.)
- **Time-box:** ≤2 h per session; one loop or one top event per session.
- **FMEA (one sheet per loop):** columns = item · failure mode · local effect · habitat effect · how we would notice · current barrier · action · owner · due. **No RPN column.** Rank by *can it kill or disable a life-support loop within its reserve time?* (yes/no) then by how often it has happened in the log.
- **HAZOP (pipes, ducts, power buses):** take each node; apply guide words NO / MORE / LESS / REVERSE / PART OF / OTHER THAN / EARLY / LATE to flow, pressure, temperature, level, composition; write cause → consequence → safeguard → action.
- **FTA (top events only):** top events = loss of breathable atmosphere · uncontrolled fire · loss of pressure hull · loss of potable water · loss of heat rejection · loss of food production. Draw to basic events; list **minimal cut sets of size 1 (single points) and size 2 sharing a location, power feed, maintenance crew or software** (common cause, EC-06; Apollo 13 tanks on one shelf, EC-12).
- **Bow-tie poster:** one per top event, posted at the relevant control point; ≤6 threats, ≤6 consequences; each barrier names its owner and test interval.
- **Pre-mortem:** whole population [E] once a year and before every major change: 10 min silent writing *it failed — why?*, round-robin reading, chair records, the group picks 3 actions. Children and newcomers included (outsider rule).
- **Re-run triggers:** after every real incident (Crisis 22 hotwash), every major modification (Texas City MOC lesson, EC-15), every death of a specialist (§5.8), and at least yearly.
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L93 | applies: Prep 28 | skip: 0 -->
<a id="src-ec-2-4"></a>

##### 2.4 MUST / SHOULD / MAY (hazard analysis)
| # | Default | Evidence | Label |
|---|---|---|---|
| C-HA-1 | **MUST** run a structured hazard review (FTA of the 6 top events + FMEA of each life-support loop) before sealing, after any major change, and at least yearly | EC-02, EC-03, EC-06; Texas City MOC failure EC-15; Piper Alpha EC-11 | MISSION TIEBREAK (method value PARTIAL) |
| C-HA-2 | **MUST NOT** rank hazards by multiplied ordinal scores (RPN) (*reconciled P0-32a 2026-10-09: the book multiplies 1–5 scores for drill tiers and attention order only; which hazards get fixed follows C and barrier review — `04-decisions/hazard-register.md`*) | EC-02, EC-03 | PARTIAL |
| C-HA-3 | **MUST** include at least one person from outside the system and the habitat's own incident / near-miss data in every review | EC-02 | PARTIAL |
| C-HA-4 | **MUST** list every single-point failure and every pair of failures that share a location, feed, crew or code, and either remove it or write a card for it | EC-06; EC-12; EC-11 | PARTIAL (case + method) |
| C-HA-5 | **SHOULD** hold a whole-population pre-mortem yearly and before major changes | EC-07 | PARTIAL |
| C-HA-6 | **SHOULD** post a qualitative bow-tie for each top event at its control point | EC-05 | SPECULATIVE |
| C-HA-7 | **SHOULD** check every added safety device for added complexity and new failure paths before installing it | EC-08 | PARTIAL (theory) |
<!-- /src -->

---

## 3. Emergency-response design principles (Prep 4 / Prep 7 / Prep 22 / Crisis 0 / Crisis 2 / Crisis 22)

<!-- src: emergencies-C-framework-human-2026-10-09.md L112 | applies: Prep 4; Prep 7 | skip: 0 -->
<a id="src-ec-3-1"></a>

##### 3.1 Compartmentalization and zoning
**What happens.** Smoke, toxic gas, pressure loss and fire spread through open paths in seconds to minutes; in a closed habitat fans speed it.
- Mir 1997 fire: "this smoke 'was a magnitude about 10 times faster than I would expect a fire to spread on a space station" (Linenger, EC-18); fans "continually circulate the air" (EC-18).
- Closed doors (UL FSRI full-scale): open bedroom 260 °C (500 °F), 6,000 ppm CO, "Fatal within 10-15 minutes"; closed bedroom 38 °C (100 °F), 600 ppm CO, "Fatal within 2-3 hours"; hallway 10,000 ppm CO, "Fatal within 1-3 minutes" (EC-37; numbers read from the same table). Earlier tests: closed-door rooms "had average temperatures of less than 100 degrees Fahrenheit versus 1000+ degrees in the open-door rooms" (EC-38). → **STRONG** (controlled full-scale tests).
- Mir 1997 collision: to seal the holed Spektr module the crew met "masses of tubes and cables that had been routed through the hatch"; "all the covers had been tied out of the way"; they "wasted about a minute" on one cover (EC-19). → **PARTIAL** (single case; clear mechanism).
- ISS: grew to "over a dozen isolatable segments" (EC-24); crews never close "a hatch between themselves and their return vehicle", because "hatch mechanisms can fail shut" (EC-24).

**Immediate actions.** [E] close the door behind you as you leave · [E] never close a door between yourself and your refuge / exit · [T] stop ventilation to and from the affected zone (fan/damper isolation) · [T] isolate power and feeds into the zone from outside it.

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-1 | **MUST** divide the habitat into compartments that can each be closed smoke-tight and (where the hull allows) pressure-tight in ≤10 s by one untrained person, from both sides | EC-37, EC-38 (doors); EC-19, EC-24 | STRONG (doors vs smoke/heat) / PARTIAL (pressure) ; 10 s = MISSION TIEBREAK |
| C-DP-2 | **MUST NOT** route permanent cables, hoses or ducts through compartment doors / hatches; use bulkhead pass-throughs or quick-disconnects at the door | EC-19 | PARTIAL (case) |
| C-DP-3 | **MUST** keep every hatch cover / door free to close (no tie-backs that need tools) and test closure monthly in the Crisis 22 drill (*P0-32e 2026-10-09: monthly hatch-closure test added to the Crisis 22 monthly drill; Prep 22 every-3-months refuge-equipment operation kept*) | EC-19 | PARTIAL ; monthly = MISSION TIEBREAK |
| C-DP-4 | **MUST** give every occupied compartment two independent routes to two different refuges | EC-18 (fire blocked one escape path; "a way of escape for only three of the six men"); EC-24 | PARTIAL |
| C-DP-5 | **MUST** be able to shut ventilation fans and dampers per zone, locally and remotely | EC-18 | PARTIAL |
| C-DP-6 | **SHOULD** teach *close the door behind you* [E] from early childhood and sleep with bedroom doors closed | EC-37, EC-38 | STRONG |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L135 | applies: Prep 4; Prep 7; Crisis 30 | skip: 0 -->
<a id="src-ec-3-2"></a>

##### 3.2 Safe havens and refuges
**What happens.** People gather where they feel safe. If that place is not built and tested as a refuge, it can become the place they die.
- Piper Alpha (EC-11): "a large number of men congregated near the galley on the top level of the accommodation. Conditions there were tolerable at first but deteriorated greatly owing to the entry of smoke." "At no stage was there 3 [sic] systematic attempt to lead men to escape from the accommodation. To remain in the accommodation meant certain death." Of 226 aboard, 165 died (plus 2 rescuers).
- Cullen's response (EC-11): "there should be a temporary safe refuge for personnel which should be a central feature of the Safety Case"; it "should be able to provide temporary protection for personnel while" the emergency is "being assessed"; "the acceptance standards for the endurance time and the risk of failure should be specified" (OCR text; see §12 for typo handling).
- ISS (EC-23): "A safe haven is anyplace on board the ISS with appropriate communication and computing resources, access to protective equipment, and has a clear path to the escape vehicle".
- Apollo 13 (EC-12): it was "necessary to use the LM as a 'lifeboat'"; consumables "appeared to be extremely marginal", but "once the LM was powered down to conserve electric power and to generate less heat and thus use less water, the situation improved greatly."
- Mir fire (EC-17): the flame "cut off access to one of the two Soyuz escape vehicles".

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-7 | **MUST** designate ≥2 refuges in different compartments, each with its own air (O₂ + CO₂ removal independent of main power), water, light, communications, first-aid kit, emergency cards and a stated **endurance time** | EC-11, EC-23, EC-12 | PARTIAL ; ≥2 = MISSION TIEBREAK |
| C-DP-8 | **MUST** size refuge endurance for the full population for ≥24 h without outside help, verified by a timed full-population occupancy test before sealing and yearly (*revised P0-32d 2026-10-09: book default ≥72 h at full load — cautious end vs Track A C30-B2; this occupancy test proves it*) | EC-11 ("endurance time" must be specified) | MISSION TIEBREAK (number; cautious end) |
| C-DP-9 | **MUST** post written **refuge-abandonment criteria** inside every refuge (smoke entering, O₂ / CO₂ / CO past the posted limits, heat, pressure falling) and the route to the second refuge | EC-11 | PARTIAL (case) |
| C-DP-10 | **MUST** keep refuges smoke-tight (positive pressure or sealed) and test smoke ingress yearly | EC-11 | PARTIAL |
| C-DP-11 | **SHOULD** keep a powered-down "lifeboat" mode for each life-support loop: the minimum load that keeps people alive, pre-written as a card | EC-12 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L156 | applies: Prep 28; Prep 4 | skip: 0 -->
<a id="src-ec-3-3"></a>

##### 3.3 Defence in depth and the Swiss cheese model
- Reason (EC-01): "Defences, barriers, and safeguards occupy a key position in the system approach"; real layers "are more like slices of Swiss cheese, having many holes"; "Nearly all adverse events involve a combination of these two sets of factors" (active failures + latent conditions); "Latent conditions are the inevitable 'resident pathogens' within the system."
- Texas City (EC-15): "The redundant high level alarm did not activate, and the tower was not equipped with any other level indications or automatic safety devices."
- Piper Alpha (EC-11): "the diesel fire pumps were on manual mode so that> even if they had not een disabled, they would have required manual intervention" (OCR).
- SUBSAFE (EC-10): "Between 1915 and 1963, sixteen submarines were lost due to non-combat causes, an average of one every three years. Since the inception of the SUBSAFE Program in 1963, only one submarine has been lost"; that one "was not a SUBSAFE certified submarine"; reviews found "an unacceptable level of complacency fostered by past success; standards were beginning to be seen as goals vice hard requirements". → **PARTIAL–STRONG** (40-year programme record; before/after, not a trial).
- HRO (EC-01): HROs have a "collective preoccupation with the possibility of failure"; in emergencies "control shifts to the experts on the spot". HRO implementation evidence (EC-09): associated with improved outcomes, "However, the overall strength of evidence is low".
- Perrow caution (EC-08): failures are "inevitable" with "complex versus linear interactions, and tight versus loose coupling".

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-12 | **MUST** protect each top event with ≥2 **independent and dissimilar** barriers (different principle, power feed, location, and maintainer) | EC-01, EC-15, EC-11, EC-12 | PARTIAL |
| C-DP-13 | **MUST** keep automatic protective systems in automatic during occupancy; any switch to manual is logged, time-limited and announced at handover | EC-11 | PARTIAL (case) |
| C-DP-14 | **MUST** treat written safety standards as hard requirements; waivers only by the Revision Board with a written expiry | EC-10 | PARTIAL–STRONG |
| C-DP-15 | **SHOULD** prefer loosely coupled designs (buffers, storage, slack time, manual bypass) over added automatic interlocks where both achieve the barrier | EC-08 | PARTIAL (theory) |
| C-DP-16 | **SHOULD** let the person on the spot with the expertise lead the technical response, with the incident lead keeping overall command | EC-01 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L177 | applies: Prep 4 | skip: 0 -->
<a id="src-ec-3-4"></a>

##### 3.4 Alarm design and alarm fatigue
- "Research has demonstrated that 72% to 99% of clinical alarms are false"; "Patient deaths have been attributed to alarm fatigue" (EC-26).
- "A total of 2,558,760 unique alarms occurred in the 31-day study period"; "audible alarm burden of 187/bed/day"; "88.8% of the 12,671 annotated arrhythmia alarms were false positives" (EC-28).
- "Alarm fatigue is a national problem and the number one medical device technology hazard in 2012" (EC-27).
- Milford Haven (EC-25): "In the last 11 minutes before the explosion" "two operators had to recognise, acknowledge and act on 275 alarms." HSE cites the EEMUA guide figure of "no more than ten displayed in the first ten minutes following a major plant upset" (precedent; benchmark only).
- Texas City (EC-15): "Critical alarms and control instrumentation provided false indications that failed to alert the operators".
- Quality-improvement fixes (electrode care, tailored limits) reduced false alarms but "need to be tested in rigorous clinical trials" (EC-26).

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-17 | **MUST** give every alarm a written meaning and a written first response (card); an alarm with no action is removed or made a log entry | EC-26, EC-28, EC-25 | PARTIAL |
| C-DP-18 | **MUST** use ≤3 alarm priorities, with the habitat-wide evacuation / breath alarm unique in sound, light and vibration and never used for anything else | EC-25 (flood); Prep 4 multisensory alarm rule | MISSION TIEBREAK (structure) |
| C-DP-19 | **MUST** audit alarm counts monthly; any alarm that sounds often without action is fixed within 7 days | EC-28, EC-26 | PARTIAL ; intervals = MISSION TIEBREAK |
| C-DP-20 | **MUST** back every critical alarm with a second, dissimilar indication readable by eye (sight glass, handheld meter, pressure gauge) and check the two against each other at each watch | EC-15 | PARTIAL (case) |
| C-DP-21 | **MUST** test every life-safety alarm end-to-end on a schedule and after maintenance | EC-15 | PARTIAL |
| C-DP-22 | **MUST NOT** permanently silence or inhibit a life-safety alarm; temporary inhibits are logged, time-limited and on the handover sheet | EC-26, EC-15 | MISSION TIEBREAK |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L199 | applies: Crisis 25; Prep 22 | skip: 0 -->
<a id="src-ec-3-5"></a>

##### 3.5 Emergency checklists and quick-reference cards
- Already in the wiki: read-do checklists cut missed steps 23% → 6% (GO-04); Crisis 0 rule 0b.
- Stress narrows attention: "When experiencing stress, human attention narrows—a phenomenon referred to as tunneling"; "under stress a pilot may focus on a single cockpit indicator and not notice other indications" (EC-29).
- "Many non-normal situations involve a single, well-isolated malfunction. However, even these situations often go beyond the scope of published procedures and checklists" (EC-29).
- US Airways 1549 (EC-30): "The ENG DUAL FAILURE checklist that US Airways procedures required pilots to use was long and complicated and not designed for a low-altitude emergency"; "the pilots only completed the first nine of fifteen steps from Part 1, and none of Parts 2 and 3 of the checklist." Its ditching guidance "was not consistent with a separate, stand-alone ditching checklist".
- Apollo 1 (EC-14): "No procedures for this type of emergency had been established either for the crew or for the spacecraft pad work team."

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-23 | **MUST** write each emergency card for the **shortest** time the emergency allows; put the life-saving steps first; split long procedures into *first minute* and *after stable* | EC-30, EC-29 | PARTIAL |
| C-DP-24 | **MUST** keep ≤3 memory items for everyone [E] (§4 card); everything else is read-do | EC-29; GO-04 | PARTIAL |
| C-DP-25 | **MUST** keep one source per procedure; when two cards cover the same event they must say the same thing (version stamp) | EC-30 | PARTIAL |
| C-DP-26 | **MUST** time every card in drills; a card that cannot be finished inside its emergency's reserve time is rewritten | EC-30 | PARTIAL ; MISSION TIEBREAK (method) |
| C-DP-27 | **MUST** write a card for every hazardous test or unusual operation before it starts, including how people get out and who stands by | EC-14 | PARTIAL (case) |
| C-DP-28 | **SHOULD** end every card with *if this card does not fit: protect breath, buy time, gather, re-assess* | EC-29 | SPECULATIVE |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L220 | applies: Prep 22 | skip: 0 -->
<a id="src-ec-3-6"></a>

##### 3.6 Stress effects on performance
- "Even quite mild acute uncontrollable stress can cause a rapid and dramatic loss of prefrontal cognitive abilities" (EC-31) — **STRONG** (neuroscience review; mechanism).
- Freezing (EC-33): "'Freezing' causes evacuation delays which increase the danger, establishing a closed loop process"; "Cognitive limitations help to explain why survival training works".
- Stress inoculation training meta-analysis (EC-32): 37 studies, 1,837 participants — "an effective means for reducing performance anxiety, reducing state anxiety, and enhancing performance under stress" — **STRONG** (meta-analysis).
- Expert decisions under time pressure (EC-36): "In over 80% of the decision points" commanders recognised the situation as a known prototype; "In less than 12% of them was there any evidence of simultaneous comparisons" — **PARTIAL** (26 commanders; interview study).
- CRM (EC-34): positive reactions, but learning and behaviour results "mixed", and "we cannot ascertain whether CRM has had an impact on the organization's bottom line (i.e., safety)" — **PARTIAL**. United 232/811 (EC-35): "In both cases the Captain stated that training in CRM contributed significantly to the overall effectiveness of the crews." — PARTIAL (case self-report).
- Mir fire (EC-20): "Any crew working together will be better equipped to deal with anomalies if all the team is equally qualified on systems and emergency response procedures."

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-29 | **MUST** train first actions by repetition until automatic, under realistic stress (noise, smoke simulant, dark, time pressure) | EC-32, EC-33, EC-31 | STRONG (SIT) / PARTIAL |
| C-DP-30 | **MUST** train every adult [E] in the same emergency basics as responders (masks, doors, extinguisher on small fires, roll call), not only a response team | EC-20; DL-13 | PARTIAL |
| C-DP-31 | **SHOULD** build recognition: drill many varied scenarios rather than one script (link Crisis 22, vary scenarios) | EC-36 | PARTIAL |
| C-DP-32 | **SHOULD** teach crew-coordination behaviours (closed-loop calls, speaking up, task assignment) — reinforces Crisis 0 rule 0a | EC-34, EC-35; EB-23, GO-02 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L240 | applies: Crisis 22 | skip: 0 -->
<a id="src-ec-3-7"></a>

##### 3.7 Drills (link only)
- Cadence, AAR, no compulsory debrief, in-situ drills, boosters = **already in [Crisis 22](../../02-crisis-volume/crisis-22-drill-and-after-action-while-in.md)** — not repeated.
- Additions from this track (proposed): timed card test (C-DP-26); full-population refuge occupancy test (C-DP-8); door / hatch closure test (C-DP-3); alarm end-to-end test (C-DP-21); **compound-failure drill** at least twice a year: two simultaneous top events + loss of the incident lead (§3.9, §5.4) — MISSION TIEBREAK.
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L248 | applies: Crisis 3; Crisis 29 | skip: 0 -->
<a id="src-ec-3-8"></a>

##### 3.8 Compound and cascading failures — how they happen
**What happens (mechanisms, jot):**
1. **Shared cause** — two "redundant" items fail together because they share a place, feed, crew, software or batch. Apollo 13: both O₂ tanks shared one shelf/bay; redesign added "a third tank in a different bay" (EC-13). Piper: control, fire-water and communications all lost "almost entirely" at once (EC-11).
2. **Functional chain** — power → fans/scrubbers → air; power → pumps → water / heat rejection; heat → people + equipment. Apollo 13 (EC-12): tank loss → fuel cells → power, water, CO₂ removal; survival came from moving into the LM and powering down.
3. **Hidden slow drift** — Biosphere 2: O₂ fell 21% → 14% over ~16 months from soil respiration and CO₂ uptake by concrete (CE-07, existing row). Nobody *sees* a slow cascade without trends.
4. **Response causes the next failure** — Perrow (EC-08): precautions add complexity. Thresher (EC-10): flooding → "Saltwater spray on electrical components caused short circuits, reactor shutdown", so the boat lost the means to recover.
5. **Organisational drift** — Texas City (EC-15): deviations "were common practices in 18 previous raffinate splitter tower startups"; operators "likely fatigued from working 12-hour shifts for 29 or more consecutive days"; "simulators were unavailable for operators to practice handling abnormal situations". Deepwater Horizon (EC-16): "the root causes are systemic"; mistakes "reveal such systematic failures in risk management". Columbia / Challenger: TD-27, TD-28 (existing).
6. **Escape path loss** — Mir fire (EC-17/18) and Piper (EC-11): the event removes the way out.

**Arithmetic: how fast air fails when revitalisation stops (closed volume, no leak, no plants)** — SPECULATIVE (arithmetic on LW-01 values)
- CO₂ out 1.31 kg/person/day (LW-01, 95th percentile) = 0.716 m³/person/day at 20 °C ≈ 29.8 L/h → rise ≈ **29,800 / V ppm per hour**, V = free volume per person (m³).
- O₂ use 1.08 kg/person/day (LW-01) = 0.812 m³/day ≈ 33.8 L/h.
- CO₂ IDLH = 40,000 ppm (NIOSH data, EC-63; precedent for limits, data for the value).

| Free volume per person | CO₂ rise | 2,000 → 5,000 ppm (current action level) | 2,000 → 40,000 ppm (IDLH) | O₂ 21.2 → 18.6 kPa (current alarm) |
|---|---|---|---|---|
| 10 m³ (353 ft³) | ≈2,980 ppm/h | ≈1.0 h | ≈13 h | ≈7.6 h |
| 50 m³ (1,766 ft³) | ≈600 ppm/h | ≈5 h | ≈64 h (≈2.7 d) | ≈38 h |
| 200 m³ (7,063 ft³) | ≈150 ppm/h | ≈20 h | ≈255 h (≈10.6 d) | ≈152 h |

- → **CO₂ reaches action levels long before O₂ falls** (CO₂ drives the air clock).
- → In a large habitat a total scrubber failure gives **hours to days**; a fire or a fast leak gives **seconds to minutes**. So a fire or pressure event outranks a scrubber failure, even though both are "air".
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L275 | applies: Crisis 0 | skip: 0 -->
<a id="src-ec-3-9"></a>

##### 3.9 Triage among simultaneous emergencies — priority order with time-to-death evidence

**Verified time scales**

| Threat | Time to incapacitation / death (quoted) | ID | Label |
|---|---|---|---|
| Rapid decompression | Time of useful consciousness at 12,192 m (40,000 ft) "15–20 s"; at 7,620 m (25,000 ft) "3–5 min", after rapid decompression "1.5–2.5 min"; "slow decompression is as dangerous as or more dangerous than a rapid decompression" because it "may go unnoticed" | EC-56 | STRONG (chamber data; FAA AC = data source, its rules precedent) |
| Total loss of oxygen to the brain | "Cessation of cerebral circulation leads to depletion of oxygen stores within 20 seconds and manifests as loss of consciousness"; "At five minutes, glucose and oxygen are lost" | EC-58 | STRONG (physiology review) |
| Soyuz 11 depressurisation | air "escaped in less than one minute"; crew "died with two minutes" [sic]; "They were not wearing pressure suits" | EC-21, EC-22 | STRONG (case) |
| Smoke / CO in fire | CO "10,000" ppm "Fatal within 1-3 minutes"; "6,000" ppm "Fatal within 10-15 minutes" | EC-37 | STRONG (test data + toxicology table) |
| Fire deaths are mostly smoke | Piper: principal cause in 109 of 135 recovered "was inhalation of smoke and fire"; "Few died of burns" · Apollo 1: "Death of the crew was from asphyxia due to inhalation of toxic gases due to fire" | EC-11, EC-14 | STRONG (cases) |
| CO₂ build-up (scrubbers lost) | Hours–days, volume-dependent (§3.8 arithmetic); IDLH "40,000 ppm" | EC-63; LW-01 | SPECULATIVE (arithmetic) on STRONG inputs |
| Heat stroke (one person) | goal: core temperature below 38.9 °C (102.5 °F) "within 30 minutes of collapse"; protocol "backed by research exhibiting a 100 percent survival rate when initiated quickly and properly" | EC-62 | PARTIAL (position-statement press summary) |
| Habitat-wide heat-rejection loss | hours–days, set by thermal mass and load (no source found) | — | SPECULATIVE |
| Water | "Without water, humans can survive only for days." | EC-59 | PARTIAL (review sentence; no exact number) |
| Food | 1981 hunger strikers died after 46–73 days without food (e.g. "66 days without food", "59 days without food"); early fasting weight loss "averaging 0.9 kg per day during the first week" | EC-60, EC-61 | PARTIAL (documented deaths; small n; record list) |

**Proposed priority order (replaces the draft *air > pressure > fire > heat > water > food*)**

1. **BREATH, by reserve time** — anything that can take away breathable air in seconds–minutes: **pressure loss · fire/smoke · toxic release** (incl. battery HF, Crisis 2 FT-3). Within this tier work the **shortest reserve time first** (ISS TRes logic, EC-24).
   - Fire sits inside "breath" because it kills by smoke (EC-11, EC-14, EC-37), and it grows, so it usually outranks a steady leak of the same reserve time.
   - Violence in progress and massive bleeding are also minute-scale killers: they stay in Crisis 0 step 1 (*stop the killing hazard*) and Crisis 5 triage — unchanged.
2. **BREATH, slow** — loss of O₂ supply / CO₂ removal with the atmosphere still good: hours–days in a large volume (§3.8). Start dissimilar backup, power-down to lifeboat mode, then fix.
3. **HEAT / COLD** — individual heat stroke: tens of minutes once collapsed (EC-62); habitat-wide: hours–days (SPECULATIVE). Protect the heat-rejection path of the air and power loops first.
4. **WATER** — days (EC-59).
5. **FOOD** — weeks (EC-60, EC-61).
- **Power is not a tier — it is a carrier.** Rank a power failure by what it will stop first (usually breath-slow via fans/scrubbers, then heat, then water). Load-shed in that order (consistent with Crisis 29).
- **Label:** order = **STRONG** physiology for the ranking of tiers (seconds/minutes vs hours vs days vs weeks); **PARTIAL** for applying ISS reserve-time logic to a habitat; tier boundaries in a given habitat = local arithmetic (SPECULATIVE until measured).
- **Verdict on the draft order:** *air > pressure > fire* **is not supported as written**. Evidence puts *fast* pressure loss and fire/smoke ahead of *slow* loss of air revitalisation. Merge them as one *breath* tier ordered by measured reserve time.

**Defaults (triage among simultaneous emergencies)**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-CF-1 | **MUST** triage simultaneous emergencies by reserve time: breath-fast → breath-slow → heat → water → food; power ranked by what it feeds | EC-56, EC-58, EC-37, EC-11, EC-14, EC-62, EC-59, EC-60, EC-24 | STRONG (tier ranking) / PARTIAL (transfer) |
| C-CF-2 | **MUST** state a reserve time (minutes or hours left before the posted limit) for every failing resource, write it on the status board, and re-calculate at every report | EC-24 | PARTIAL |
| C-CF-3 | **MUST** stop fault-finding and move everyone to a refuge when breath reserve time falls to ≤2× the measured time to get the whole population into a refuge (ISS uses a 10-min floor) | EC-24 | PARTIAL ; 2× = MISSION TIEBREAK (cautious end) |
| C-CF-4 | **MUST** post, per habitat, the measured air-clock table (§3.8) using real free volume and population, updated when either changes | LW-01, EC-63 | SPECULATIVE (local arithmetic) |
| C-CF-5 | **MUST** keep a pre-written "lifeboat" minimum-load list (breath > heat > water > food) and practise powering down to it | EC-12 | PARTIAL |
| C-CF-6 | **MUST** trend slow variables (O₂, CO₂, pressure, water inventory, food stock, body weight) and review trends weekly, so slow cascades are seen | CE-07 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L319 | applies: Crisis 1 | skip: 0 -->
<a id="src-ec-3-10"></a>

##### 3.10 Decision-making when everything is failing
**What happens.** Attention tunnels (EC-29), working memory shrinks, people freeze (EC-33), and the written procedure may not fit (EC-30, EC-29). Experts fall back on recognition (EC-36).

**Process (jot; MISSION TIEBREAK unless labelled):**
1. **Protect the shortest clock** (C-CF-1). Ask aloud: *What kills us first, and how long have we got?*
2. **Buy time before fixing**: move to refuge, isolate, power down to lifeboat mode (EC-12; EC-24).
3. **One lead, one log, one board**: one incident lead (Crisis 0 rule 0), one person keeping the time-stamped decision log, one status board with reserve times.
4. **Split thinking from doing**: lead names a small "plans" pair to work the next-but-one problem while the team works the current one (Apollo 13 ground teams worked consumables and procedures while crew executed, EC-12) — PARTIAL.
5. **Fixed re-assessment beat**: every 15 min in breath-fast tier, every hour in slower tiers (MISSION TIEBREAK).
6. **When no card fits**: say so aloud; use first principles (breath > heat > water > food); prefer reversible actions; record the reason.
7. **Speak-up rule**: anyone may call *STOP — unsafe* and must be heard (CRM, EC-34/EC-35 PARTIAL; just-culture channel already in Crisis 22).

| # | Default | Evidence | Label |
|---|---|---|---|
| C-CF-7 | **MUST** keep a time-stamped decision log and status board from the first minute of any multi-hazard event | EC-14 (lost telemetry made later timing "impossible"); Crisis 26 | PARTIAL |
| C-CF-8 | **SHOULD** assign a two-person planning cell once the immediate threat is contained | EC-12 | PARTIAL |
| C-CF-9 | **SHOULD** re-assess on a fixed beat (15 min breath-fast; 60 min otherwise) | — | MISSION TIEBREAK |
| C-CF-10 | **MUST** drill compound emergencies (two top events at once, plus loss of the lead) ≥2×/year (*P0-32e 2026-10-09: upgrades the Crisis 22 *semiannual full integrated emergency* SHOULD*) | EC-11, EC-12, EC-15 | MISSION TIEBREAK (cadence) |
<!-- /src -->

---

<!-- src: emergencies-C-framework-human-2026-10-09.md L344 | applies: Crisis 0; Crisis 25 | skip: 0 -->
<a id="src-ec-4"></a>

##### 4. Universal emergency card (jot form; one page; for Crisis 25 tear-out and Crisis 0 margin)

> **Design rule:** short enough to finish inside the fastest emergency (C-DP-23); 3 memory items for everyone; the rest read aloud by one person (GO-04).

```
UNIVERSAL EMERGENCY CARD  v0.1 (jot)                     [E] everyone

MEMORY ITEMS (no card needed)
 1. SHOUT + ALARM     "FIRE / AIR / LEAK / HELP — <place>" ; hit alarm
 2. GET TO SAFETY     nearest refuge, away from the hazard;
                      CLOSE DOORS BEHIND YOU;
                      never close a door between you and your refuge/exit
 3. BE COUNTED        report to the refuge roll-caller; do not leave unlogged

READ-DO (one person reads aloud, others answer "done")
 4. LEAD?             senior qualified person present = lead (succession list);
                      lead silent/unreachable 5 min -> next on list takes over
 5. WHAT + HOW LONG?  what is failing; reserve time for each (min/h)
 6. SHORTEST CLOCK    BREATH-fast (pressure, smoke/fire, toxic)
   FIRST              > BREATH-slow (O2/CO2) > HEAT > WATER > FOOD
                      power = ranked by what it feeds
 7. BUY TIME          isolate zone (doors, fans, power, feeds from OUTSIDE);
                      lifeboat power-down if needed
 8. LEAVE IF          refuge abandonment criteria met -> 2nd refuge
 9. TELL              facts only; next update time; who is doing what
10. LOG               time-stamped decisions + status board
11. AFTER             first aid -> hotwash (no compulsory debrief) -> fix -> card update
```

**Evidence per step**
| Step | Why (evidence) | Label |
|---|---|---|
| 1 Shout + alarm | ISS common response starts "Warn everyone" (EC-23); people delay (WTC median 3–5 min, EC-41) and freeze (EC-33) without a clear cue | PARTIAL |
| 2 Get to safety, close doors | ISS "Get to a safe haven" (EC-23); closed doors keep rooms survivable (EC-37, EC-38); never trap yourself behind a hatch (EC-24); Piper refuge lesson (EC-11) | STRONG (doors) / PARTIAL |
| 3 Be counted | ISS "Is everyone accounted for?" (EC-23); counting failures rise in emergencies (GO-06 surgical-count analog, as used in Crisis 4) | PARTIAL |
| 4 Lead + succession | ISS "Who is doing what?" (EC-23); Piper: "At no stage was there 3 [sic] systematic attempt to lead men" (EC-11); emergent leadership helps (EB-24); succession timer = tiebreak | PARTIAL / MISSION TIEBREAK |
| 5 What + how long | ISS TRes is "The most important piece of information" in a depress response (EC-24) | PARTIAL |
| 6 Shortest clock first | §3.9 time-to-death table | STRONG (tiers) |
| 7 Buy time | Apollo 13 power-down improved consumables "greatly" (EC-12); Mir hatch lesson (EC-19) | PARTIAL |
| 8 Leave if | Piper: staying "meant certain death"; survivors left on their own initiative (EC-11) | PARTIAL |
| 9 Tell | Panic rare; prosocial behaviour predominates (EC-39, EC-40); facts reduce delay (EC-41) | PARTIAL |
| 10 Log | Apollo 1 lost data made later timing "impossible" (EC-14); Crisis 26 | PARTIAL |
| 11 After | Hotwash = AAR evidence (TD-19, TD-20); compulsory debriefing not supported (GO-15, GO-16); PFA principles (EC-55) | STRONG (AAR) / PARTIAL |

**Card defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-UC-1 | **MUST** post the universal card at every refuge, every compartment exit and every control point; teach memory items 1–3 to everyone from school age | §4 table | PARTIAL |
| C-UC-2 | **MUST** keep the card to one side of one sheet; any hazard-specific card starts with the same three memory items | EC-30, EC-29 | PARTIAL |
| C-UC-3 | **MUST** time the card in the monthly drill; target: memory items 1–3 complete for the whole population within the posted refuge time | EC-30 | MISSION TIEBREAK |

*(Defaults roll-up, placement, bibliography, gaps and quote check: [Part 3](emergencies-C-framework-human-2026-10-09-sources.md).)*
<!-- /src -->
