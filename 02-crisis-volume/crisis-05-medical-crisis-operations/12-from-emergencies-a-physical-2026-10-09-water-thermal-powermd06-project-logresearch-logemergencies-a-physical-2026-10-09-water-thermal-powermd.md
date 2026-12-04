# From [`emergencies-A-physical-2026-10-09-water-thermal-power.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-water-thermal-power.md)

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

