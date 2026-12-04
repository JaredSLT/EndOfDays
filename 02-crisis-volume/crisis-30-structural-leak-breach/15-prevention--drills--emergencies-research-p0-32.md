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

#### From [`emergencies-C-framework-human-2026-10-09.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md)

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
| C-DP-8 | **MUST** size refuge endurance for the full population for ≥72 h at full load without outside help. The scrubber, not the room volume, buys that time. The older ≥24 h figure is not the operative endurance. Prove it by a timed full-population occupancy test before sealing and yearly (*P0-32d 2026-10-09*) | EC-11 ("endurance time" must be specified) | MISSION TIEBREAK (number) |
| C-DP-9 | **MUST** post written **refuge-abandonment criteria** inside every refuge (smoke entering, O₂ / CO₂ / CO past the posted limits, heat, pressure falling) and the route to the second refuge | EC-11 | PARTIAL (case) |
| C-DP-10 | **MUST** keep refuges smoke-tight (positive pressure or sealed) and test smoke ingress yearly | EC-11 | PARTIAL |
| C-DP-11 | **SHOULD** keep a powered-down "lifeboat" mode for each life-support loop: the minimum load that keeps people alive, pre-written as a card | EC-12 | PARTIAL |
<!-- /src -->

