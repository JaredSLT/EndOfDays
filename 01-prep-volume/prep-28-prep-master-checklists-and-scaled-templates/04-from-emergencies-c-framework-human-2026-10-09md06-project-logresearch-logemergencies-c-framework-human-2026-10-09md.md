# From [`emergencies-C-framework-human-2026-10-09.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md)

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

<!-- src: emergencies-C-framework-human-2026-10-09.md L156 | applies: Prep 28; Prep 4 | skip: 0 -->
<a id="src-ec-3-3"></a>

