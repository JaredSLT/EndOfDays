# Emergencies track A — TOXIC RELEASE, ATMOSPHERE FAILURE, RADON / CONTAMINATION (2026-10-09)

*Jot notes. Part of track A. Index, reading key, hazard table, bibliography, placement: [`emergencies-A-physical-2026-10-09.md`](../emergencies-A-physical-2026-10-09.md). Existing material linked, not repeated: Crisis 3 CO2-rising and O2-falling fault trees (thresholds CO2 0.53 kPa action / 1.01 kPa emergency; O2 < 19.5 / 18.6 / 17.2 kPa), waste-hazard tree, battery gas FT-3 (Crisis 2, LP-10), O2-candle rules (LA-16/18/20), LX-08/LX-09 confined-space and inert-gas deaths. This file adds: the generic toxic-release protocol, ammonia, refrigerant/agent gases, CO, H2, chemical mixing, decontamination, how fast each atmosphere failure becomes dangerous, and radon in sealed ground habitats.*

---

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L10 | applies: Crisis 2; Crisis 3 | skip: 0 -->
<a id="src-ea-toxic-generic"></a>

##### Crisis 2 §2.T1 — Generic toxic-release protocol (any gas, liquid or dust) [E/T]

###### Evidence

- **EA-06**: "A toxic atmosphere is defined as anything that is not clean. Therefore, a water spill, foreign object debris, or escaped gas all fall under the definition of a toxic release, or a toxic atmosphere emergency." — STRONG (operational doctrine)
- **EA-06**: releases graded Hazardous Level 0–4; "The general rule of thumb when it comes to containment of a substance onboard ISS is “Hazardous Level + 1”. For example, water which is not a toxic substance only requires one level of containment, whereas if LiOH dust were to get loose, being a Hazardous Level of 2, it requires three levels of containment." — STRONG
- **EA-06**: "intermodular fans are deactivated to prevent the contaminant from spreading to other modules." — STRONG
- **EA-06**: crew "inform other crewmembers of the incident and ask that they remain away from the affected area. The crew nearby will don proper personal protective equipment for the substance(s) involved and attempt to contain it"; "If the release is uncontainable or becomes worse, then the crew raises their response to the next level, which will result in isolating the module" — STRONG
- **EA-06**: "crews are trained to assume that any unexpected Toxic Atmosphere alarm ... is due to ammonia breaching into the cabin atmosphere." → unexplained alarm = worst credible gas — STRONG
- **EA-39** CSB 2003: "Approximately 10 percent of fatalities from the CSB data were due to attempts to rescue injured persons in confined spaces." — STRONG (85 incidents)
- **EA-40** Permentier 2017 (review): confined-space deaths in the USA ~90/year and "the number of killed rescuers has risen to two thirds of those deaths" — PARTIAL (review citing OSHA estimate)
- **LX-08 / LX-09** (existing) — same lesson

###### Action card — TOXIC / UNKNOWN SMELL / GAS ALARM

| Time | Action | Tag |
|---|---|---|
| 0–60 s | Shout TOXIC plus the place; alarm. If you caused a known small spill (Level 0–1) say so at once — otherwise everyone treats it as the worst gas | [E] |
| 0–60 s | Mask on (bunk/zone set); leave the zone upwind/upstream of ventilation; close the door behind you | [E] |
| 0–60 s | Stop fans and dampers that link the zone to others (auto where possible) | [E/T] |
| 1–10 min | Gather on the clean side; Count; first-aid for exposed people (remove from area, O2 if breathless, disrobe + dry decon if liquid on skin) | [E/T] |
| 1–10 min | Identify source from the alarm, system indications, smell reports; pick the right PPE and detector | [T] |
| 10–60 min | Pair in PPE with standby: contain (stop the source: valve, cap, bag) to Hazard Level + 1 layers; absorb liquids; bag waste | [T] |
| 10–60 min | Measure the zone: target gas + O2 + CO2 + CO | [T] |
| > 1 h | Scrub the zone (filters/adsorbent/fans in the closed zone); re-measure; re-entry rules below | [T/S] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C2-T1 | **MUST** treat any unexplained toxic alarm or smell as the worst credible gas for that zone until measured | EA-06 | STRONG |
| C2-T2 | **MUST** contain any released substance in (hazard level + 1) layers; rank habitat substances in a posted list | EA-06 | STRONG |
| C2-T3 | **MUST** stop air movement between zones on a toxic alarm | EA-06 | STRONG |
| C2-T4 | **MUST NOT** enter a zone with unknown or toxic atmosphere to rescue without supplied-air breathing set and a standby outside; no-unprotected-rescue drilled for [E] | EA-39, EA-40, LX-08 | STRONG |
| C2-T5 | **MUST** keep a detector for each gas the habitat stores or makes (NH3 if used, refrigerant, CO, H2, H2S, CH4, O2, CO2) at its point of risk, plus a handheld multi-gas kit for re-entry | EA-06 (handheld analyzers), EA-42 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L50 | applies: Crisis 2; Prep 6; Prep 7 | skip: 0 -->
<a id="src-ea-toxic-nh3"></a>

