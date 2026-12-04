# Prevention & drills — emergencies research (P0-32)

#### From [`emergencies-A-physical-2026-10-09-breach.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-breach.md)

<!-- src: emergencies-A-physical-2026-10-09-breach.md L227 | applies: Crisis 30; Prep 4; Prep 33 | skip: 0 -->
<a id="src-ea-breach-structure"></a>

##### Crisis 30 §30.D — Structural failure (collapse, cracking, overload) [E/T/S]

###### Evidence

- **EA-63** Park 2012 (forensic investigation, Sampoong store, Seoul 1995): "502 people died, 6 missing, and 937 sustained injuries"; causes: "flaws in design phase and mistakes in construction and management process were overlapped" — PARTIAL
- **EA-62** Korea Herald (2023 retrospective, updated 2025): "By April 1995, a large crack appeared on the roof of the fifth floor"; on the day, "People at the fifth floor of the south wing saw that the cracks were growing wider and the roof of the building beginning to cave in."; "The management decided to close the fifth floor, but did not announce evacuation orders."; "An emergency inspection and board meeting kicked off at around 3 p.m., only three hours before the collapse."; "At 5:50 p.m. when it became clear that something serious was going to happen, emergency alarms rang out. Employees started to evacuate shoppers. Two minutes later, the roof and the fifth floor of the south wing gave way" → visible distress gave hours of warning; the failure was the decision not to evacuate — PARTIAL (journalism citing court documents)
- **EA-33** Biosphere 2: a rigid sealed shell sees ~±5,000 Pa from temperature, humidity and weather unless an expansion volume absorbs it: "These are far greater pressures than the structure could withstand." — PARTIAL
- **LG-09** (existing): ISS module cracks grew over years — PARTIAL
- Reasoning: in a sealed habitat, evacuation means moving to another zone, not leaving; the evacuation trigger must therefore be set low and owned by anyone, not by a manager — SPECULATIVE

###### Action card — STRUCTURE DISTRESS

| Time | Action | Tag |
|---|---|---|
| 0–60 s | Any new or growing crack, sagging, popping/cracking noise, door suddenly binding: shout, move everyone out of the zone and the zone below/above | [E] |
| 0–10 min | Close the zone; Gather and Count; nobody re-enters to fetch belongings | [E] |
| 10–60 min | [T] remove loads from above the area if it can be done from outside the zone; mark crack ends and date them (pencil + photo) to see growth | [T] |
| > 1 h | [S] assess; shore (props, cribbing) before any re-entry; decide repair vs permanent abandonment of zone | [S] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C30-D1 | **MUST** give every person the authority and duty to clear a zone on visible structural distress, without waiting for approval | EA-62, EA-63 | PARTIAL |
| C30-D2 | **MUST NOT** re-occupy a distressed zone until [S] has assessed it and shoring is in place | EA-62 | PARTIAL |
| C30-D3 | **MUST** fit any rigid sealed shell on Earth with an expansion volume or pressure relief sized for temperature, humidity and barometric swings (Prep 4) | EA-33, EA-34 | PARTIAL |
| C30-D4 | **SHOULD** mark and date crack ends at first sighting and re-measure weekly (tiebreak interval) | EA-62; tiebreak | SPECULATIVE |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-breach.md L259 | applies: Crisis 30; Prep 4; Prep 7; Prep 33; Crisis 22 | skip: 0 -->
<a id="src-ea-breach-prep"></a>

##### Prep 4 / Prep 7 §7.G / Prep 33 — Leak and breach preparedness: build, drill, equipment [T/S]

###### Build before sealing

- Zone the habitat with closable, ΔP-rated doors/hatches, each with equalisation valve and ΔP gauge (existing Prep 7 §7.G default 3, now with evidence EA-06, EA-20, EA-22/23 — STRONG)
- Clear hatchways: bulkhead pass-throughs with quick-disconnects for every cable/pipe/duct that must cross a zone boundary (EA-28/29 — PARTIAL)
- Overboard valves: fail-safe auto-close + seconds-fast manual close (EA-30/31 — PARTIAL)
- Case G rigid shell: expansion volume ("lung") or relief, plus ΔP sensor; liner leak-test channels (EA-33/34 — PARTIAL)
- Pressure-decay and trace-gas leak test of the whole envelope and each zone before sealing; record baseline leak rate for later comparison (EA-33/34; C30-3 — PARTIAL)
- Refuges per C30-B1/B2

###### Drill

