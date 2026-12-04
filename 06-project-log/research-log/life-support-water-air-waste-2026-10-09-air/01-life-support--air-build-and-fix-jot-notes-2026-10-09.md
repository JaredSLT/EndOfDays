# Life support — AIR: build and fix jot notes (2026-10-09)

*Jot notes. Task t20u, air track. Index and shared sections: [`life-support-water-air-waste-2026-10-09.md`](../life-support-water-air-waste-2026-10-09.md). Companions: [`-water`](../life-support-water-air-waste-2026-10-09-water.md), [`-waste`](../life-support-water-air-waste-2026-10-09-waste.md). Same labels and precedent rule as the water file. Units: kPa first; mmHg and ppm (at 101.3 kPa) in brackets; 1 mmHg = 0.133 kPa; 0.1 kPa ≈ 1,000 ppm at sea-level pressure. Section blocks copied verbatim into the chapters named in each src marker on 2026-10-09 (user decision [P0-31](../../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a–k.*

*Existing rules linked, not repeated: Prep 7 (Bio2 O2 21%→14% in 16 months, CE-07/LG-03; MUST single-failure tolerance; ≥ 2 CO2 removal methods; 1-year consumable bridge; plants = supplement only); Crisis 3 (life-support casualty procedures); Crisis 2 (fire).*

## Placement summary

- Prep 7 §7.A — O2 and CO2 rates and safe ranges, incl. the CO2-cognition evidence and its critiques [E/T] (new section)
- Prep 7 §7.B — O2 supply options compared (electrolysis, chlorate/perchlorate candles, stored O2, photosynthesis) [T/S] (new section)
- Prep 7 §7.C — CO2 removal options compared (LiOH, lime, amine, zeolite, biological) [T/S] (new section)
- Prep 7 §7.D — Closing the O2 loop: Sabatier / Bosch arithmetic [S] (new section)
- Prep 7 §7.E — Trace contaminants and off-gassing [T/S] (new section)
- Prep 7 §7.F — Fire and oxygen-generator hazards [E/T] (new section; Crisis 2 cross-ref)
- Prep 7 §7.G — Pressure and leaks [T] (new section; LG-09 cross-ref)
- Prep 7 §7.H — Air BUILD checklist [T] (new section; Prep 28 line)
- Crisis 3 — Air OPERATE and FIX: monitoring, intervals, fault trees, degraded modes, rebuild [E/T/S] (new subsection)
- Crisis 2 §2.1 — Oxygen-generator fire line + "you can't open a window" smoke line [E]
- Crisis 29 — CO2 scrubbing and O2 generation in power-shed tiers [T]

## Section jot notes

<!-- src: life-support-water-air-waste-2026-10-09-air.md L26 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-ranges"></a>

##### Prep 7 §7.A — O2 and CO2 rates and safe ranges [E/T]

###### Evidence — rates

- **LW-01** BVAD Rev2 2022 Table 3-31 (per crew member per day): CO2 out 1.085 kg; O2 in 0.895 kg — PARTIAL
- **LW-01** BVAD Table 4-1: O2 consumed 0.61 / 0.90 / 1.08 kg/CM-d (5th percentile 50 kg / reference 82 kg / 95th percentile 100 kg crew, long-duration exercise profile) → size for the big, active end — PARTIAL
- **LA-09** James et al. 2011 (ISS CO2 analysis): "Humans generate CO2 at a rate of 0.9-1.2 kg per day" — PARTIAL

###### Evidence — O2 ranges

- **LW-01** BVAD Table 4-1 (precedent): p[O2] crew nominal 20.7 / 21.2 / 50.6 kPa; measurable impairment until acclimatised 17.2–18.6 kPa; allowable 15.2–17.2 kPa — PRECEDENT
- **LW-01** BVAD: oxygen "from 17 kPa (2.48 psia) partial pressure to 34% by volume"; "experts at NASA feel that very high oxygen concentration should be avoided due to the threat of fire" — PRECEDENT
- **LA-08** Bloomfield et al. 2026 (meta-analysis, 137 records): "cognition was impaired by hypoxia (Hedges' g: -0.48, 95 % confidence interval [CI]: -0.62 to -0.33) and was worse under normobaric than hypobaric conditions" → a sealed habitat at normal pressure with falling O2 is the worse case — STRONG (meta-analysis; acute exposures)
- **CE-07 / LG-03** (existing) Biosphere 2 O2 fell from 21% to ~14% over 16 months (Prep 7) → slow O2 loss is invisible to the crew until symptoms — PARTIAL

###### Evidence — CO2 ranges and cognition

- **LA-01** Law et al. 2014 (ISS, logistic regression on crew reports): "For each 1-mm Hg increase in CO(2), the odds of a crew member reporting a headache doubled. To keep the risk of headache below 1%, average 7-day CO(2) would need to be maintained below 2.5 mm Hg (current ISS range: 1 to 9 mm Hg)." — PARTIAL (observational, self-report)
- **LA-10** Cole, Wear, Young, Cobel 2017 (ISS abstract): "For each 1-mm Hg increase in CO2, the odds of a crew member reporting congestion doubled. The average 7-day CO2 would need to be maintained below 1.5 mmHg to keep the risk of congestion below 1%." — PARTIAL (abstract only)
- **LW-01** BVAD (ISS precedent): "ISS has recently adopted a lower maximum value for CO2 of ≤ 0.40" kPa; "between 0.307 – 0.360 kPa CO2, fatigue and full headedness will occur"; "between 0.360 – 0.400 kPa CO2, self-reports of performance decrements, missed procedure steps, and prolonged procedures have been recorded"; flight rules: "If ppCO2 levels reach or exceed 1.01 kPa, measures must be taken to lower the ppCO2" — PRECEDENT / PARTIAL
- **LA-09** James 2011: "anecdotal association of crew symptoms with CO2 values just above 4 mmHg" — PARTIAL
- **LA-02** Satish et al. 2012 (chamber, n=22, 2.5 h): "at 1,000 ppm CO2, moderate and statistically significant decrements occurred in six of nine scales of decision-making performance"; authors: "Confirmation of these findings is needed." — PARTIAL (small, single test battery)
- **LA-03** Allen et al. 2016 (chamber, n=24): "cognitive scores were 61% higher on the Green building day and 101% higher on the two Green+ building days"; "VOCs and CO2 were independently associated with cognitive scores." — PARTIAL
- **LA-04** Zhang, Wargocki et al. 2017 (chamber, n=25, 255 min): "No statistically significant effects on perceived air quality, acute health symptoms, or cognitive performance were seen during exposures when CO2 was added."; bioeffluents with CO2 at 3000 ppm did reduce performance → it is the stale-air mix (VOCs + bioeffluents), not CO2 alone — PARTIAL
- **LA-05** Scully et al. 2019 (NASA JSC, double-blind, n=22, 600–5000 ppm): "There were no clear dose-response patterns for performance on either SMS or Cognition." — PARTIAL
- **LA-07** Rodeheffer et al. 2018 (submariners, n=36): submarines "routinely operate with higher levels of ambient carbon dioxide (CO2) (i.e., 2000 - 5000 ppm)"; "There were no significant differences for any of the nine SMS measures of decision making between the CO2 exposure conditions." (600 / 2,500 / 15,000 ppm) — PARTIAL
- **LA-06** Du et al. 2020 (critical review, 37 studies): "pure CO2 at a concentration common in indoor environments was only found to affect high-level decision-making measured by the Strategic Management Simulation battery in non-specialized populations" — PARTIAL–STRONG (review)
- Reading (SPECULATIVE synthesis): acute cognition effects of CO2 alone at 1,000–2,500 ppm are not replicated; headache/congestion in long ISS exposure (LA-01, LA-10) ARE dose-linked at ~0.2–0.33 kPa (1.5–2.5 mmHg ≈ 2,000–3,300 ppm). Stale air (VOCs, bioeffluents) matters as much as CO2 → ventilation + trace-contaminant control, not CO2 scrubbing alone.

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST hold 7-day mean CO2 ≤ 0.2 kPa (1.5 mmHg, ~2,000 ppm) in living/sleeping areas (congestion < 1% line); ≤ 0.33 kPa (2.5 mmHg) is the hard 7-day ceiling (headache < 1% line) | LA-01, LA-10 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST act (all scrubbers on, reduce activity, add LiOH) at any reading ≥ 0.53 kPa (4 mmHg); ≥ 1.01 kPa = emergency (ISS rule) | LA-09, LW-01 | PRECEDENT / PARTIAL |
| 3 | MUST hold pO2 ≥ 19.5 kPa nominal at sea-level pressure and alarm at ≤ 18.6 kPa (BVAD impairment band 17.2–18.6); never plan on acclimatisation | LW-01, LA-08 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 4 | MUST NOT enrich O2 above ~21–22% by volume at normal pressure (fire); upper alarm 23% | LW-01, LA-14 | MISSION TIEBREAK — SPECULATIVE (no outcome source read for an exact %) |
| 5 | SHOULD treat VOC/bioeffluent control as equal to CO2 control for cognition | LA-03, LA-04, LA-06 | PARTIAL |
| 6 | MUST size O2 and CO2 hardware for 1.08 kg O2 and 1.31 kg CO2 per person per day (95th percentile, BVAD 4-1 high), not the mean | LW-01 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L70 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-o2"></a>

##### Prep 7 §7.B — O2 supply options [T/S]

