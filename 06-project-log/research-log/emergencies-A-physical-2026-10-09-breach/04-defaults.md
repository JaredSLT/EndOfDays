# Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C30-C1 | **MUST** locate leaks by isolating zones big-to-small with a pressure reading after each step, then pinpoint with ultrasonic detector and visual/flow indicators | EA-20, EA-22, EA-23 | STRONG |
| C30-C2 | **MUST** correct pressure trends for cabin temperature (and outside barometer in Case G) before acting on them | EA-23, EA-34 | PARTIAL |
| C30-C3 | **MUST** carry, per wall type, a temporary patch set (tape, putty/epoxy + gauze, foam, plates, clamps) and a permanent repair set (drill for crack-stop holes, two sealant types, reinforced patches) | EA-19, EA-21, EA-25, EA-26 | PARTIAL |
| C30-C4 | **MUST** drill crack-stop holes at both ends of any crack before sealing a metal wall [S] | EA-26 | PARTIAL |
| C30-C5 | **MUST** verify every repair with an isolated pressure-decay test (≥ 24 h — **MISSION TIEBREAK**) before declaring the zone normal | EA-27; tiebreak on duration | PARTIAL / SPECULATIVE |
| C30-C6 | **SHOULD** treat any repaired leak as likely to recur: re-check the repair weekly for 3 months (tiebreak) | LG-09 | PARTIAL / SPECULATIVE |
| C30-C7 | **SHOULD** install leak-detection channels or test ports under buried liners and behind permanent cladding before sealing (Prep) | EA-33 | PARTIAL |
<!-- /src -->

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
