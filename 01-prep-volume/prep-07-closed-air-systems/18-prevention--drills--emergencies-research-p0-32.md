# Prevention & drills — emergencies research (P0-32)

#### From [`emergencies-A-physical-2026-10-09-breach.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-breach.md)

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

#### From [`emergencies-A-physical-2026-10-09-toxic-atmos.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-toxic-atmos.md)

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L218 | applies: Crisis 3; Prep 4; Prep 7 | skip: 0 -->
<a id="src-ea-radon"></a>

##### Prep 4 / Crisis 3 §3.R — Radon and outside contamination in sealed ground habitats [T/S]

###### Evidence

- **EA-59** Darby 2005 (13 European case-control studies, 7,148 cases): risk "increase of 16% (5% to 31%) per 100 Bq/m3 increase in usual radon"; "The dose-response relation seemed to be linear with no threshold" — STRONG
- **EA-60** WHO radon fact sheet: "Radon is estimated to cause between 3% to 14% of all lung cancers in a country"; "smokers are estimated to be 25 times more at risk from radon than non-smokers"; levels "higher indoors and in areas with minimal ventilation, with highest levels found in places like mines, caves"; mitigation includes "sealing floors and walls"; "Passive systems of mitigation can reduce indoor radon levels by more than 50%." — STRONG
- **EA-61** US EPA: radon-222 half-life "3.8 days" — STRONG
- Worked arithmetic (steady state; entry rate fixed; removal = decay λ 0.0076/h + air change): a sealed habitat with near-zero air exchange reaches ~67× the radon of the same structure ventilated at 0.5 air changes/h; ~14× vs 0.1/h; ~2.3× vs 0.01/h → sealing a buried habitat without blocking soil-gas entry can turn a normal house level (~100 Bq/m³) into thousands — STRONG (physics) / applies only to below-ground or soil-contact habitats
- Outside contamination (smoke, ash, chemical or radioactive fallout) entering via leaks or air intakes: covered by Crisis 2 §2.3 (existing) and Case G leak card in breach file; no new outcome data obtained here — SPECULATIVE

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| P4-R1 | **MUST** measure radon in any soil-contact habitat before sealing (≥ 3 months passive, or short-term then long-term) and again after sealing | EA-60, arithmetic | STRONG |
| P4-R2 | **MUST** seal soil-contact floors/walls with a gas membrane and provide sub-floor depressurisation/vent to outside before sealing the habitat | EA-60, EA-59 | STRONG |
| P4-R3 | **SHOULD** run continuous radon monitoring in sealed soil-contact habitats; target as low as achievable, investigate above 100 Bq/m³ — **MISSION TIEBREAK** (cautious end; linear no-threshold) | EA-59, EA-60 | SPECULATIVE |
| P4-R4 | **MUST** keep the habitat smoke-free (radon × smoking multiplies risk) | EA-60 | STRONG |
<!-- /src -->

