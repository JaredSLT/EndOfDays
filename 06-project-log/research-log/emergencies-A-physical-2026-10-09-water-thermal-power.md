# Emergencies track A — FLOODING / WATER LEAKS, THERMAL FAILURE, TOTAL BLACKOUT (2026-10-09)

*Jot notes. Part of track A. Index, reading key, hazard table, bibliography, placement: [`emergencies-A-physical-2026-10-09.md`](emergencies-A-physical-2026-10-09.md). Existing material linked, not repeated: Crisis 29 power fault trees FT-1..FT-6 and load-shed order; Crisis 3 degraded modes, unsafe-water tree, LA-24 (system MTBF ~42 days); Prep 8 water systems; Prep 23 stockpiles. This file adds: internal flood rates and electrical-in-water rules, the never-normalise-a-water-anomaly lesson, heat and cold time limits, the blackout cascade with case studies.*

---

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

<!-- src: emergencies-A-physical-2026-10-09-water-thermal-power.md L86 | applies: Crisis 3; Crisis 5; Crisis 29 | skip: 0 -->
<a id="src-ea-cold"></a>

##### Crisis 3 §3.C — Freeze (heating failure) — physiology, plant protection [E/T]

###### Evidence

- **EA-50** Brown 2012 (NEJM review): hypothermia is "an involuntary drop in core body temperature to <35°C [95°F]"; "Atrial fibrillation is common when the core temperature is less than 32°C (90°F)" and risk "increases substantially if the temperature is less than 28°C"; "Priorities for prehospital treatment include careful handling of the patient" — STRONG (review of large clinical literature)
- **EA-15** RGO (Vostok station 1982, from diaries): after the power-plant fire, outside about minus 70 °C; crew drained the heating systems: "Спустили воду из всех систем отопления" (our translation: drained the water from all the heating systems); indoor temperature "минус тридцать один" (minus 31 °C) then 34; survived the night around three kerosene heaters, sleeping clothed, pressed together; an old forgotten engine was restarted at 8 a.m. — PARTIAL (first-hand diary; Russian-language)
- **EA-52** NASA Apollo 13: "When the electrical systems were turned off, the spacecraft lost an important source of heat. The temperature dropped to 38 degrees Fahrenheit and condensation formed on all the walls." — PARTIAL
- **EA-53**: cold condensation risks short circuits at power-up — PARTIAL
- Physics: water expands ~9% on freezing; frozen pipes, tanks, pumps and treatment beds split; biological systems (bioreactors, plants, compost) die below their limits → heating loss becomes water and life-support loss — STRONG

###### Action card — HEATING FAILURE / FREEZE

| Time | Action | Tag |
|---|---|---|
| 0–10 min | [T] confirm; fault-find heating/power (Crisis 29); estimate hours to 0 °C in the plant room | [T] |
| 10–60 min | [E] everyone dresses in layers, hat, dry socks; consolidate into the smallest warm zone; close doors to cold zones | [E] |
| 10–60 min | [T] protect water: drain at-risk lines and pumps into insulated tanks, or keep a low flow; move medicines, cultures, seeds that must not freeze into the warm zone | [T] |
| 1 h+ | Combustion heaters only with CO alarm and ducted exhaust or fresh-air path (EA-42) | [T] |
| Any time | Cold casualty: handle gently, keep horizontal, insulate fully (including from the floor), warm the trunk, warm sweet drinks only if fully alert | [E] |
| Re-power | Dry condensation; insulation test; staged power-up (EA-53) | [T] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C3-C1 | **MUST** have a pre-planned drain-down for every water-filled system that can freeze, and a list of freeze-sensitive stores to move | EA-15 | PARTIAL |
| C3-C2 | **MUST** keep an independent, non-electric heat source with ducted exhaust and CO alarm, enough to hold one zone above 10 °C (50 °F) for all occupants — **MISSION TIEBREAK** on 10 °C | EA-15, EA-42 | SPECULATIVE |
| C3-C3 | **MUST** stock insulated sleeping kit for every occupant rated to the coldest credible indoor temperature | EA-15, EA-52 | PARTIAL |
| C3-C4 | **MUST** handle hypothermic casualties gently and horizontally; trunk-first rewarming | EA-50 | STRONG |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-water-thermal-power.md L120 | applies: Crisis 29; Crisis 3; Prep 11 | skip: 0 -->
<a id="src-ea-blackout"></a>

##### Crisis 29 §29.X — Total blackout: how it cascades through life support [E/T/S]

###### Evidence

