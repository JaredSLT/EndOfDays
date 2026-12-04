# 2.2 What it settles / does not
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