##### Crisis 2 §2.T2 — Ammonia (cooling / refrigeration loops, waste) [E/T]

###### Evidence

- **EA-06**: "NH3 leaks top the list of deadly toxic spills that can occur onboard ISS."; a leak in the interface heat exchanger "could infiltrate the internal loops, over-pressurize them, and leak into the ISS cabin." → any heat exchanger between an NH3 loop and an inside water loop is a path into the habitat — STRONG
- **EA-06** memorised response: "don protective masks, evacuate from the USOS to the Russian Segment, and close the hatches to isolate the USOS. If they initially donned PBAs, they then switch to respirator masks equipped with cartridges to filter out NH3." — STRONG
- **EA-06**: mask-purging technique when swapping masks in a possibly contaminated room ("breathing in clean air through the inhalation filters, exhaling into the respirator hood, then sliding their hands over their head to push the air out of the hood") — PARTIAL
- **EA-06** (summary list): "The means to remove NH3 from the cabin atmosphere does not exist" on ISS at time of writing — STRONG (therefore prevention + isolation, not cleanup, is the plan)
- **EA-35** NASA 14 Jan 2015: crew "were directed to don protective masks and move into the Russian segment, closing hatches behind them"; cause "suspected to have been caused by a transient error message in one of the station’s computer relay systems"; crew re-entered "wearing the same protective masks they donned earlier today and will conduct measurements of the atmosphere" — PARTIAL (single real event; response matched the drilled doctrine)
- **EA-36** ISS Daily Summary: "It was determined that the event was triggered by an erroneous indication from the Node 2-2 Multiplexer/Demultiplexer (MDM)."; "Flight Control Teams are working towards recovering Loop B and activating equipment that was powered down as a result of the initial response." — PARTIAL
- **EA-37** ESA Outpost 42: "Yesterday the ammonia loop B was shut down meaning half the cooling performance of the Space Station was no longer available."; "this is a reminder to us all of the importance of training for emergencies over and over again" → the protective response itself causes a cooling (thermal) casualty; plan for it — PARTIAL
- **EA-38** US EPA AEGL ammonia (ppm; precedent values; AEGL-1 discomfort / AEGL-2 serious or lasting effects or impaired escape / AEGL-3 life-threatening):

| | 10 min | 30 min | 60 min | 4 h | 8 h |
|---|---|---|---|---|---|
| AEGL-1 | 30 | 30 | 30 | 30 | 30 |
| AEGL-2 | 220 | 220 | 160 | 110 | 110 |
| AEGL-3 | 2,700 | 1,600 | 1,100 | 550 | 390 |

  — PRECEDENT (agency limits; levels definitions from EPA AEGL program, not quoted here)
- Worked arithmetic: 1 kg (2.2 lb) of NH3 = ~1.42 m³ gas at 20 °C → evenly mixed into 1,000 m³ (35,300 ft³) = ~1,400 ppm (above the 60-min AEGL-3); into 100 m³ = ~14,000 ppm → a domestic-scale refrigeration charge leaking into a small sealed zone is lethal — STRONG (stoichiometry × precedent table)

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C2-T6 | **MUST** memorise the NH3 response: mask → leave the zone → close it → switch to NH3-cartridge mask with purge technique → measure before unmasking | EA-06, EA-35 | STRONG |
| C2-T7 | **MUST** keep NH3 loops outside the sealed envelope, or prefer a non-toxic coolant; where an NH3 loop meets an inside loop, fit pressure relief on the inside loop that vents outside | EA-06; arithmetic | PARTIAL |
| C2-T8 | **MUST** re-enter after a toxic alarm only masked, measuring, even if the alarm is thought false | EA-35, EA-36, EA-06 | STRONG (doctrine) |
| C2-T9 | **SHOULD** pre-plan the cooling loss that follows isolating a coolant loop (loads to shed) | EA-37 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L85 | applies: Crisis 2; Prep 6; Prep 7 | skip: 0 -->
<a id="src-ea-toxic-gases"></a>