- **EA-15** Vostok 1982: mechanic Karpenko ran to the switchboard to de-energise the wiring because "Так поступить предписывала инструкция" (our translation: the instructions required this); "Но, выключив свет, сам Карпенко оказался в ловушке. В темноте и в едком дыму" (our translation: but having switched off the light, Karpenko himself was trapped, in darkness and in acrid smoke) — he died near the exit → de-energising can kill the person doing it if lighting goes too — PARTIAL (single event, careful reconstruction)
- **EA-15**: an old, forgotten engine "в восемь часов Борис Моисеев запустил" (was started at eight o'clock) and gave radio power by evening → keep a dissimilar, simple standby that someone can start by hand — PARTIAL
- **EA-29** Mir Spektr: sealing the damaged module cut solar power to the rest of the station — PARTIAL
- **EA-54** NYU: distribution in the basement defeated rooftop generators; automatic safety shut-off of fuel pumps cut supply for ~1 h — PARTIAL
- **EA-37 / EA-36** ISS 2015: protective shutdown of a cooling loop forced equipment powerdowns → protective trips cascade — PARTIAL
- **EA-53** Apollo 13: powered-down cold vehicle; power-up risk from condensation — PARTIAL
- **LA-24** (existing): life-support systems fail on average every ~42 days → blackouts are expected events, not rare ones — PARTIAL

###### Blackout cascade (text fault tree; times from the arithmetic in toxic-atmos and this file; cautious end)

```
TOTAL POWER LOSS
├─ 0 s     Lights out → falls, panic, can't find kit   → emergency lights (own batteries) + glow markings
├─ 0 s     Fans stop → local stagnant air; scrubber/filters stop
│           └─ CO2: 10 m³/person reaches 1% in ~4 h, 3% in ~12 h (no scrubbing) → backup absorbent + battery fan
├─ 0 s     Alarms/detectors → on own batteries? if not, fire/CO/gas detection lost → set fire/CO watch
├─ 0 s     Pumps stop → water supply, cooling loops, sump pumps; flood if sump-dependent
├─ minutes Comms down unless on UPS
├─ hours   Heating/cooling lost → freeze or heat path (this file)
├─ hours   Refrigerated food/medicines warm (Prep 8 / Crisis 12)
├─ hours–days O2 falls (slower than CO2 rises), bioreactors/plants stressed
└─ on restart: condensation shorts, inrush, start-order mistakes → staged restart checklist
```

###### Action card — TOTAL BLACKOUT

| Time | Action | Tag |
|---|---|---|
| 0–60 s | Stay still until emergency lights/torches come on; call out names; Gather at nearest muster point by glow markings | [E] |
| 1–10 min | Count; watch [T] checks: is it a fire/flood-caused trip? (do not reset into a fault); start backup CO2 absorbent + battery fans in occupied zone; set a human fire/CO watch if detectors are off | [T] |
| 1–10 min | Shed all loads at the panels before restoring (prevents overload and identifies faults) | [T] |
| 10–60 min | Crisis 29 fault trees FT-1..6; start the standby source; restore in priority order: lights/comms → CO2 removal/air movement → detection → water pumps → heating/cooling → other | [T/S] |
| > 1 h | If no restoration: consolidate everyone into one zone; ration activity; begin thermal and water protection cards | [S] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C29-X1 | **MUST** fit emergency lighting on its own batteries in every room and route, independent of the circuits people may switch off in an emergency; personal torch at every bunk | EA-15 | PARTIAL |
| C29-X2 | **MUST** keep fire, CO and gas detection and the alarm system on their own batteries (≥ 72 h — **MISSION TIEBREAK**) | EA-15, EA-42, EA-10 | PARTIAL / SPECULATIVE |
| C29-X3 | **MUST** keep a dissimilar, hand-startable standby power source in a separate fire zone from the main plant | EA-15, EA-16 | PARTIAL |
| C29-X4 | **MUST** have a written restore order with CO2 removal and air movement first after lights/comms | arithmetic (CO2 binding) | STRONG |
| C29-X5 | **MUST NOT** reset a protective trip until the cause (fire, flood, gas) is excluded | EA-54, EA-36 | PARTIAL |
| C29-X6 | **SHOULD** list which protective trips (gas, flood, coolant) cut which loads, and plan for each | EA-37, EA-54 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-water-thermal-power.md L173 | applies: Crisis 22 | skip: 0 -->
<a id="src-ea-wtp-cases"></a>

##### Case studies (water / thermal / power)

| Event | What happened | Lesson | Source / label |
|---|---|---|---|
| NYU, Sandy 2012 | Basement distribution + fuel-vault flood; ~1 h fuel loss; evacuation | Critical gear above flood level | EA-54 — PARTIAL |
| EVA 23, 2013 | Water in helmet first seen on EVA 22, misdiagnosed; 1–1.5 L next time | Never normalise water anomalies | EA-55 — PARTIAL |
| Vostok, 1982 | Power-plant fire; −31 °C indoors; drained heating; hand-started old engine | Drain-down plan; dissimilar standby; lights independent | EA-15 — PARTIAL |
| Apollo 13, 1970 | Powered down to 38 °F (3 °C); condensation; power-up risk | Dry before re-energising | EA-52, EA-53 — PARTIAL |
| Chicago 1995 | ~700 excess deaths; bed-bound and isolated died | Welfare checks by name | EA-49 — STRONG |
<!-- /src -->
