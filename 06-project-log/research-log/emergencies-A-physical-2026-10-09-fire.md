# Emergencies track A — FIRE IN A CLOSED ATMOSPHERE (2026-10-09)

*Jot notes. Part of track A. Index, reading key, hazard table, bibliography, placement: [`emergencies-A-physical-2026-10-09.md`](emergencies-A-physical-2026-10-09.md). Existing material linked, not repeated: Crisis 2 (galley oil fire, battery gas FT-3 with LP-10 HF yield, breathing apparatus at every bunk LA-17, dissimilar suppression, scrub smoke/CO without opening the envelope, O2-candle rules LA-16/18/20, hotwash); Crisis 29 (power); Prep 7 §7.F (fire and O2-generator hazards: materials, O2/H2 siting, breathing sets, smoke scrubbing); Prep 35.1-9 (galley fire blanket/extinguisher, tiebreak). This file adds: fire timeline in sealed volumes, agent toxicity numbers, ISS fire doctrine, post-fire cleanup, detection evidence, and the case studies.*

---

<!-- src: emergencies-A-physical-2026-10-09-fire.md L10 | applies: Crisis 2 | skip: 0 -->
<a id="src-ea-fire-what"></a>

##### Crisis 2 §2.F1 — What happens: fire timeline in a closed volume [E/T]

###### Evidence

- **EA-01** Apollo 204 Review Board (1967): "Death of the crew was from asphyxia due to inhalation of toxic gases due to fire. A contributory cause of death was thermal burns."; "It is estimated that consciousness was lost between 15 and 30 seconds after the first suit failed. Chances of resuscitation decreased rapidly thereafter and were irrevocably lost within 4 minutes." — PARTIAL (one event; 100% O2 atmosphere)
- **EA-02** NASA OSMA: "Their burns were likely survivable." → gas, not flame, kills in a sealed fire — PARTIAL
- **EA-01**: first crew fire report 23:31:04.7 GMT; "The cabin ruptured at a time of about 23:31:19 GMT and at a pressure of at least 29 psia." → in pure O2 at 16.7 psia the closed cabin went from first call to rupture at ≥ 200 kPa (29 psia) in ~15 s — PARTIAL (extreme atmosphere; shows sealed-volume pressure rise)
- **EA-17** BBC 2019 (Losharik submarine): "it was a fire in the battery compartment, and then it spread"; the 14 "died of smoke inhalation" — PARTIAL
- **EA-08** Urban et al. 2024 (Saffire VI, large fires in an uncrewed spacecraft): "Overall, the temperature and pressure rise in the spacecraft were found to be less significant than the increase in carbon dioxide and carbon monoxide." — PARTIAL (real burns in a real closed vehicle, normal air)
- **EA-07** Kerber 2012 (UL side-by-side rooms): "The modern room flashed over in 3:30 to 4:45 and the legacy room flashed over in 29:30 to 34:15" → modern synthetic furnishings take a room to flashover in under 5 minutes — STRONG (repeated full-scale tests)
- **EA-12** FSRI Close Before You Doze: in tests the closed bedroom stayed near 100 °F (38 °C) and 600 ppm CO while the open room reached 500 °F (260 °C) and 6,000 ppm — STRONG (repeated full-scale tests)
- **EA-39 / LX-08** (oxygen-displacing gases; see toxic-atmos file): a closed volume made O2-poor by fire products or agents gives no warning — STRONG
- **LP-10** (existing): Li-ion fires release HF 20–200 mg/Wh — PARTIAL
- **EA-43** McMicken (battery room, below): gases "Hydrogen ... Ethylene, Methane, Carbon Monoxide, Carbon Dioxide" accumulate if a battery runs away without flame → explosion risk on door opening — PARTIAL

###### Timeline (cautious end of the evidence; normal-air habitat)

