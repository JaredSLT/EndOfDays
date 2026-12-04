# Research log — Emergencies track C: general framework · compound & cascading failures · human / organizational emergencies

| Field | Value |
|---|---|
| **Date** | 2026-10-09 (America/Toronto) |
| **Track** | Emergency analysis → C (framework, cascades, human/org) |
| **Status** | Jot notes · research record · **merged into chapters 2026-10-09** (user decision [P0-32](../../../04-decisions/register.md#p0-32)); universal card at the front of Crisis 0 and in `05-tools-templates/` |
| **Files** | Part 1 (this file): §0–§4 framework, cascades, priority order, universal card · [Part 2](../emergencies-C-framework-human-2026-10-09-human-cases.md): §5 human/org emergencies, §6 case studies, §7 recovery · [Part 3](../emergencies-C-framework-human-2026-10-09-sources.md): §8 defaults roll-up, §9 placement, §10 bibliography rows (EC-), §11 gaps / blocked, §12 quote check |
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

