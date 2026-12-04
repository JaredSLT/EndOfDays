# Research jot notes (2)
### Prevention & drills — emergencies research (P0-32)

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