| Time from ignition | What happens | Source / label |
|---|---|---|
| 0–2 min | Smouldering or small flame; smoke layer forms; detector should alarm | EA-10 — STRONG |
| 2–5 min | Modern-furnished room can flash over; untenable heat/CO in the room of origin | EA-07 — STRONG |
| 3–10 min | Smoke/CO spread through open doors and shared ventilation; closed doors hold rooms tenable | EA-12 — STRONG |
| 10 min – hours | Sealed volume: CO and CO2 rise, O2 falls, HF/HCl from cables and batteries; no outside air to dilute | EA-08, LP-10 — PARTIAL |
| Hours – days | Smouldering re-ignition; residue corrosion; off-gas from cleanup | EA-06, EA-14 — PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-fire.md L39 | applies: Crisis 2 | skip: 0 -->
<a id="src-ea-fire-actions"></a>

##### Crisis 2 §2.F2 — Immediate actions; ISS fire doctrine [E/T/S]

###### Evidence

- **EA-06**: automatic vehicle response on a fire alarm: "Intramodular and intermodular fans are deactivated, gas introduction is terminated, oxygen generation systems are deactivated, and location specific fans are deactivated, all performed in order to stop flowing air/oxygen towards the combustion event." — STRONG (operational practice, 20 years)
- **EA-06**: crew "will proceed to unpower the equipment behind the panel ... If that does not extinguish the fire, they will utilize a fire extinguisher"; "If the fire extinguisher fails to stop the event, crew will proceed to a partial powerdown of the entire module they are located in, followed by a full powerdown and evacuation of the module. These last steps have significant repercussions and thus is the last resort." — STRONG
- **EA-06**: the crew "will constantly monitor air quality using hand-held combustion product analyzers to ensure their gathering point remains a safe haven with a clean atmosphere." — STRONG
- **EA-06**: fireport = "a specially designed and labeled hole allowing access to the closed volumes without requiring the time or effort to remove panels"; a sampling probe locates the fire behind panels — PARTIAL
- **EA-06** (masks): PBA is "perfect suited to protect the crew during initial egress from a contaminated volume" but "A positive pressure oxygen masks that releases oxygen into the surrounding cabin and creating an oxygen bubble around the crew’s face, is far from ideal when they are near a combustion event"; the filter respirator "cannot filter out carbon dioxide (CO2)", so crew must "be on a PBA when discharging a CO2 extinguisher" — STRONG
- **EA-05** Graf (NASA, ISS fire-response equipment): "the Portable Breathing Apparatus offers no more than 15 minutes of capability, and continued use of hose based supplied oxygen systems increases the oxygen content in a fire situation"; the filtering respirator cartridge is "qualified to provide up to 90 minutes of capability, and because it is a filtering respirator it does not add oxygen to the environment." → supplied-air set for escape and CO2 discharge, filter respirator for search and cleanup in a habitat with normal O2; know which you hold — PARTIAL
- **EA-05**: "Fine Water Mist extinguishes a fire without creating a large volume of air with reduced oxygen and elevated CO2." — PARTIAL
- **EA-01** Apollo 1: "With a slightly higher pressure inside the Command Module than outside, opening the inner hatch is impossible because of the resulting force on the hatch." → fire raises pressure; inward-opening doors can be pinned — PARTIAL
- **EA-01**: hatches were opened about 5 minutes after the first report; "The doctors were not equipped with breathing apparatus" — PARTIAL
- **EA-18** RCI 2019 (Kommersant reconstruction, Losharik): the crew "could easily have evacuated" to the safer section; "Instead, they all fought to extinguish the fire." ; each breathing set gave ≥ 20 min and they were used up — PARTIAL (press reconstruction of a classified event; label as reported)
- **EA-14** Portland Press Herald (USS Miami fire 2012, Navy report): there were "two hour-long periods in which no water was put on the flames" while command and firefighting were reorganised — PARTIAL
- **EA-15** RGO (Vostok station fire, 1982): mechanic Karpenko died in the burning diesel power plant after de-energising wiring per the instructions; crew fought with snow; the roof was failing within ~20 min — PARTIAL (Russian-language source; first-person history)
- **EA-16** BBC (Comandante Ferraz, 2012): "Officials said the fire started in a machine room housing energy generators"; two died fighting it — PARTIAL

