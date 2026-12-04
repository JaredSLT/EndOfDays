# Operate & fix — emergencies research (P0-32)

#### From [`emergencies-A-physical-2026-10-09-fire.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-fire.md)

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

