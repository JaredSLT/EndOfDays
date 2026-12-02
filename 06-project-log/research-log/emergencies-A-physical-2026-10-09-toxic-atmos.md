# Emergencies track A — TOXIC RELEASE, ATMOSPHERE FAILURE, RADON / CONTAMINATION (2026-10-09)

*Jot notes. Part of track A. Index, reading key, hazard table, bibliography, placement: [`emergencies-A-physical-2026-10-09.md`](emergencies-A-physical-2026-10-09.md). Existing material linked, not repeated: Crisis 3 CO2-rising and O2-falling fault trees (thresholds CO2 0.53 kPa action / 1.01 kPa emergency; O2 < 19.5 / 18.6 / 17.2 kPa), waste-hazard tree, battery gas FT-3 (Crisis 2, LP-10), O2-candle rules (LA-16/18/20), LX-08/LX-09 confined-space and inert-gas deaths. This file adds: the generic toxic-release protocol, ammonia, refrigerant/agent gases, CO, H2, chemical mixing, decontamination, how fast each atmosphere failure becomes dangerous, and radon in sealed ground habitats.*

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

##### Crisis 2 §2.T3 — Refrigerants and agent gases, CO, H2, battery off-gas, H2S/CH4 [E/T]

###### Evidence — refrigerants / halocarbon agents

- **EA-04** Nerpa 2008: 20 deaths from "poisoning from Freon gas" after accidental discharge of the fire-suppression system — PARTIAL
- **EA-06**: halon rejected for ISS because of "conversion into toxic gasses that occur when halon interacts with high temperatures" — STRONG (programme decision)
- **LP-10** (existing): fluorine-containing battery and agent chemistry gives HF in fire — PARTIAL
- GAP: no refrigerant-specific exposure or leak-outcome source obtained (CDC/NIOSH and NCBI Bookshelf HFC-134a pages blocked to the fetch tools) — treat refrigerant leaks as an asphyxiant that pools low plus HF source if heated — SPECULATIVE

###### Evidence — carbon monoxide

- **EA-41** Raub 2000: "The early symptoms (headache, dizziness, weakness, nausea, confusion, disorientation, and visual disturbances) also have to be emphasized, especially if they recur with a regular periodicity or in the same environment."; "The symptoms, signs, and prognosis of acute CO poisoning correlate poorly with the level of carboxyhemoglobin (COHb)"; "development of delayed neuropsychiatric impairment within 2-28 days after poisoning" — STRONG (review of large literature)
- **EA-42** CDC MMWR 2005 (Florida hurricanes 2004; WebFetch extract): generators "implicated in 47 (96.0%) nonfatal incidents"; "The majority of nonfatal poisonings occurred overnight"; "The exhaust produced by the typical 5.5 kW generator contains as much CO as that of six idling automobiles"; "No mention was made of a home CO detector in any of the medical records." — STRONG (repeated disaster pattern)
- **EA-08** Saffire VI: "For carbon monoxide, the 1-hour SMAC is 425 ppm, and the 24-hour SMAC is 100 ppm" — PRECEDENT
- Sealed-habitat sources: any combustion inside (generator, stove, heater, fire, smouldering), catalytic or furnace faults, battery off-gas (EA-43 lists CO) — PARTIAL

###### Evidence — hydrogen

- **EA-44** NASA NSS 1740.16: flammability in air at 101.3 kPa (14.7 psia) and ambient "4.1 percent (LFL) to 74.8 percent (UFL)"; minimum ignition energy "0.017 mJ"; "Hydrogen gas is colorless, odorless, and not detectable" by human senses; "A hydrogen-air-oxygen flame is colorless." — STRONG (standard drawing on long test record)
- Sources in a habitat: lead-acid charging, electrolysers (O2 generation), Li-ion runaway (EA-43), some waste processes — PARTIAL
- H2 rises and collects at ceilings and in roof pockets → detectors high — STRONG (physics; EA-44 "positively buoyant")

###### Evidence — battery off-gas and runaway rooms

- **EA-43** DNV GL McMicken 2020: "Contributing Factor #4: Flammable off-gases concentrated without a means to ventilate"; "Contributing Factor #5: Emergency response plan did not have an extinguishing, ventilation, and entry procedure"; "Approximately three hours after thermal runaway began, the BESS door was opened by firefighters, agitating the remaining flammable gases, and allowing the gases to make contact with a heat source or spark." — PARTIAL (one event; detailed investigation)
- **LP-10** (existing): HF 20–200 mg/Wh — PARTIAL

###### Evidence — H2S / CH4 from waste

- Existing Crisis 3 waste-hazard tree covers mechanisms. No new source obtained in this track for H2S exposure timelines → GAP. Physics: H2S is heavier than air (pools low, sumps, tanks); CH4 lighter (rises) — STRONG (gas densities)
- **EA-39 / LX-08**: tanks and pits are confined spaces; rescuers die — STRONG

###### Action cards (short)