- Leak drill [E]: alarm → muster → head-count → TRes by hand → retreat decision; quarterly for everyone; monthly for watch [T] — **MISSION TIEBREAK** on frequency (EA-06 shows memorised first actions and regular refreshers; ISS interval not published in the source read) — SPECULATIVE
- Leak-hunt drill [T]: segment and pinpoint a planted leak (e.g., a calibrated orifice) — SPECULATIVE
- Structure-distress drill [E]: any-person zone clearance — SPECULATIVE

###### Equipment list (no costs)

- Manual pressure gauges (≥ 2 per zone + refuge), watch/clock, TRes card/nomograph
- Ultrasonic leak detector (×2), smoke wands / incense / tissue strips, thermal camera, soap-film bottles
- Patch sets per wall type (tape, epoxy + gauze, putty, foam, plates, clamps, gaskets), crack-stop drill bits, two sealant types, reinforced patches
- Hatch leak-direction panels (collapsible)
- Emergency breathing sets for leak teams; tethers
- Shoring props/cribbing; crack gauges
- Make-up gas reserve and regulator (inventory counted in the daily log)
<!-- /src -->

#### From [`emergencies-A-physical-2026-10-09-fire.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-fire.md)

<!-- src: emergencies-A-physical-2026-10-09-fire.md L129 | applies: Prep 7; Prep 4; Prep 6; Crisis 2 | skip: 0 -->
<a id="src-ea-fire-detect"></a>

##### Prep 7 §7.F / Prep 4 — Detection, compartments, sprinklers, combustibles, night watch [T/S]

###### Evidence

- **EA-10** NFPA (Ahrens/McGree, Smoke Alarms in US Home Fires): death rate about 60% lower in homes with working smoke alarms; hardwired alarms operated in 94% of fires large enough vs 85% battery-only; closed bedroom doors can delay alarm in rooms with no detector; ~1 in 5 fires had nobody within hearing distance — STRONG (large national dataset; WebFetch extract)
- **EA-11** NFPA (Ahrens 2021, US Experience with Sprinklers): death rate 89% lower with sprinklers; "In 89 percent of the home fires with operating sprinklers, only one operated."; most common reason for failure: system shut off — STRONG
- **EA-13** US Navy Major Fires Review 2021: combustible stowage "caused or had an increase in severity in 60 percent of the fires"; "Of the 15 events reviewed, 11 occurred outside of the normal workday or workweek"; arson/insider threat in at least 3 of 14 fires — STRONG (15-event review)
- **EA-14** USS Miami: fire set by a worker during maintenance; detection was off during the yard period; "Complacency had set in..." ; recommended temporary automatic detection during repairs — PARTIAL
- **EA-01** Apollo 1: "The amount and location of combustible materials in the Command Module must be severely restricted and controlled."; "Dried water/glycol on wiring insulation leaves a residue which is electrically conductive and combustible."; "Circuit breakers and other practical circuit interrupting devices cannot act rapidly enough to prevent an arc." — PARTIAL
- **EA-15 / EA-16** Vostok 1982 and Ferraz 2012: both fires began in the power-generation building/room → the generator room is the top fire source in isolated stations — PARTIAL (two events)
- Holistic note on insider fire-setting: covered by security chapters (Crisis 11 / 23); here only the fire-side rule: detection and suppression must not depend on everyone being well-intentioned — SPECULATIVE

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| P7-F1 | **MUST** install interconnected, hardwired smoke detection with battery back-up in every room including sleeping rooms, plus heat detection in galley and generator rooms | EA-10 | STRONG |
| P7-F2 | **SHOULD** install automatic water sprinklers / mist heads in generator and workshop rooms and sleeping corridors; isolation valves locked open and checked weekly. No water sprinkler for a lithium-ion battery room: isolation, outside vent, do not open | EA-11 | STRONG |
| P7-F3 | **MUST** separate power generation and battery rooms from living zones by fire-rated walls and doors, and keep them closed | EA-15, EA-16, EA-43 | PARTIAL |
| P7-F4 | **MUST** control combustible stowage: no stowage in passageways, generator rooms or near heat; monthly inspection | EA-13, EA-01 | STRONG |
| P7-F5 | **MUST** keep a night fire watch (awake person or verified automatic detection with an audible alarm in every sleeping room) every night | EA-13, EA-10 | STRONG |
| P7-F6 | **MUST** keep detection live during maintenance; if a system is off, post a person as fire watch | EA-14, EA-11 | PARTIAL |
| P7-F7 | **SHOULD** keep coolant/glycol and water away from wiring; clean any spill off cables | EA-01 | PARTIAL |
<!-- /src -->

