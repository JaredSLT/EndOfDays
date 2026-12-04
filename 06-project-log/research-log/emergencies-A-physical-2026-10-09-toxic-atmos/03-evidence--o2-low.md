# Evidence — O2 low

- **EA-39** CSB: "unconsciousness after only one or two breaths. The exposed person has no warning and cannot sense that the oxygen level is too low."; "An atmosphere of only 4 to 6 percent oxygen causes the victim to fall into a coma in less than 40 seconds." — STRONG
- **EA-39**: "a worker mistakenly used nitrogen instead of air to purge a confined space"; "workers inadvertently connected the hose for their breathing-air respirator to a pure nitrogen line." → wrong-gas connections are a real killer; make them impossible — STRONG
- **EA-56 / EA-57** time of useful consciousness (see breach file) — PARTIAL
- Existing: LA-08 (cognition), Crisis 3 O2-falling tree

###### Evidence — O2 high

- **EA-01** Apollo 1: 100% O2 at 16.7 psia turned a wiring arc into a fatal fire in seconds — PARTIAL
- **EA-58** Erzurum 1993: "tracheobronchitis usually developing after 12 h of exposure to 100% O2"; "After 14.8 +/- 0.2 h of 100% O2, 24 of 33 individuals had evidence of tracheobronchitis." — PARTIAL (normal volunteers, n=33)
- **EA-64** Chawla & Lavania 2001: "Pulmonary toxic effect of oxygen can arise after prolonged exposure to oxygen > 0.5 ATA."; "100% oxygen can be tolerated at sea level for about 24–48 hours without any serious tissue damage." — PARTIAL (review)
- Existing LA-16/18/20 (O2 candles), LX-09; CSB cites OSHA 19.5–23.5% band (precedent)
- In a habitat, O2 enrichment comes from: electrolyser or O2-bottle leak into a closed cupboard, O2 concentrator vent, over-correction after a CO2/O2 event. Fire risk rises long before lung toxicity (fire is the binding hazard) — SPECULATIVE (reasoning on EA-01 + EA-58)

###### Worked arithmetic — sealed zone, NO scrubbing, NO O2 added (per person: CO2 1.085 kg/day ≈ 24.6 L/h; O2 used 0.895 kg/day ≈ 28 L/h; LW-01)

| Free volume per person | CO2 0.5% | CO2 1% | CO2 3% | CO2 5% | O2 → 19.5% | O2 → 17% | O2 → 15% |
|---|---|---|---|---|---|---|---|
| 10 m³ (350 ft³) | 1.9 h | 3.9 h | 12 h | 20 h | 5.3 h | 14 h | 21 h |
| 50 m³ (1,770 ft³) | 9.4 h | 19.5 h | 60 h | 101 h | 27 h | 71 h | 107 h |
| 100 m³ (3,530 ft³) | 19 h | 39 h | 120 h | 202 h | 54 h | 143 h | 214 h |

- Reading: CO2 reaches every harm band well before O2 does → in a power or scrubber failure, CO2 removal is the first thing to restore; O2 bottles alone do not save a sealed refuge — STRONG (stoichiometry; inputs PARTIAL)
- An active person makes ~2× CO2 (cautious): halve all times during heavy work — SPECULATIVE (rough factor)
- CO2 from a hand extinguisher (fire file) adds a step change: 2.7 kg in 20 m³ = 7.3% at once — STRONG (arithmetic)

###### Action card — CO2 RISING (no scrubbing)

| Time | Action | Tag |
|---|---|---|
| 0–60 s | Note CO2 reading and time; tell the watch | [E] |
| 1–10 min | Reduce activity; open the zone to the largest connected clean volume (dilution buys time ∝ volume); start backup scrubber (LiOH/soda lime + fan) | [T] |
| 10–60 min | Fault-find main scrubber (Crisis 3 tree); move people to the zone with working scrubbing; children, pregnant and ill first | [T] |
| > 1 h | If CO2 > 1% and rising with no scrubbing: ration activity, sleep, start emergency absorbent; plan evacuation to another habitat zone or outside if outside is survivable | [S] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C3-A1 | **MUST** hold CO2-removal backup (chemical absorbent + battery fan) able to serve all occupants for ≥ 72 h, in two physically separate places — **MISSION TIEBREAK** on 72 h (*P0-32d 2026-10-09: the 72 h sits inside each refuge and is part of the P0-31f ≥90-day reserve*) | EA-51, arithmetic | PARTIAL / SPECULATIVE |
| C3-A2 | **MUST** make gas connectors gas-specific (non-interchangeable fittings) and label lines; nitrogen/inert lines never share a fitting type with breathing air | EA-39 | STRONG |
| C3-A3 | **MUST** keep O2 between 19.5% and 23.5% at 1 atm; alarm at 23.5% and treat O2 > 25% as a fire emergency (no ignition sources, stop O2 source, dilute) — **MISSION TIEBREAK** on 25% (*reconciled P0-32j 2026-10-09: P0-31e governs — upper alarm 23 %, no enrichment above ≈21–22 %; > 25 % kept as the fire-emergency trigger*) | EA-39 (OSHA band, precedent), EA-01 | SPECULATIVE |
| C3-A4 | **SHOULD** keep a CO2 monitor in every sleeping zone and at floor level in any room with dry ice, CO2 bottles or fermentation | EA-40, EA-03 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L218 | applies: Crisis 3; Prep 4; Prep 7 | skip: 0 -->
<a id="src-ea-radon"></a>

