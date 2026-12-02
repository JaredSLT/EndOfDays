# Life support — AIR: build and fix jot notes (2026-10-09)

*Jot notes. Task t20u, air track. Index and shared sections: [`life-support-water-air-waste-2026-10-09.md`](life-support-water-air-waste-2026-10-09.md). Companions: [`-water`](life-support-water-air-waste-2026-10-09-water.md), [`-waste`](life-support-water-air-waste-2026-10-09-waste.md). Same labels and precedent rule as the water file. Units: kPa first; mmHg and ppm (at 101.3 kPa) in brackets; 1 mmHg = 0.133 kPa; 0.1 kPa ≈ 1,000 ppm at sea-level pressure. Section blocks copied verbatim into the chapters named in each src marker on 2026-10-09 (user decision [P0-31](../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a–k.*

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

###### Evidence

- **LA-23** Jones 2016 (ISS OGA history 2009–14): Table 1 = 100 failure/maintenance events: H2 sensor 24, cell stack 11, ACTEX 5, TOC 4, other 56; "Half or more of the Oxygen Generation Assembly problems are due to design errors and common cause failures"; "Well-designed and tested mature systems typically have less than 10% of failures due to a common cause." → expect ~15–30 OGA events/year early in life — PARTIAL
- **LA-26** Takada et al. 2023 (AOGA status): upgrades = "redesign of the electrolysis cell stack, redesign of the hydrogen dome, replacement of the hydrogen sensors, redesign of the recirculation loop deionizing bed" → the weak parts of electrolysers = cell stack, H2 sensing, feed-water purity — PARTIAL
- **LA-25** Brown et al. 2026: H2 sensor tech demo — "One of the four sensors was declared failed after 3 months, and a second sensor failed in Jan 2025." → H2 sensing (explosion protection) is the recurring weak point — PARTIAL
- **LA-21** Johnson (Glasgow) 2009 on HMS Tireless: SCOGs were in use because "the primary oxygen supply relied on low pressure electrolysers that were liable to trip if ice formed in the hydrogen discharge piping"; mixture "smolders at about 600 °C" → when electrolysis is unreliable, the hazardous backup is used routinely — PARTIAL
- **LA-16** NASA History 2022 (Mir fire 1997): "Each canister provided enough oxygen to support one crew member per day. Although used without incident more than 2,500 times aboard Mir, on this day the canister burst into flames."; cause: "the most likely culprit as latex working glove material inadvertently introduced into the canister" — PARTIAL
- **LA-16** NASA History 2022: ISS now has "dissimilar redundancies that include three improved Elektron units in the Russian segment and the Oxygen Generation System" plus SFOG — PRECEDENT
- **LA-20** UK MoD 2008 (HMS Tireless Board of Inquiry summary): "the most likely cause as significant internal contamination of the SCOG canister with oil, possibly exacerbated by cracking within the canister"; after the deaths "the Department restricted the use of SCOGs in all submarines to emergency use only"; "35 recommendations" — PARTIAL
- **LA-18** NESC Technical Bulletin 09-05 (NASA engineering assessment after Tireless): "Liquid organic (oil) contamination can cause excessive heating and an increased burn rate in SCOGs."; iron filings "act as an accelerant"; when iron is uneven the result is "locally enriched “hot spots” with faster burn rates"; "Systems that have an undersized venting mechanism could fail as a result of pressure runaway."; "The United States Navy uses an open containment system for their SCOGs and this system has been working successfully." — PARTIAL–STRONG (engineering test programme)
- **LA-19** NASA LLIS lesson 1143 (ISS SFOG; page is script-rendered, content seen only as a search-engine extract, NOT quote-verified): reports lot testing and screening of ISS units and a non-flammable containment system after Mir — PRECEDENT (unverified text)
- **LA-28** NASA 2026 (international life-support history): after Mir, Russia worked "to improve the safety of the candles and to develop a fire-resistant screen to help mitigate a fire in case another candle malfunctioned" — PARTIAL
- **LA-15** Haug, Myers, Tanzar 1967 (NASA Tech Brief, chlorate candle): sodium chlorate 86.5, iron 3.5, barium peroxide 4.0, glass 6.0 % by weight; "oxygen of 99+ % purity" — PARTIAL
- **LA-28** NASA 2026 (international life-support history): one Mir/ISS candle "contains nearly a liter of lithium perchlorate and, when burned, could provide enough oxygen for one crewmember for one day" — PARTIAL
- **LW-01** BVAD Table 4-91 (crop O2 production, g/m²·d at nominal): wheat 56.00, white potato 32.23, sweet potato 41.12, lettuce 7.78 — PARTIAL
- **LW-25** Wheeler 1996 (NASA BPC): 1200+ days, "540 kg of oxygen" from crops in a 20 m² chamber — PARTIAL
- Own arithmetic (SPECULATIVE): 0.895 kg O2/p/d ÷ 56 g/m²·d = ~16 m² wheat per person at BVAD nominal; potato ~28 m²; lettuce ~115 m². (Food file LF-02 cites 11 m² wheat at very high light.) Electrolysis: 2H2O → 2H2 + O2 = 1.007 kg water → 0.895 kg O2 + 0.112 kg H2 per person per day.

###### O2 options compared (synthesis)

| Option | Strength | Weakness | Sealed repair? |
|---|---|---|---|
| Water electrolysis (OGA/Elektron-type) | continuous, uses recycled water | power; H2 handling (explosion); feed-water purity; cell stacks and H2 sensors fail (LA-23, LA-25) | PARTIAL — spares; stack rebuild [S] |
| Chlorate / perchlorate candles | no power; 99+% O2; long storage | fire/explosion if contaminated (oil, latex) or poorly mixed; heat ~600 °C; must vent (LA-18, LA-20) | NO — store only; chemistry possible but dangerous |
| Stored compressed / liquid O2 | instant, simple | finite; pressure-vessel and fire hazard; LOX boil-off | valves/regulators only |
| Photosynthesis (crops, algae) | renewable, also food, also CO2 sink | 16–28 m²/person + light power; slow to recover from crop loss; O2 drift (Bio2) | YES — seeds, but weeks–months |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST have ≥ 3 dissimilar O2 sources: (1) electrolysis N+1, (2) stored O2 or candles for ≥ 90 days at full crew (E90 repair window, cautious end; *revised P0-31f 2026-10-09, prior: ≥ 30 days*), (3) crops sized as supplement (Prep 7) | LA-16, LA-23, Prep 7 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST store candles sealed, away from oils/greases/latex; inspect for cracks; burn only in a vented, non-flammable, open-type holder; never in sleeping areas; never two at once in one holder | LA-16, LA-18, LA-20 | PARTIAL |
| 3 | MUST lot-test candles (burn a sample from each batch on receipt and yearly) | LA-19, LA-18 | PRECEDENT / PARTIAL |
| 4 | MUST treat candles as EMERGENCY ONLY; if the routine O2 source keeps tripping, fix it rather than routinely burn candles | LA-20, LA-21 | PARTIAL |
| 5 | MUST have ≥ 2 independent H2 detectors on any electrolyser, with spares; vent H2 outside or to a reactor, never to cabin | LA-23, LA-25 | PARTIAL |
| 6 | SHOULD feed electrolysers with deionised water polished by its own bed; trend conductivity | LA-23, LA-26 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L114 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-co2"></a>

##### Prep 7 §7.C — CO2 removal options [T/S]

###### Evidence

- **LA-09** James 2011 (ISS ops analysis): "CDRA failures are not uncommon"; "Each CDRA requires approximately 900W of electrical power and 200-1000W of heat load rejection"; desiccant/adsorbent bed life "averages less than 2 years of nominal operations" from "internal Zeolite Dust accumulation leading to eventual flow occlusion" — PARTIAL
- **LA-22** Jones 2014: "The ISS failure rate has been approximately constant over time. The ISS CDRA reliability has been slightly decreasing." → no reliability growth without an active fix programme — PARTIAL
- **LA-25** Brown 2026: TAS (amine) failures "drove the replacement of components (Desiccant Wheel, System Controller, Bulk Water Save Valve)"; FBCO2 "due to an error in the transference of design data, the spare pump did not contain an internal valve"; CDRAs kept "to retain redundancy and enable short periods of high crew loading" — PARTIAL
- **LA-27** LeBlanc 1970 (NASA, Apollo 13 LiOH canister breakthrough test): ground test of the improvised CM-canister fit used on Apollo 13 → improvisation needs a breakthrough test (document OCR is garbled; title-level citation only) — PARTIAL
- **LA-07** Rodeheffer 2018: submarines run 2000–5000 ppm (0.2–0.5 kPa) routinely → amine/scrubber fleets accept that level — PARTIAL
- Own arithmetic (SPECULATIVE, stoichiometry): LiOH 2LiOH + CO2 → Li2CO3 + H2O: 0.92 kg CO2 per kg LiOH theoretical → ≥ 1.2 kg LiOH per person per day at 1.085 kg CO2 (more in practice). Ca(OH)2 (slaked lime, soda-lime base): 1.68 kg per kg CO2 → ~1.8 kg/p/d; spent CaCO3 can be re-burned to lime in a kiln (~900 °C, [S]) — the only CO2 sorbent a sealed group could plausibly regenerate with simple heat.

###### CO2 options compared

| Option | Power | Consumables | Failure modes | Sealed repair? |
|---|---|---|---|---|
| LiOH canisters | none (fan only) | ~1.2+ kg/p/d, non-regenerable | channelling, breakthrough, caustic dust | NO (store) |
| Lime (Ca(OH)2 / soda lime) | fan; kiln for regen | ~1.8 kg/p/d; regenerable by heat | dust, moisture sensitivity, kiln CO2 must be vented/used | PARTIAL [S] |
| Amine (TAS / submarine scrubbers) | medium-high | amine degrades; water | wheels, valves, controllers (LA-25); amine vapours in air | spares |
| Zeolite molecular sieve (CDRA, FBCO2) | ~900 W + heat (LA-09) | beds life < 2 y (dust) | valves, heaters, dust occlusion, pumps; spares mismatch (LA-25) | spares |
| Plants / algae | light power | none | crop loss; O2/CO2 drift (Bio2) | YES (seeds) |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST have ≥ 2 regenerable CO2 removal units of different principle (Prep 7) + non-regenerable LiOH (or lime) for ≥ 90 days full crew (E90 repair window, cautious end; *revised P0-31f 2026-10-09, prior: ≥ 30 days*) | LA-09, LA-25, Prep 7 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST keep a lime-based fallback (stock of slaked lime + a way to re-burn it) for indefinite sealing | own arithmetic | SPECULATIVE |
| 3 | MUST verify every spare against the installed unit (fit + function test) at receipt | LA-25 | PARTIAL |
| 4 | MUST pre-build adapters for every scrubber cartridge type to every fan/duct, and test them | LA-27 | PARTIAL |
| 5 | SHOULD plan replacement sorbent beds every ≤ 2 years for zeolite units | LA-09 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L149 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-sabatier"></a>

##### Prep 7 §7.D — Closing the O2 loop: Sabatier / Bosch [S]

###### Evidence

- **LA-11** Barta et al. 2020 (NASA COSPAR presentation): Sabatier "Only about ~50% of the O2 from metabolic CO2 can be recovered based on this H2 limitation."; Bosch "Approaches 100% efficiency in recovery of O2 from CO2" but "Requires expendable catalyst as a consumable"; "Advanced technologies generally don’t trade … well for mission duration < 400-500 days" (two-column slide text) — PARTIAL
- **LW-02** ISS: Sabatier "not been in service since October 2017"; **LA-25**: re-flight project cancelled ("technical and programmatic issues") → CO2 reduction is the least mature link — PARTIAL
- Own arithmetic (SPECULATIVE): per person/day, electrolysis H2 0.112 kg; Sabatier needs 0.199 kg H2 to reduce all 1.085 kg CO2 → ~56% of CO2 reduced, returning ~0.50 kg water; vents ~0.2 kg CH4 (flammable; SMAC C1–C4 limit = 10% LEL, LA-13). Bosch needs ~0.099 kg H2 → all CO2 reduced but leaves ~0.30 kg solid carbon/p/d to remove.

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST NOT depend on CO2 reduction for survival; treat it as a water/O2 saver only | LA-11, LW-02, LA-25 | PARTIAL |
| 2 | MAY add Sabatier for missions ≥ 400–500 days if spares and an outside vent for CH4 exist | LA-11 | PARTIAL |
| 3 | MUST budget the loss: without reduction, ~1 kg water/p/d becomes O2 + lost H2 (see -water §8.A #3) | own arithmetic | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L169 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-tcc"></a>

##### Prep 7 §7.E — Trace contaminants and off-gassing [T/S]

###### Evidence

- **LA-12** Perry 2017 (NASA/TP, ISS assembly TCC history): "offgassing rates from more than 60% of materials used on board spacecraft tend to decay over time"; Unity methanol generation rate "decreased by approximately 90%" → new habitats are dirtiest at first; plan a bake-out / flush-out — PARTIAL
- **LA-25** Brown 2026: ISS charcoal filters "were removed when water data showed they had run to failure, at about 4.25 years run time"; "For conservatism, the ISS program accepted a 3-year operational life on the charcoal filters." → breakthrough first showed up in the WATER (condensate TOC) — PARTIAL
- **LW-19** Perry & Kayatin 2017 (siloxane fate): siloxanes from materials and personal-care products load the condensate → choose personal-care products without volatile siloxanes — PARTIAL
- **LA-13** Ryder 2022 (NASA SMAC Rev B, precedent, 1 h / 24 h / 7 d / 30 d / 180 d / 1000 d, ppm): ammonia 30 / 20 / 3 / 3 / 3 / 3; carbon monoxide 425 / 100 / 55 / 15 / 15 / 15; formaldehyde 0.8 / 0.5 / 0.1 / 0.1 / 0.1 / 0.1; hydrogen 4100 (all to 180 d); C1–C4 alkanes "10% LEL"; and "Carbon dioxide (CO2) SMACs have been deleted" (managed on performance/health risk) — PRECEDENT
- **LA-13** SMAC: alkane ceiling at 10% LEL because "Toxicity of these flammable gases occurs at much higher levels than the explosive hazard" — PRECEDENT
- **LW-01** BVAD Table 4-81 (precedent): ISS combustion-product monitoring CO 5–1000 ppm, HCN 1–50, HCl 1–50, HF 1–50 ppm → fire gases need their own sensors — PRECEDENT
- **LW-25** Wheeler 1996: crop chamber tracked "the build-up of ethylene and other volatile organic compounds in the atmosphere" → crops add their own trace gases — PARTIAL
- **LG-03** (existing) Allen 2003 Bio2 trace gases — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST run two TCC paths: activated charcoal (replace ≤ 3 y or on breakthrough) + catalytic oxidiser (for CH4, CO, H2) | LA-25, LA-13 | PARTIAL |
| 2 | MUST pre-condition the sealed space (heat + ventilate before sealing) and screen materials for offgassing | LA-12 | PARTIAL |
| 3 | MUST monitor continuously: O2, CO2, CO, NH3 (waste areas), CH4/H2 (as % LEL), and one VOC sum; plus grab samples monthly | LA-13, LW-01 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 4 | SHOULD ban volatile-siloxane personal care products and aerosols | LW-19 | PARTIAL |
| 5 | MUST adopt SMAC 180-day/1000-day values as alarm limits (precedent only) | LA-13 | PRECEDENT |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L196 | applies: Prep 7; Crisis 2 | skip: 0 -->
<a id="src-lsaa-fire"></a>

##### Prep 7 §7.F — Fire and oxygen-generator hazards [E/T]

###### Evidence

- **LA-14** Hirsch, Williams, Beeson 2006 (NASA WSTF flammability tests): "Spacecraft fire safety emphasizes fire prevention, which is achieved primarily through the use of fire-resistant materials."; thresholds "show a near linear function of total pressure" → changing pressure or O2 % changes what burns — PARTIAL
- **LA-17** Skinner & Emery 2002 (Mir fire accounts): "You can’tjust open a window to ventilate the room." (Lazutkin); Linenger: "I grabbed the respirator off the wall, activated it, took a breath, and I didn’t get any oxygen." → respirators must be tested; smoke has nowhere to go — PARTIAL
- **LA-16 / LA-18 / LA-20** O2 candle fires/explosions (above) — PARTIAL
- **LA-20** UK MoD 2008: Tireless explosion during "a routine drill" → drills with live O2 generators are themselves an exposure — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST select interior materials for low flammability and low offgassing; keep a material list | LA-14, LA-12 | PARTIAL |
| 2 | MUST place O2 generators, stored O2 and H2 lines away from fuels, oils, sleeping areas; separate fire zones with closable doors | LA-18, LA-20 | PARTIAL |
| 3 | MUST provide emergency breathing (smoke hoods / masks with own O2) at every bunk and work area, function-tested on a schedule | LA-17 | PARTIAL |
| 4 | MUST be able to scrub smoke and CO without opening the envelope (charcoal + catalytic + filter, emergency fan path) | LA-17, LA-13 | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L218 | applies: Prep 7; Crisis 30 | skip: 0 -->
<a id="src-lsaa-leak"></a>

##### Prep 7 §7.G — Pressure and leaks [T]

###### Evidence

- **LW-01** BVAD: nominal leak "0.02 kg/day/module" (twice the 0.01 ground figure to allow for degradation) — PRECEDENT / PARTIAL
- **LG-09** (existing) NASA OIG 2024: ISS PrK leak and cracks → leaks grow and recur — PARTIAL
- Own reasoning (SPECULATIVE): an Earth-bound sealed shelter at ambient pressure leaks both ways; slight over-pressure keeps outside air (smoke, dust, agents) out but costs gas; a pressure trend (barometer vs outside) is the cheapest leak monitor.

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST log internal pressure and O2/N2 make-up use daily; rising make-up = leak hunt | LW-01, LG-09 | PARTIAL |
| 2 | MUST carry leak-finding (ultrasonic detector or soap solution) and sealant/patch kits for every wall type | LG-09 | SPECULATIVE |
| 3 | SHOULD zone the habitat with closable hatches so a leaking zone can be isolated | LG-09 | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L238 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-build"></a>

##### Prep 7 §7.H — Air BUILD checklist [T]

- **Design rules**: single-failure tolerance (Prep 7); ≥ 3 O2 sources, ≥ 3 CO2 removal paths (2 regenerable + LiOH); TCC charcoal + catalytic; sensors for O2, CO2, CO, NH3, CH4/H2 %LEL, VOC sum, smoke, each duplicated; ventilation that reaches sleeping spaces (CO2 pockets); crops in a separate air volume with a controlled exchange
- **Materials / spares**: OGA/electrolyser stack spare + H2 sensors (×2 per year of mission, LA-25); deionising beds; CO2 unit valves/heaters/fans/controller boards; sorbent beds (zeolite) every ≤ 2 y (LA-09); amine; LiOH canisters ≥ 90 days (P0-31f; was ≥ 30 days) full crew; slaked lime stock + kiln parts [S]; O2 candles ≥ 30 days full crew + open-type firing holder; stored O2 cylinders + regulators; charcoal for ≥ mission years ÷ 3 changes (LA-25); catalytic oxidiser catalyst; HEPA filters; fans (N+2); duct tape and adapters (LA-27)
- **Sensors / test gear**: calibrated O2 and CO2 meters ×2 + calibration gas; CO, NH3, H2S (waste areas), %LEL meter; colorimetric detector tubes as unpowered backup; smoke detectors
- **Tools**: leak detector; pressure gauges; torque tools; soldering/electronics bench for controller repair [S]
- **Skills**: [E] read O2/CO2 display; use smoke hood; fit a LiOH canister; light an O2 candle safely (drilled with an inert trainer, not live); [T] change sorbent beds, filters, sensors; calibrate gas meters; [S] electrolyser stack, controller boards, kiln for lime regen
<!-- /src -->

## OPERATE and FIX when sealed

<!-- src: life-support-water-air-waste-2026-10-09-air.md L252 | applies: Crisis 3 | skip: 0 -->
<a id="src-lsaa-fix"></a>

##### Crisis 3 — Air monitoring, maintenance, fault trees, degraded modes, rebuild [E/T/S]

###### Evidence (reliability)

- **LA-24** Jones 2017: "more typical MTBFs are about 100,000 hours"; "a full life support system with 10 subsystems would have an MTBF of 1,000 hours, about 42 days" → expect a life-support failure every ~6 weeks; repair capacity is not optional — PARTIAL
- **LA-23** Jones 2016: OGA ~100 events in 6 years (above) — PARTIAL
- **LA-22** Jones 2014: CDRA reliability "slightly decreasing" over time — PARTIAL

###### Maintenance intervals (ISS evidence → habitat default, MISSION TIEBREAK cautious end)

| Item | ISS evidence | Habitat default |
|---|---|---|
| Zeolite sorbent bed | life < 2 y (LA-09) | plan change at 18 months; spare on shelf |
| Charcoal (TCC) | failed ~4.25 y, ISS uses 3 y (LA-25) | change ≤ 3 y or at first condensate-TOC rise |
| Electrolyser H2 sensors | 24 of 100 OGA events (LA-23); tech-demo failures at 3 months (LA-25) | carry ≥ 2 spare sets/year |
| Gas sensor calibration | — | monthly zero/span; swap on drift |
| Fans | — | run-hour log; spare per 2 installed |

###### Fault tree — "CO2 rising" (text)

```
CO2 > 0.2 kPa (7-day) or rising trend
├─ Generation up? → more people / exercise / fire / composting or digester in same air → cut activity, isolate source
├─ Removal down?
│  ├─ Scrubber off/tripped → check power, controller, valves, heater → restart / swap to second unit
│  ├─ Sorbent saturated/dusted → bed hours, ΔP across bed → change bed
│  ├─ Airflow short (fan, blocked duct, filter) → fan current, ΔP → clean/swap
│  └─ Local pocket (sleeping area, no flow) → portable CO2 meter map → move fan / open door
├─ Crops lost photosynthesis? → light failure / crop death → treat as loss of a removal path
└─ If ≥ 0.53 kPa: all units on + LiOH; if ≥ 1.01 kPa: emergency (Crisis 3)
```

###### Fault tree — "O2 falling" (text)

```
pO2 < 19.5 kPa or downward trend
├─ Supply down? → electrolyser trip (H2 sensor, stack, feed water) → swap/repair; meanwhile stored O2
├─ Hidden sink? → curing concrete / new soil / compost / CO2 absorbed by materials (Bio2, CE-07) → find and isolate
├─ Leak with O2-rich make-up wrong? → check make-up gas, pressure log
└─ < 18.6 kPa: stored O2 / candles (rules §7.B #2), reduce activity; < 17.2 kPa: emergency
```

###### Degraded modes (in order)

1. One regenerable CO2 unit down → second carries; reduce exercise; LiOH on standby
2. Both regenerable CO2 down → LiOH / lime canisters on fans; stop crop CO2 enrichment; ration activity
3. Electrolyser down → stored O2 → candles (emergency rules) → crops as long-term
4. Power-shed → keep CO2 removal first (CO2 rises faster in effect than O2 falls), O2 second, TCC third (Crisis 29) — SPECULATIVE ordering, cautious
5. Last resort → reduce crew metabolic load (rest), consolidate into one zone with best air

###### Rebuild from local materials [S] (SPECULATIVE)

- Lime scrubber: re-burn CaCO3 → CaO in a kiln (vent kiln gas outside or to crops), slake with water → Ca(OH)2; spread thin on trays in a fan-driven box; check breakthrough with CO2 meter
- Algae/plant O2: grow under spare lights; sized by BVAD rates (§7.B)
- Charcoal: make activated charcoal from wood/shells by charring + steam activation [S]; lower quality — test against a known VOC
<!-- /src -->

## Gaps (air)

- No outcome source read for a precise upper O2 % at normal pressure (fire) — default #4 is a tiebreak.
- Apollo 13 LiOH document OCR is unreadable; content beyond title not used.
- Chemistry figures (LiOH, lime, chlorate, Sabatier/Bosch stoichiometry) are own arithmetic, not sourced text.
- Algae (spirulina) O2 production per m² not read (MELiSSA CE-05 scales its photobioreactor to one human's O2: 0.84 kg/d).
- Ozone (from UV lamps, electrostatic cleaners) hazard: NIOSH page blocked (403); not covered.
- Hypoxic fire-prevention atmospheres: no outcome source found.