###### Action card — FIRE / SMOKE

| Time | Action | Tag |
|---|---|---|
| 0–60 s | **WARN**: shout FIRE plus the place, hit the alarm. If it is incipient (waste-bin size, no flashover signs) and you are already beside the right extinguisher with a clear escape behind you: one attempt | [E] |
| 0–60 s | Cut power to the item if a switch is at hand (unplug, local breaker) | [E] |
| 0–60 s | **Close the door** of the fire room as you leave | [E] |
| 0–60 s | Everyone else: **GATHER** at the fire muster point on the far side of a closed door; take the bunk breathing set (LA-17) | [E] |
| 1–10 min | **COUNT** heads; report missing persons and their last place | [E/T] |
| 1–10 min | Fire team (2 minimum, PBA on, standby at the door): de-energise the zone; attack with water mist; CO2 only if the room volume check passes and the team is on supplied air | [T] |
| 1–10 min | Stop shared ventilation between zones (fans/dampers) to keep smoke from spreading; keep the refuge zone's scrubbers on | [T] |
| 1–10 min | **Escalate to retreat** if: flame overhead, room filling with smoke to below waist height, breathing set below half, or the attack is not working after one extinguisher — close the door and leave | [T] |
| 10–60 min | Hold the zone closed; monitor door temperature (back of hand / thermal camera), CO, O2, CO2 on the safe side | [T] |
| 10–60 min | Begin atmosphere cleanup in the safe zone (scrubbers, filters); masks stay on in contaminated areas | [T] |
| > 1 h | Re-entry only by [T] pair on PBA, after zone cooled; overhaul for hidden smoulder (open panels, thermal camera) | [T/S] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C2-F1 | **MUST** de-energise the burning item first, then extinguish, then de-energise the zone only if the extinguisher fails (zone powerdown is last resort) | EA-06 | STRONG |
| C2-F2 | **MUST** close the door on the fire room when leaving; all sleeping rooms have doors and the rule "close before you doze" | EA-12 | STRONG |
| C2-F3 | **MUST** retreat (close and leave) once a fire is beyond incipient stage, unless trapped; fighting an established fire in a sealed habitat with finite breathing gas is the Losharik failure | EA-18, EA-17 (and EA-07 flashover time) | PARTIAL |
| C2-F4 | **MUST** mark breathing-set durations on the set and train them: supplied-O2/air set (≈ 15 min) for first escape and whenever a CO2 extinguisher is discharged; filter respirator (≈ 90 min) for search and cleanup only where O2 is normal — it supplies no O2 and does not remove CO2 | EA-05, EA-06 | STRONG |
| C2-F4b | **MUST** stop fans, gas make-up and O2 generation feeding the fire zone on any fire alarm (automatic where possible) | EA-06 | STRONG |
| C2-F5 | **MUST** give rescuers/medics breathing sets; nobody enters smoke without one | EA-01, EA-39 | PARTIAL |
| C2-F6 | **MUST** keep fire attack continuous; hand over command without stopping water | EA-14 | PARTIAL |
| C2-F7 | **SHOULD** use outward-opening doors on fire-risk rooms, or doors that cannot be pinned by overpressure | EA-01 | PARTIAL |
| C2-F8 | **SHOULD** fight/sample from outside the room through a labelled fire port / door slot where possible (ISS fireports) | EA-06 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-fire.md L91 | applies: Crisis 2; Prep 7 | skip: 0 -->
<a id="src-ea-fire-agents"></a>

##### Crisis 2 §2.F3 / Prep 7 §7.F — Suppression agents and their toxicity [T/S]

###### Evidence