##### Prep 4 / Crisis 3 §3.R — Radon and outside contamination in sealed ground habitats [T/S]

###### Evidence

- **EA-59** Darby 2005 (13 European case-control studies, 7,148 cases): risk "increase of 16% (5% to 31%) per 100 Bq/m3 increase in usual radon"; "The dose-response relation seemed to be linear with no threshold" — STRONG
- **EA-60** WHO radon fact sheet: "Radon is estimated to cause between 3% to 14% of all lung cancers in a country"; "smokers are estimated to be 25 times more at risk from radon than non-smokers"; levels "higher indoors and in areas with minimal ventilation, with highest levels found in places like mines, caves"; mitigation includes "sealing floors and walls"; "Passive systems of mitigation can reduce indoor radon levels by more than 50%." — STRONG
- **EA-61** US EPA: radon-222 half-life "3.8 days" — STRONG
- Worked arithmetic (steady state; entry rate fixed; removal = decay λ 0.0076/h + air change): a sealed habitat with near-zero air exchange reaches ~67× the radon of the same structure ventilated at 0.5 air changes/h; ~14× vs 0.1/h; ~2.3× vs 0.01/h → sealing a buried habitat without blocking soil-gas entry can turn a normal house level (~100 Bq/m³) into thousands — STRONG (physics) / applies only to below-ground or soil-contact habitats
- Outside contamination (smoke, ash, chemical or radioactive fallout) entering via leaks or air intakes: covered by Crisis 2 §2.3 (existing) and Case G leak card in breach file; no new outcome data obtained here — SPECULATIVE

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| P4-R1 | **MUST** measure radon in any soil-contact habitat before sealing (≥ 3 months passive, or short-term then long-term) and again after sealing | EA-60, arithmetic | STRONG |
| P4-R2 | **MUST** seal soil-contact floors/walls with a gas membrane and provide sub-floor depressurisation/vent to outside before sealing the habitat | EA-60, EA-59 | STRONG |
| P4-R3 | **SHOULD** run continuous radon monitoring in sealed soil-contact habitats; target as low as achievable, investigate above 100 Bq/m³ — **MISSION TIEBREAK** (cautious end; linear no-threshold) | EA-59, EA-60 | SPECULATIVE |
| P4-R4 | **MUST** keep the habitat smoke-free (radon × smoking multiplies risk) | EA-60 | STRONG |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L241 | applies: Crisis 2; Crisis 22 | skip: 0 -->
<a id="src-ea-toxic-cases"></a>

##### Case studies (toxic / atmosphere)

| Event | What happened | Lesson | Source / label |
|---|---|---|---|
| ISS NH3 false alarm, Jan 2015 | Alarm from a relay error; crew masked, moved, closed hatches; re-entered masked and measured; half the cooling lost for a day | Drilled response works; the response itself has costs | EA-35, EA-36, EA-37 — PARTIAL |
| Nerpa, 2008 | Accidental Freon discharge; 20 dead | Agent in occupied space | EA-04 — PARTIAL |
| Nitrogen asphyxiation, US 1992–2002 | 85 incidents, 80 dead, ~10% of deaths were rescuers; wrong-gas connections | No warning; no unprotected rescue; gas-specific fittings | EA-39 — STRONG |
| Florida hurricanes 2004 | Generator CO; mostly overnight; no detectors | CO alarms; no combustion indoors | EA-42 — STRONG |
| McMicken, 2019 | Battery runaway gas accumulated; door opened; explosion | Vent path + entry procedure | EA-43 — PARTIAL |
| Apollo 13, 1970 | LM scrubber capacity ~100 h; improvised adapter | Mixed-format spare absorbent; CO2 is binding | EA-51 — PARTIAL |
| Biosphere 2, 1991–93 | O2 fell 21% → ~14% over 16 months | Slow sinks; monitor O2 trend | CE-07 / LG-03 (existing), EA-33 — PARTIAL |
<!-- /src -->
