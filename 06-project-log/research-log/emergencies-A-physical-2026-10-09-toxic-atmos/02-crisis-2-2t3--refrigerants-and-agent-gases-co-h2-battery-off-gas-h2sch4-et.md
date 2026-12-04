# Crisis 2 §2.T3 — Refrigerants and agent gases, CO, H2, battery off-gas, H2S/CH4 [E/T]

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

