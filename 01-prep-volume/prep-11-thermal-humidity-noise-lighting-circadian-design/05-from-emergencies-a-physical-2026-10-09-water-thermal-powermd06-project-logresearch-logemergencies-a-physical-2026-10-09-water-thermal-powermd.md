# From [`emergencies-A-physical-2026-10-09-water-thermal-power.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-water-thermal-power.md)

<!-- src: emergencies-A-physical-2026-10-09-water-thermal-power.md L10 | applies: Crisis 3; Crisis 29; Prep 8; Prep 4; Prep 11 | skip: 0 -->
<a id="src-ea-flood"></a>

##### Crisis 3 §3.W — Flooding, internal water leaks and electricity in wet conditions [E/T]

###### Evidence

- **EA-54** ProPublica 2012 (NYU hospital, Hurricane Sandy): "A portion of the hospital’s power distribution circuits, which direct the generated electricity out into various areas of the hospital, were located in the hospital’s basement."; "a rapid, forceful rise in water breached the underground vault that holds the fuel tank. Sensors within the vault automatically shut off the fuel pumps."; loss "lasted about an hour. During that period, he said, hospital leaders decided to evacuate."; "The hospital decided not to use the elevators out of concern for safety." — PARTIAL (one event, detailed account)
- **EA-54**: areas fed through "a circuit panel located on a higher floor of the hospital regained electricity" → height of distribution decides what survives a flood — PARTIAL
- **EA-55** NASA EVA 23 Mishap Investigation Board: "The occurrence of minor amounts of water in the helmet was normalized."; "had the source of the water at the end of EVA 22 been investigated thoroughly, EVA 23 and the subsequent mishap would not have occurred."; water in helmet "estimated at 1 to 1.5 liters" — PARTIAL (one event; strong investigation)
- **EA-01** Apollo 1: "Dried water/glycol on wiring insulation leaves a residue which is electrically conductive and combustible." → a coolant leak on wiring is a delayed fire source — PARTIAL
- **EA-53** NASA OSMA Apollo 13: "A primary concern was whether cold condensation on the instrumentation would cause it to short circuit when power returned" → dry before re-energising — PARTIAL
- **EA-06**: a water spill is a Level-0 toxic release needing one containment layer; water discharged inside equipment is "nearly impossible" to remove → keep water away from electronics — STRONG
- Worked arithmetic (orifice flow, Cd 0.6, water at 300 kPa / 3 bar / 44 psi line pressure): 1 mm (0.04 in) pinhole ≈ 0.7 L/min (≈ 1,000 L / 260 US gal per day); 5 mm hole ≈ 17 L/min; burst 15 mm (½ in) pipe ≈ 155 L/min (≈ 9,300 L/h) → a burst line can empty a domestic-scale water store in about an hour; a pinhole loses a day's drinking water for ~190 people per day (at 5.3 L/person) — STRONG (physics); application SPECULATIVE
- In a closed-loop habitat, lost water is lost life-support inventory (Prep 8), plus mould and slip/electrical hazards — SPECULATIVE
- Electricity in water: no shock-outcome source obtained in this track (gap); residual-current devices (GFCI/RCD) are standard building practice — PRECEDENT only

###### Action card — WATER LEAK / FLOOD

| Time | Action | Tag |
|---|---|---|
| 0–60 s | Shout WATER plus the place. Do not step into water that may touch powered equipment or sockets | [E] |
| 0–60 s | Shut the nearest isolation valve if you can reach it dry; otherwise the zone main valve | [E] |
| 0–60 s | Cut power to the wet zone from a dry panel outside it | [E/T] |
| 1–10 min | Gather/Count if the zone is cleared; contain with absorbents, dams, catch trays; move critical spares and medicines up | [E/T] |
| 1–10 min | Record water lost (tank levels before/after) — inventory matters | [T] |
| 10–60 min | Find source: follow the water upstream; dye or tissue; check condensate and coolant loops (glycol is toxic and leaves conductive residue) | [T] |
| 10–60 min | Pump/mop to a recovery tank (water can be re-treated, not discarded) | [T] |
| > 1 h | Dry everything wet (fans, dehumidifier, heat); insulation-test wiring before power-up; clean glycol off cables; watch for mould 2–4 weeks | [T/S] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C3-W1 | **MUST** place main electrical distribution, generators' fuel pumps and controls, and life-support control above the highest credible flood level; nothing critical in sumps or basements | EA-54 | PARTIAL |
| C3-W2 | **MUST** fit isolation valves on every branch and a whole-zone valve reachable without entering the zone; mark them; label flow direction | arithmetic; EA-54 | PARTIAL |
| C3-W3 | **MUST** isolate power to a wet zone before anyone enters standing water | EA-53, EA-06; precedent | PARTIAL |
| C3-W4 | **MUST** investigate every unexplained water appearance (drip, damp, puddle, water in a mask/suit) to root cause before the item is used again; no normalising | EA-55 | PARTIAL |
| C3-W5 | **MUST** dry and insulation-test wet or condensation-soaked electrical equipment before re-energising | EA-53, EA-01 | PARTIAL |
| C3-W6 | **SHOULD** fit leak sensors with auto shut-off valves under tanks, loops and fittings; residual-current protection on all circuits near water | precedent; arithmetic | SPECULATIVE |
| C3-W7 | **SHOULD** route recovered flood water back to treatment (closed-loop inventory) | Prep 8 link | SPECULATIVE |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-water-thermal-power.md L53 | applies: Crisis 3; Crisis 5; Crisis 12; Prep 11 | skip: 0 -->
<a id="src-ea-heat"></a>

