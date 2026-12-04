# From [`life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md) (3)
##### Prep 8 §8.C — Potability targets and field tests [E/T]

###### Evidence

- **LW-07** GDWQ Table 7.10: E. coli or thermotolerant coliforms "Must not be detectable in any 100 ml sample" — PRECEDENT (adopt as habitat target)
- **LW-01** BVAD Table 4-83 (ISS water specs, precedent): bacteria 50 CFU/mL potable, 1000 hygiene; coliform "Non-detectable" per 100 mL; protozoa by treatment technique "Source water shall be filtered through a one micron filter." — PRECEDENT
- **LW-02** ISS WRS: potable TOC requirement 3000 µg/L; seven TOC excursions traced to MF-bed breakthrough of DMSD → TOC (or conductivity as a proxy) is the early-warning signal for a chemical/adsorbent chain — PARTIAL
- **LW-13** Wang 2017 (field vs lab, n=704 households): compartment bag test "There were no statistically significant differences in E. coli concentrations between the field and laboratory CBT results, or when compared with MF results." → a no-lab E. coli test works — PARTIAL–STRONG
- **LW-14** Khush 2013 (prospective cohort, India): H2S strip test vs total coliforms "(R(2) = 0.87)"; but "None of the three indicators showed a significant association with child diarrhea." → H2S strip = cheap screening, not proof of safety — PARTIAL
- **LW-17** Garcia Fernandez 2025 (ICES lab study): silver biocide is lost to metal surfaces — "preventing depletion of silver ions (especially by metal surfaces)"; coated coupons "maintained silver concentration between 200 and 400 part-per-billion after 52 weeks" → silver residual must be measured, and wetted metal must be compatible or coated — PARTIAL

###### Test kit (BUILD — materials only, no costs)

- E. coli/coliform: compartment bag tests or membrane-filtration kit + incubator (37 °C) [T]; H2S presence/absence strips (screening) [E]
- Free + total chlorine: DPD tablets/comparator or photometer [E]
- Turbidity: tube or meter [E]
- Conductivity/TDS meter (+ calibration solution) [E]; pH meter + buffers [T]
- TOC analyser if an ISS-type chain is used [S]; otherwise UV254 absorbance as proxy [S]
- Silver/iodine test (if used) [T]; nitrate/nitrite strips (urine/nutrient cross-contamination) [T]
- Sterile sample bags/bottles, thiosulfate tablets (for chlorinated samples), log book

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST hold drinking water to: E. coli 0/100 mL; free Cl ≥ 0.2 mg/L at tap (or measured silver); turbidity < 1 NTU | LW-07 | PRECEDENT |
| 2 | MUST test E. coli weekly per string and after any repair, break-in, or flood; test chlorine and turbidity daily | LW-07, LW-13 | MISSION TIEBREAK — SPECULATIVE |
| 3 | SHOULD trend conductivity/TOC continuously on chemical/adsorbent chains; rising trend = change bed before breakthrough | LW-02 | PARTIAL |
| 4 | MAY use H2S strips for daily screening at every tap; a positive = treat as contaminated until E. coli test clears | LW-14 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-water.md L129 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-closure"></a>

##### Prep 8 §8.D — Closing the loop: achievable recovery and residual losses [T/S]

###### Evidence

