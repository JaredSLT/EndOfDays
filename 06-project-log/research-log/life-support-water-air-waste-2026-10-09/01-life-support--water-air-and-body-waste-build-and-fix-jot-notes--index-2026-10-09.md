# Life support — water, air and body waste: build and fix jot notes — INDEX (2026-10-09)

*Jot notes. Task t20u ("Do exhaustive research into the bare essentials that support human life including EVERYTHING they would need to know about how to build a system pre-crisis and how to fix the system when you're sealed in"), water / air / body-waste track (core of ECLSS). Split into three files because of size:*

- [`life-support-water-air-waste-2026-10-09-water.md`](../life-support-water-air-waste-2026-10-09-water.md) — budget, treatment chains, potability tests, loop closure %, humidity/condensate, BUILD list, OPERATE/FIX (fault tree, degraded modes, rebuild)
- [`life-support-water-air-waste-2026-10-09-air.md`](../life-support-water-air-waste-2026-10-09-air.md) — O2/CO2 rates and ranges (incl. CO2-cognition studies and critiques), O2 sources, CO2 removal, Sabatier/Bosch, trace contaminants, fire, leaks, BUILD list, OPERATE/FIX
- [`life-support-water-air-waste-2026-10-09-waste.md`](../life-support-water-air-waste-2026-10-09-waste.md) — quantities, treatment options with die-off times/temperatures, gas hazards, multi-barrier reuse, BUILD list, OPERATE/FIX

*Rules followed: outcome evidence only for MUST/SHOULD/MAY; laws, WHO guideline values, NASA SMAC / NASA-STD-3001 / ISS specs and NIOSH limits = PRECEDENT ONLY; STRONG / PARTIAL / SPECULATIVE on every claim; [E]/[T]/[S] depth; MISSION TIEBREAK = survival + health and wellbeing, cautious end of range; metric first. Section blocks merged into chapters 2026-10-09 ([P0-31](../../../04-decisions/register.md#p0-31); conflicts P0-31a–k). Companion food/medicine track: [`life-support-food-medicine-2026-10-09-food.md`](../life-support-food-medicine-2026-10-09-food.md).*

## Headline defaults (one line each; details and evidence in the split files)

| System | Default | Evidence | Label |
|---|---|---|---|
| Water | Plan ≤ 93–94% total recovery without brine processing, ~98% with it; never 100% | LW-03, LA-25 | PARTIAL |
| Water | Drinking + food water ≥ 5.3 L/p/d accessible (EB-27; BVAD ≈ 3.5 L = loop-sizing mean only, P0-31a); loop sized 50 L/p/d plan, 20 L/p/d floor; sealed reserve ≥ 90 days of the floor | LW-01, EB-27, Prep 8 | PARTIAL |
| Water | Two dissimilar strings: one buildable (sand + chlorine / still), one high-LRV spares-based (UF/RO + UV) | LW-07, LW-10 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| Water | E. coli 0/100 mL, free Cl ≥ 0.2 mg/L, turbidity < 1 NTU; weekly E. coli per string | LW-07, LW-13 | PRECEDENT |
| Water | Iodine tablets ≤ 1 week only | LW-07, LW-08 | PARTIAL |
| Air | 7-day CO2 ≤ 0.2 kPa (1.5 mmHg) target, ≤ 0.33 kPa ceiling; act at 0.53 kPa | LA-01, LA-10, LA-09 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| Air | CO2 alone at 1,000–2,500 ppm: acute cognition effect NOT reliably replicated; stale air (VOCs, bioeffluents) is | LA-02..LA-07 | PARTIAL |
| Air | pO2 ≥ 19.5 kPa nominal; alarm ≤ 18.6 kPa | LW-01, LA-08 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| Air | ≥ 3 O2 sources; candles emergency-only, sealed from oil/latex, burned in open vented holder | LA-16, LA-18, LA-20 | PARTIAL |
| Air | ≥ 2 regenerable CO2 removers + LiOH ≥ 90 days (P0-31f); lime + kiln as indefinite fallback | LA-09, LA-25 | PARTIAL / SPECULATIVE |
| Air | Don't depend on Sabatier/Bosch (Sabatier ≈ 50% O2 recovery; ISS unit off since 2017) | LA-11, LW-02 | PARTIAL |
| Air | Charcoal TCC ≤ 3 y + catalytic oxidiser; condensate TOC is the early breakthrough signal | LA-25 | PARTIAL |
| Air/all | Expect a life-support failure every ~6 weeks (MTBF ~1,000 h for a 10-subsystem system) → repair capability + verified spares | LA-24, LA-23, LA-25 | PARTIAL |
| Waste | Divert urine; store undiluted ≥ 6 months at ≥ 20 °C before crop use for others | LX-04, LX-11 | PARTIAL–STRONG |
| Waste | Faeces: heat (≥ 55 °C whole mass ≥ 1 week / ≥ 50 °C digestion ≥ 14 d) or ≥ 2 y dry alkaline storage before any crop use | LX-01, LX-02, LX-11 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| Waste | Ordinary composting toilets are not sanitising | LX-05 | PARTIAL |
| Waste | H2S/NH3/%LEL alarms; no tank entry without supplied air and standby; never rely on smell | LX-08, LX-09, LX-14 | STRONG |
| Waste | ≥ 3 barriers for excreta on food crops (treatment + 1-month withholding + washing/cooking) | LX-11 | PRECEDENT / PARTIAL |

## Achievable water closure (plain summary)

- Physico-chemical (ISS): 93–94% total recovery before brine processing, 98% demonstrated with the Brine Processor (LW-03); BPA adds only ~1.3 L/day and depends on consumable bladders (LA-25, LW-05).
- Bioregenerative: BIOS-3 water and gas exchange "fully closed" over 5 months apart from samples taken out (LW-22); Lunar Palace 1 "oxygen and water were recycled" for 105 days (LW-24); LP365 whole-system closure ">98%" (LG-06). These are short or whole-system figures, not long-run water-only %.
- 100% is not physically guaranteed: losses = brine/sludge residue, water in faecal solids and trash, leaks, sampling and maintenance, electrolysis H2 vented, water exported into biomass/bodies. Make-up = stored reserve (ISS keeps ≥ 818 L, LW-02), water released by eating stored food (~1.25 kg/p/d metabolic + food water, LW-01), and site water (ISRU/well) if available.