- **EA-03** EPA 2000 (CO2 as a fire suppressant): "At the minimum design concentration (34 percent) for its use as a total flooding fire suppressant, carbon dioxide is lethal." — STRONG (agency review of decades of incident data)
- **EA-03** effects table: > 17% CO2 gives loss of consciousness and death "within 1 minute"; 10–15% within several minutes; 7–10% within a few minutes to an hour — STRONG
- **EA-03**: "72 deaths and 145 injuries" in CO2 suppression incidents from 1975 — STRONG (repeated real incidents)
- **EA-04** NBC/AP (Nerpa submarine, 2008): "The victims died of poisoning from Freon gas that was released Saturday when the fire-extinguishing system accidentally turned on"; 20 killed, 21 injured (crew and shipyard workers) — PARTIAL
- **EA-05** Graf: water mist avoids the low-O2/high-CO2 cloud — PARTIAL
- **EA-06**: "In order to extinguish a lithium ion battery fire, that high energy must be removed from the system."; "ISS crews only use water mist extinguishers for fires in the cabin; if a fire were to occur within a system or payload rack, the ISS crew use only CO2 extinguishers." (water is hard to remove from inside equipment); halon rejected because of "conversion into toxic gasses that occur when halon interacts with high temperatures" — STRONG
- **EA-43** McMicken: "clean agent fire suppression systems are designed to extinguish incipient fires in ordinary combustibles. Such systems are not capable of preventing or stopping cascading thermal runaway in a BESS." — PARTIAL
- Arithmetic (2.7 kg / 6 lb CO2 extinguisher → ~1.47 m³ gas at 20 °C): discharged fully into a closed room it gives ~14.7% CO2 in 10 m³ (350 ft³), 7.3% in 20 m³, 2.9% in 50 m³, 1.5% in 100 m³ → small rooms reach EA-03's lethal bands from one hand extinguisher — STRONG (stoichiometry × EA-03)

###### Agent selection table (sealed habitat)

| Agent | Good for | Danger in a sealed habitat | Default |
|---|---|---|---|
| Water / water mist | Class A, Li-ion (cooling), most cabin fires | Electrical shock if not de-energised; water damage; steam | Default first agent (C2-F9) |
| CO2 (hand) | Electrical, small liquid fires | Asphyxiant; lethal in small rooms (table above); no cooling → re-ignition | Only in rooms ≥ 50 m³ per extinguisher, or with supplied air (C2-F10) |
| CO2 / inert gas (total flooding) | Unoccupied machinery spaces | Lethal at design concentration (EA-03) | Never in occupied/occupiable spaces without lockout (C2-F11) |
| Halocarbon "clean agents" (HFC/halon/fluoroketone) | Electronics rooms | Decompose to HF in fire; asphyxiation if accidentally discharged (EA-04) | Same lockout as total flooding; does not stop Li-ion runaway (EA-43) |
| Dry chemical powder | Liquid/electrical fires | Powder cloud in a sealed volume: breathing irritant, hard to clean, damages electronics | Galley/workshop only; filters ready (SPECULATIVE) |
| Foam | Liquid fuels | Cleanup load; water use | Fuel store only |
| Wet chemical / fire blanket | Cooking oil | — | Galley (existing Crisis 2) |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C2-F9 | **MUST** make water mist (or water spray) the default hand-held agent for occupied zones | EA-05, EA-06, EA-03 | PARTIAL |
| C2-F10 | **MUST NOT** place a CO2 extinguisher where a full discharge would exceed 5% CO2 in the closed room (roughly < 30 m³ / 1,060 ft³ per 2.7 kg unit) unless users have supplied air — **MISSION TIEBREAK** (5% chosen as cautious end; EA-03 bands) | EA-03 + arithmetic | SPECULATIVE |
| C2-F11 | **MUST NOT** install total-flooding gas systems in any occupied or occupiable space unless they have a mechanical lockout while people are inside, a pre-discharge alarm and delay, and auto-ventilation of the discharged zone to a non-occupied volume | EA-03, EA-04 | STRONG (repeated deaths) |
| C2-F12 | **SHOULD** assume any gaseous agent will need to be removed afterwards with scrubbers you have; plan that capacity | EA-08, EA-09 | PARTIAL |
<!-- /src -->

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
