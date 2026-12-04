# From [`emergencies-A-physical-2026-10-09-toxic-atmos.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-toxic-atmos.md) (3)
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

###### Worked arithmetic — sealed zone, NO scrubbing, NO O2 added (hours below were computed from the mean rates, CO2 1.085 kg/day and O2 0.895 kg/day; not the procedure clock and not the cautious end)

| Free volume per person | CO2 0.5% | CO2 1% | CO2 3% | CO2 5% | O2 → 19.5% | O2 → 17% | O2 → 15% |
|---|---|---|---|---|---|---|---|
| 10 m³ (350 ft³) | 1.9 h | 3.9 h | 12 h | 20 h | 5.3 h | 14 h | 21 h |
| 50 m³ (1,770 ft³) | 9.4 h | 19.5 h | 60 h | 101 h | 27 h | 71 h | 107 h |
| 100 m³ (3,530 ft³) | 19 h | 39 h | 120 h | 202 h | 54 h | 143 h | 214 h |

- Reading: CO2 reaches every harm band well before O2 does → in a power or scrubber failure, CO2 removal is the first thing to restore; O2 bottles alone do not save a sealed refuge — STRONG (stoichiometry; inputs PARTIAL)
- Do not halve these times. The mean rates are not the procedure clock and are not the cautious end. Size and crisis clocks use about 1.31 kg CO2 and 1.08 kg O2 per person-day. The hour columns are not recomputed.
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
| C3-A3 | **MUST** hold oxygen at nominal at least 19.5 kPa, alarm at 18.6 kPa or below, and not enrich above about 21–22 percent, upper alarm 23 percent, only when total pressure is about 101 kPa. If total pressure is not about 101 kPa, percent must not be used. Do not use 23.5 percent as the band. Treat O2 above 25 percent as a fire emergency (no ignition sources, stop the O2 source, dilute) | EA-39 (OSHA band, precedent), EA-01 | SPECULATIVE |
| C3-A4 | **SHOULD** keep a CO2 monitor in every sleeping zone and at floor level in any room with dry ice, CO2 bottles or fermentation | EA-40, EA-03 | PARTIAL |
<!-- /src -->