- **CO alarm** [E]: everyone leave the zone to fresh-air zone; shut down every combustion appliance in it; anyone with headache/nausea/confusion → O2 by mask, rest, record; [T] find source with handheld meter; re-entry < 25 ppm (tiebreak below). Recheck everyone for confusion/memory problems over 4 weeks (EA-41 2–28 d) [S]
- **H2 alarm** [E]: no switches on or off in the zone (spark), leave, close door; [T] cut the source upstream from outside (charger, electrolyser); ventilate the zone to a non-occupied vent path or let the H2 removal device run; do not enter until < 10% of LFL (0.4% H2) — tiebreak
- **Battery room gas / runaway** [E]: leave and close; [T] do NOT open the door while it is hot or gassy; cool from outside if designed; vent through a dedicated vent to outside; entry only by written procedure after gas measured via port (EA-43)
- **Refrigerant leak** [E]: leave low areas; close; [T] isolate the circuit; ventilate low; measure O2 at floor level before entry
- **H2S / waste gas** [E]: leave; never enter tank/pit; [T] measure through port; supplied air only

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C2-T10 | **MUST** fit CO alarms in every sleeping room and every room with combustion or batteries; overnight is the danger period (*P0-32h 2026-10-09: merged with B6-1 into one CO-alarm rule (Crisis 2 key rules)*) | EA-42, EA-41 | STRONG |
| C2-T11 | **MUST NOT** run any combustion engine or heater inside or near intakes of a sealed habitat unless exhaust is ducted outside and CO is monitored at the intake and the room | EA-42 | STRONG |
| C2-T12 | **MUST** follow up anyone with CO symptoms for delayed brain effects for 4 weeks | EA-41 | STRONG |
| C2-T13 | **MUST** give battery rooms and H2 sources a dedicated vent path to outside, gas sensing with a remote readout and sampling port, and an entry procedure written before first use; do not open a gassy battery room | EA-43, EA-44 | PARTIAL |
| C2-T14 | **MUST** mount H2/CH4 detectors high and refrigerant/H2S/CO2 detectors low | EA-44 + gas density | STRONG |
| C2-T15 | **SHOULD** set unmasked re-entry at CO < 25 ppm and flammable gas < 10% of LFL — **MISSION TIEBREAK** (cautious end; SMAC 24 h = 100 ppm is precedent) | EA-08 precedent | SPECULATIVE |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L140 | applies: Crisis 2; Crisis 5; Prep 35 | skip: 0 -->
<a id="src-ea-toxic-chem"></a>

##### Crisis 2 §2.T4 / Crisis 5 — Chemical spills, mixing, decontamination [E/T]

###### Evidence

- **EA-45** Mrvos 1993 (216 home exposures to chlorine/chloramine from mixed cleaners): "200 had resolution of symptoms within 6 hours"; "145 patients were treated at home"; "Only one patient in the study group required admission" → mixing accidents are common and usually mild with fresh air; the sealed habitat removes the fresh air — PARTIAL
- **EA-46** Chilcott 2019 (volunteer decontamination trial): "In compliant individuals, dry decontamination was effective (decontamination efficiency approximately 99%), but noncompliance (tentatively attributed to suboptimal communication) resulted in significantly reduced efficacy (decontamination efficiency approximately 70%)"; "The most effective process was a triple combination of dry, ladder pipe system, and technical decontamination"; "Any form of absorbent material will suffice for dry decontamination" — STRONG (controlled trial)
- **EA-46**: "a delay of 10 to 20 minutes to establish ladder pipe system decontamination is not unrealistic, and during this time, the window of opportunity to effectively remove toxic chemicals from hair and skin may ... be missed." (page header between) — STRONG

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C5-T1 | **MUST** decontaminate exposed people at once by disrobe (cut clothes off, bag) + dry blotting with any absorbent, then wash when water is ready; give clear, demonstrated instructions | EA-46 | STRONG |
| C2-T16 | **MUST** store oxidisers (bleach, peroxide), acids and ammonia-based products apart, single-chemical cleaning only, labelled | EA-45 | PARTIAL |
| C2-T17 | **SHOULD** run a scrub path (activated carbon + particle filter + fan) on any zone after a spill before unmasking | EA-06, EA-09 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L160 | applies: Crisis 3; Prep 7 | skip: 0 -->
<a id="src-ea-atmos-timing"></a>

##### Crisis 3 §3.A — Atmosphere failures: how fast O2 low, O2 high and CO2 become dangerous [E/T]

###### Evidence — CO2

- **EA-03** EPA 2000: > 17% CO2 → unconsciousness and death "within 1 minute"; 10–15% → "within several minutes"; 7–10% → "a few minutes to an hour" — STRONG
- **EA-40** Permentier 2017: "Concentrations of more than 10% carbon dioxide may cause convulsions, coma, and death"; "CO2 levels of more than 30% act rapidly leading to loss of consciousness in seconds. This would explain why victims of accidental intoxications often do not act to resolve the situation"; "a safe CO2 exposure level cannot be characterized by a single value" — PARTIAL (review)
- **EA-51** Apollo 13 Review Board: the LM LiOH "would have become ineffective due to saturation at about 100 hours"; "Mission rules set maximum allowable carbon dioxide partial pressure at 7.5mm Hg"; after the improvised adapter CO2 "dropped rapidly from 7.5mm Hg to 0.lmm Hg" (source OCR) and "remained below 2mm Hg" → improvised scrubber adapters work when canisters exist; keep spare absorbent in mixed formats — PARTIAL
- **EA-08**: NASA limits "the 1-hour average CO2 partial pressure to no more than 3 mm Hg" (~0.4%) — PRECEDENT

###### Evidence — O2 low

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
