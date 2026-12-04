# From [`life-support-food-medicine-2026-10-09-food.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-food.md)

<!-- src: life-support-food-medicine-2026-10-09-food.md L30 | applies: Prep 9 | skip: 0 -->
<a id="src-lsfm-food-area"></a>

##### Prep 9 §9.A — Growing area per person (worksheet) [T/S]

###### Evidence

- **LF-01** Anderson, Ewert, Keener 2018 (NASA BVAD Rev1, design reference, Table 4-99): diet growing area totals 1.35 (salad only), 19.50 (salad + carbohydrate) and 65.29 m²/CM (all ELS crops); soybean alone 46.429 m²/CM of the 65.29 → protein/oil crop drives area — PARTIAL
- **LF-01** BVAD (Table 4-65 note): "As the crop variety is limited, resupply items provide necessary nutrients that are not available in sufficient quantities within the grown biomass." → even NASA's all-crop menu assumed some resupply; the 65 m² figure is NOT a no-resupply figure — PARTIAL
- **LF-01** BVAD (Table 4-65): all-crop diet energy 7.74 vs goal 11.82 MJ/CM-d; calcium 545 vs 1,000–1,200 mg/CM-d → menu built on crops alone ran short on energy and calcium — PARTIAL
- **LF-01** BVAD: crew access "A reasonable number might be 25 – 50% of the plant canopy area." → floor area > canopy area — PARTIAL
- **LF-02** Wheeler 2017 (review of closed-system history): BIOS-3 "Crews of 3 people lived in the facility up to 4 to 6 months, during which the plants provided up to 70% of the food, 100% of O2, 100% of CO2 scrubbing" — PARTIAL
- **LF-02** Wheeler 2017: "CEEF had 150 m2 of plant growth area, which provided a near-complete diet along with air and water regeneration for two humans and two goats" → ~75 m²/person (but see LF-03: that run was 28 days) — PARTIAL
- **LF-02** Wheeler 2017: "the one human’s O2 needs could be provided by as little as 11 m2 of wheat grown at high light intensity (1500 µmol m-2 s-1)" → oxygen needs far less area than food — PARTIAL
- **LF-03** Fu et al. 2021 (Lunar Palace 365, 4 crew, 370 days; bioRxiv via mirror): "Its internal cultivation device had a three-layer stereoscopic design, with a total planting area of 120 m 2 ." → 30 m²/person stacked — PARTIAL
- **LF-03** Fu 2021: "The food regeneration rate in the system, calculated in dry weight, was 73% throughout the experiment" … "with a 100% plant-based food regeneration rate." → 30 m² gave ~¾ of food; animal food and the rest were stored — PARTIAL
- **LF-03** Fu 2021: "lower than that in the Japanese two-person 28-day CEEF system experiment (92% -95%)"; "the four-person, 180-day closed experiment system (260 m 2 )" → the best closure numbers come from short runs — PARTIAL
- **LF-04** Silverstone & Nelson 1996 (Biosphere 2, 8 crew, 2 years, soil + sunlight): "The 2000 m2 cropping area provided about 80 percent of overall nutritional needs during the two years." → 250 m²/person under natural light still fell short — PARTIAL
- **LF-04** Silverstone & Nelson 1996: "The crew experienced 10-20 percent weight loss, most of which occurred in the first six months" — PARTIAL
- **LF-05** Walford et al. 2002 (Biosphere 2 crew physiology): "low-calorie (1750-2100 kcal/d)"; "marked and sustained weight loss of 17 +/- 5%" → shortfall shows up in bodies within months — PARTIAL
- **LF-06** Salisbury et al. 2002 (analysis): "If high irradiance is provided for long daily photoperiods, the growing area can be reduced by a factor of 3-4" → area trades directly against light (= power) — PARTIAL
- **LF-07** Fu et al. 2016 (Lunar Palace 1, 105 days, 3 crew): "55% of the food was regenerated." — PARTIAL
- Own arithmetic (SPECULATIVE, from LF-01 Table 4-97 nominal edible productivity, wheat 20.00 and white potato 21.06 g dry/m²·d at BVAD high light): 2,500 kcal/d ≈ 700 g dry staple/d at ~3.5 kcal/g → ~35 m² of a single staple crop under high light, before protein, oil, vegetables, fruit, fallow, nursery and access space

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST plan canopy area per person from a written worksheet: staple + protein/oil + vegetable areas, plus nursery 1–10%, plus access 25–50%, plus failure margin | LF-01 | PARTIAL |
| 2 | MUST NOT plan on a closure figure from a run shorter than one full year (CEEF 28 d, LP1 105 d) | LF-03, LF-07 | PARTIAL |
| 3 | ≥100 m² of canopy per person as full food is unreconciled with the closed-system yields in this file. Do not treat 100 m² as full food. Do not invent a new area | LF-02, LF-03 | unreconciled |
| 4 | MUST plan ≥ 250 m² per person if the crop relies on natural or low light (Biosphere 2 level), and still expect a shortfall | LF-04 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 5 | MUST add access floor 50% of canopy where work is manual (cautious end of 25–50%) | LF-01 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 6 | MUST split total area into ≥ 2 sealed compartments (Prep 29 rule), each sized so the other can carry the habitat on rations + fast crops | Prep 29 | MISSION TIEBREAK — SPECULATIVE |
| 7 | SHOULD plan for a weight-loss watch (monthly weights) in year 1; treat > 10% loss as a food-system failure, not a diet | LF-04, LF-05 | PARTIAL |

###### Worksheet (per person; fill with site numbers)

| Line | Item | Cautious default | Source |
|---|---|---|---|
| A | Staple canopy (grain/tuber) | 35–40 m² at high light; ×3–4 at low light | own arithmetic from LF-01; LF-06 |
| B | Protein/oil canopy (soy, peanut, bean) | ≥ 20 m² (soy-only protein) — BVAD put 46 m² of soy in its menu | LF-08 (Righini), LF-01 |
| C | Vegetables, fruit, herbs | ≥ 5–10 m² | LF-01 (salad diet 1.35 m² is a minimum) — SPECULATIVE |
| D | Fallow / rotation / failed-bed margin | ≥ 20% of A+B+C | SPECULATIVE |
| E | Nursery | 1–10% of canopy | LF-01 |
| F | Access | 50% of canopy | LF-01 (tiebreak) |
| G | Total canopy | A+B+C+D+E was summed toward ~75–100 m². That sum is not a full-food seal | unreconciled |
| H | Total floor (single layer) | G + F | — |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-food.md L80 | applies: Prep 9 | skip: 0 -->
<a id="src-lsfm-food-crops"></a>

