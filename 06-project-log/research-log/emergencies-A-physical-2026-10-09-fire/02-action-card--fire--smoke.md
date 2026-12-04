# Action card — FIRE / SMOKE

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

