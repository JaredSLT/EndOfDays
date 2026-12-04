# Evidence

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
| P7-F2 | **SHOULD** install automatic water sprinklers / mist heads in generator, battery and workshop rooms and sleeping corridors; isolation valves locked open and checked weekly | EA-11 | STRONG |
| P7-F3 | **MUST** separate power generation and battery rooms from living zones by fire-rated walls and doors, and keep them closed | EA-15, EA-16, EA-43 | PARTIAL |
| P7-F4 | **MUST** control combustible stowage: no stowage in passageways, generator rooms or near heat; monthly inspection | EA-13, EA-01 | STRONG |
| P7-F5 | **MUST** keep a night fire watch (awake person or verified automatic detection with an audible alarm in every sleeping room) every night | EA-13, EA-10 | STRONG |
| P7-F6 | **MUST** keep detection live during maintenance; if a system is off, post a person as fire watch | EA-14, EA-11 | PARTIAL |
| P7-F7 | **SHOULD** keep coolant/glycol and water away from wiring; clean any spill off cables | EA-01 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-fire.md L157 | applies: Crisis 2; Crisis 3 | skip: 0 -->
<a id="src-ea-fire-cleanup"></a>

##### Crisis 2 §2.F4 — Post-fire cleanup and re-entry [T/S]

###### Evidence

- **EA-06**: "The crew will systematically deploy Lithium Hydroxide (LiOH) and Ambient Temperature Catalytic Oxidizer (ATCO) canisters with portable fans attached in order to scrub the air of the combustion byproducts."; "it is desirable to isolate the contaminated volume in order to a) keep the crew safe from any contaminates and b) to speed up the cabin air turnaround through the cleaning canisters."; where a hatch must stay open, "a Kynar sheet, the size of the hatchway" acts as a barrier that "can easily be torn down" — STRONG (operational procedure)
- **EA-06**: analyzers are used "from the moment a combustion event occurred until the all-clear is declared" — STRONG
- **EA-09** Alptekin 2018 (smoke-eater prototype): removes combustion products "to levels below the spacecraft maximum allowable concentrations (SMAC) in < 10 min"; "Revitalizing the atmosphere thereby reduces the amount of oxygen that must be stored for emergencies." — PARTIAL (lab prototype)
- **EA-08**: CO SMAC 425 ppm (1 h) and 100 ppm (24 h) used as cleanup targets — PRECEDENT
- **EA-15** Vostok: after losing the power plant the crew drained water from all heating systems to stop freeze damage; indoor temperature fell to −31 °C; a backup engine was restarted next morning → a fire in the power room becomes a freeze emergency (see water-thermal-power file) — PARTIAL

###### Re-entry checklist (fire zone)

- Zone cool (door/wall by thermal camera), no smoulder after panels opened (overhaul)
- CO below 100 ppm (24 h SMAC; precedent) → **MISSION TIEBREAK** target for unmasked re-entry: CO < 25 ppm, O2 19.5–23.5%, CO2 < 0.5% and HF/HCl below detection on available tubes — SPECULATIVE (cautious end)
- Soot washed off surfaces (soot is corrosive and conductive); electronics inspected before power-up — SPECULATIVE
- Filters in shared ventilation changed — SPECULATIVE
- Contaminated cloth/foam bagged and stored outside living zones — SPECULATIVE
- Hotwash (existing Crisis 2) and log
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-fire.md L180 | applies: Crisis 2; Prep 7; Crisis 22 | skip: 0 -->
<a id="src-ea-fire-cases"></a>

##### Case studies (fire)

| Event | What went wrong | Lesson | Source / label |
|---|---|---|---|
| Apollo 1, 1967 | 100% O2 at 16.7 psia; Velcro/nylon fuel; inward hatch pinned by pressure; arc from damaged wiring; rescuers without breathing sets | Atmosphere + combustibles + door direction + rescue PPE | EA-01, EA-02 — PARTIAL |
| Mir, Feb 1997 (O2 candle) | Covered in existing Crisis 2 (LA-16/18/20) | — | existing |
| Vostok station, 1982 | Power-plant fire, one death; then a winter without main power | Power room = fire source; fire → freeze cascade | EA-15 — PARTIAL |
| Comandante Ferraz, 2012 | Generator-room fire, two deaths, station lost | Same | EA-16 — PARTIAL |
| Nerpa, 2008 | Fire system triggered accidentally: Freon release, 20 dead | Total flooding in occupied space | EA-04 — PARTIAL |
| USS Miami, 2012 | Arson during maintenance; detection off; gaps in attack | Detection during maintenance; continuous attack | EA-14 — PARTIAL |
| US Navy 15 major fires | Combustible stowage, off-hours | Housekeeping + night watch | EA-13 — STRONG |
| Losharik, 2019 | Battery-compartment fire; crew fought rather than evacuated; 14 dead of smoke | Retreat early | EA-17, EA-18 — PARTIAL |
| McMicken, 2019 | Battery runaway; clean agent did not stop it; door opened ~3 h later → explosion; firefighters injured | Do not open a gassy battery room | EA-43 — PARTIAL |
<!-- /src -->