##### Crisis 3 §3.H — Overheat (cooling failure) — physiology and time limits [E/T]

###### Evidence

- **EA-47** Vecellio 2022 (young healthy adults, chamber): "Mean Twb,crit values were relatively constant across 36°C -40°C humid environments and averaged 30.55 ± 0.98°C but progressively decreased (higher deviation from 35°C) in hotter, dry ambient environments."; "that threshold is well below 35°C" → in humid sealed air, uncompensable heat begins near wet-bulb 31 °C (88 °F) even for the young and fit — STRONG (controlled experiments; young adults only, so older/ill lower)
- **EA-48** Filep 2020 (systematic review, 521 exertional heat-stroke patients): "Zero patients died (0/521, 0.00%) when treatment included a modality with an adequate cooling rate. Conversely, 23 patients died (23/521, 4.41%) with insufficient cooling." (adequate = > 0.15 °C/min) — STRONG
- **EA-49** Semenza 1996 (Chicago 1995 heat wave case-control): "the strongest risk factors for heat-related death were being confined to bed (odds ratio, 8.2) and living alone (odds ratio, 2.3)"; "those who did not leave home each day (odds ratio, 6.7)"; working air conditioners odds ratio 0.3 — STRONG
- **EA-37** ISS: isolating a cooling loop halves cooling and forces load-shedding → toxic or fire responses can cause the heat problem — PARTIAL
- Physics: in a sealed habitat with cooling lost, every person (~100 W resting) and every powered device heats the air; humidity also rises (people and wet surfaces), so wet-bulb climbs faster than dry-bulb; shedding electrical load cuts heat directly — STRONG (energy balance)

###### Action card — COOLING FAILURE / OVERHEAT

| Time | Action | Tag |
|---|---|---|
| 0–10 min | [T] confirm (two thermometers, wet-bulb or humidity); shed non-essential electrical loads (they are heaters); stop cooking/hot water | [T] |
| 10–60 min | [E] rest, drink, wet skin + fan; move people to the coolest zone (lowest, most thermal mass); check every bed-bound, ill and solitary person by name every hour | [E] |
| 10–60 min | [T] fault-find cooling (Crisis 3/29); dehumidify if possible (humidity is half the hazard) | [T] |
| Any time | Heat-stroke signs (confusion, collapse, hot skin): cool at once by whole-body cold water immersion or continuous soaking + fanning; do not wait to measure | [E/T] |
| > 1 h | Wet-bulb ≥ 28 °C (82 °F) with no fix: [S] decides on moving people to another zone / outside if survivable | [S] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C3-H1 | **MUST** measure wet-bulb (or temperature + humidity) in every occupied zone and alarm at wet-bulb 26 °C (79 °F); emergency at 28 °C (82 °F) — **MISSION TIEBREAK** (cautious end below the 30.6 °C young-adult limit, because older, ill and children tolerate less) | EA-47 | SPECULATIVE |
| C3-H2 | **MUST** be able to cool a heat-stroke casualty faster than 0.15 °C/min: a body-sized tub or tarp-taco and cold water kept ready in summer/hot conditions | EA-48 | STRONG |
| C3-H3 | **MUST** run a name-by-name welfare check of bed-bound, ill, isolated people at least hourly during any heat event | EA-49 | STRONG |
| C3-H4 | **SHOULD** shed electrical loads first in a cooling failure; pre-list them | physics, EA-37 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-water-thermal-power.md L120 | applies: Crisis 29; Crisis 3; Prep 11 | skip: 0 -->
<a id="src-ea-blackout"></a>

