# Research jot notes (2)
### Operate & fix — emergencies research (P0-32)

#### From [`emergencies-A-physical-2026-10-09-water-thermal-power.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-water-thermal-power.md)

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

#### From [`emergencies-B-biomedical-2026-10-09-part4-mould-pest.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part4-mould-pest.md)

<!-- src: emergencies-B-biomedical-2026-10-09-part4-mould-pest.md L90 | applies: Crisis 3; Prep 10; Prep 4 | skip: 0 -->
<a id="src-eb-b9-8"></a>

##### B9.8 Defaults (proposed) — mould and allergen bloom

| # | Default | Evidence | Label |
|---|---|---|---|
| B9-1 | **MUST** treat any leak or persistent dampness as an emergency fixed at the root cause, not just cleaned | EB2-76, EB2-77 | STRONG / PARTIAL |
| B9-2 | **MUST** contain mould remediation and repairs that raise dust (sheeting, HEPA, negative pressure) and move at-risk people away first | EB2-79 | STRONG |
| B9-3 | **MUST** keep an at-risk register (immunocompromised, severe asthma, infants, frail elderly) for environmental exposures | EB2-79 | PARTIAL; groups beyond haematology MISSION TIEBREAK |
| B9-4 | **SHOULD** inspect known mould risk spots monthly and track respiratory visits by zone | EB2-78, EB2-76 | MISSION TIEBREAK — SPECULATIVE |
| B9-5 | **MUST** give every asthmatic a written action plan and keep reliever inhalers in reach | EB2-77 | PARTIAL |
<!-- /src -->