- **LW-03** NASA 2023 (news release, operating data): "Before the BPA, our total water recovery was between 93 and 94% overall"; "We have now demonstrated that we can reach total water recovery of 98%, thanks to the brine processor." — PARTIAL
- **LW-03** NASA 2023: "Ideally, life support systems need to recover close to 98% of the water that crews bring along at the start of a long journey." — PARTIAL
- **LW-04** Boyce et al. 2023 (BPA year of operation): "recover greater than 80% of available water from 21.8 liters of brine within a 26-day cycle"; "nearly 400 L" recovered — PARTIAL
- **LA-25** Brown et al. 2026 (ISS testbed status): "As of December 2025, BPA has recovered roughly 1395L of water over 1079 days of active operation, which averages to 1.3 L/day." → the last 4–5% is slow, consumable-bound (bladders) work — PARTIAL
- **LW-05** Aponte-Mendez, Williamson, Richeson 2026 (BPA ground test): reusing a bladder, recovery "decreased with each new dewatering run, from 95.4% down to 80.0% recovery" → brine bladders are a consumable — PARTIAL
- **LW-02** Williamson 2023: a contingency reserve of "a minimum of 818 L (1803 lbs) of potable water is stored on ISS" → even at 98%, ISS keeps a large buffer — PRECEDENT / PARTIAL
- **LW-22** Gitelson 1989 (BIOS-3, 2 crew, 5 months, 63 m² crops): "Water exchange of ecosystem, as wall as gas exchange, was fully closed excluding liquids and gas samples taken for chemical analysis outside the system. The total closure of material turnover constituted 91%." → water can be closed inside a plant-based loop; losses = sampling and anything taken out — PARTIAL
- **LW-23** Manukovsky 2005 (BIOS-3 analysis): "The 66.2% coefficient of closure achieved in "BIOS-3" facility experiments has been taken as a base value."; "there is a problem of nitrogen balancing" → whole-system closure much lower than water/gas closure — PARTIAL
- **LW-24** Fu 2016 (Lunar Palace 1, 3 crew, 105 days): "oxygen and water were recycled, and 55% of the food was regenerated" — PARTIAL
- **LW-20** Dong 2017 (LP1 element flows): "more than 99% H2O can be lost through leaf transpiration into the atmosphere" → in a plant loop the condenser IS the water plant — PARTIAL
- **LW-21** Zhao 2022 (Lunar Palace 365, 370 days): condensate after MBAR "CODMn index of purified condensate wastewater decreased to 0.74 ± 0.15 mg/L, which met the standards for drinking water quality" — PARTIAL
- **LG-06** (existing) Liu 2021 review: LP365 closure ">98%" (whole-system figure; definitions differ) — PARTIAL
- **LW-25** Wheeler 1996 (NASA Biomass Production Chamber, 1200+ days): "540 kg of oxygen, 94,700 kg of condensed water" → condensate is the dominant water flow in a crop chamber — PARTIAL
- **CE-05** (existing) MELiSSA pilot plant 2021: loop tested with rats as crew mock-up, scaled to O2 for one human; no crewed water-closure % published in the paper read → no MELiSSA water % to cite — PARTIAL (gap)

###### Where the last % goes (own synthesis, SPECULATIVE except where cited)

```
Water IN the loop ── losses ──────────────────────────────────────────────
  1. Brine / sludge left after urine distillation (ISS: 85→87% UPA; BPA takes it to ~98%) [LW-02, LW-03]
  2. Water locked in faecal solids, trash, wipes (BVAD faecal water 0.101 kg/d) [LW-01]
  3. Air leakage carries vapour (BVAD 0.02 kg air/day/module nominal) [LW-01]
  4. Sampling, spills, maintenance purges, filter/bed change-outs [LW-22]
  5. Electrolysis: water → O2 + H2; H2 vented unless CO2 reduced (Sabatier recovers ~half) [-air, LA-11]
  6. Food: water exported into stored biomass / seeds / bodies (growth, pregnancy)
Water ADDED ──────────────────────────────────────────────────────────────
  + metabolic water 0.490 kg/p/d (from stored food oxidised) [LW-01]
  + water in imported/stored food 0.760 kg/p/d [LW-01]
```

- Own arithmetic (SPECULATIVE): with stored food, metabolic + food water ≈ 1.25 kg/p/d enters; at 98% recovery of a ~10 kg/p/d loop the loss is ~0.2 kg/p/d → food-borne water can more than cover residual loss WHILE stored food lasts. When food is grown inside, that import ends; plant-fixed water and O2 are internal again.

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST plan on ≤ 93–94% total recovery for an ISS-style physico-chemical loop WITHOUT brine processing, ~98% WITH it; never plan on 100% | LW-03, LA-25 | PARTIAL |
| 2 | MUST hold a sealed potable reserve ≥ 90 days of the 20 L/p/d floor (Prep 8/23 E90 repair window; cautious end), plus make-up for 2% loss × mission days (whichever larger); the 5.3 L/p/d drinking share is never drawn for other uses (*revised P0-31a 2026-10-09; prior: ≥ 30 days*) | LW-02, LW-03 (precedent), EB-27, own arithmetic | MISSION TIEBREAK — SPECULATIVE |
| 3 | MUST keep make-up routes: stored water, water from stored food oxidation, ISRU/well/ice if site allows | LW-01 | SPECULATIVE |
| 4 | SHOULD route urine brine to a second-stage dryer (membrane-bag or solar/heat still) rather than dump it | LW-04, LW-05 | PARTIAL |
| 5 | SHOULD treat crop-chamber condensate as the primary potable source in a plant loop (cleanest stream) and urine as the last | LW-20, LW-21, LW-25 | PARTIAL |
| 6 | MUST NOT quote any closure figure from a run shorter than 1 year (BIOS-3 5 mo, LP1 105 d) as a design value | LW-22, LW-24 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-water.md L180 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-humidity"></a>

