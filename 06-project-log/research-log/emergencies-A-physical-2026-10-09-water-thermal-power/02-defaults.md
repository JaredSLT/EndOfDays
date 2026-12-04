# Defaults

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

