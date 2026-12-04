# Emergency response — emergencies research (P0-32)

#### From [`emergencies-A-physical-2026-10-09-water-thermal-power.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-water-thermal-power.md)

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

