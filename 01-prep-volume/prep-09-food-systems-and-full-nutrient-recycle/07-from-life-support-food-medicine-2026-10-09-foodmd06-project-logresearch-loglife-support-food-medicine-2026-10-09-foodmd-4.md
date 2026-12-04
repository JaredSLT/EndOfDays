# From [`life-support-food-medicine-2026-10-09-food.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-food.md) (4)
##### Prep 9 §9.E / Prep 18 — Protein sources compared [T/S]

###### Evidence

- **LF-25** Mottet et al. 2017 (global feed model): "Producing 1kg of boneless meat requires an average of 2.8kg human-edible feed in ruminant systems and 3.2kg in monogastric systems" — PARTIAL (world farms, not habitat)
- **LF-25** Mottet 2017: livestock feed "of which 86% is made of materials that are currently not eaten by humans" → animals pay off only on inedible residue — PARTIAL
- **LF-26** Oonincx et al. 2015 (rearing trial): mealworm and cricket feed conversion similar to pigs, or to poultry on the best diet — PARTIAL
- **LF-27** Li et al. 2015 (mealworms in Lunar Palace 1): 8.13% bioconversion; 78.43% of feed became frass; slower growth in the closed system — PARTIAL
- **LF-03** Fu 2021: "Yellow mealworms provided some animal protein for the crew." — PARTIAL
- **LF-28** Palmer et al. 2020 (IgE study): "Shellfish Tropomyosin IgE Cross-Reactivity Differs Among Edible Insect Species" (title) → insect allergy screening needed — PARTIAL
- **LF-29** Goda et al. 2024 (integrated aquaculture trial): "the FCRs for tilapia and catfish were 1.28 and 1.42, respectively" — PARTIAL (fed formulated diets)
- **LF-30** Gebru et al. 2024 (oyster mushroom trial): biological efficiency 238.64% on mixed residues; first harvest 22.67 days → fungi turn inedible straw into food fast — PARTIAL
- **LF-31** Finnigan et al. 2019 (symposium review): mycoprotein allergy incidence "exceptionally low" — PARTIAL (needs sugar feedstock + fermenter)
- **LF-32** Pinchart et al. 2023 (French small-scale spirulina farms): "Microcystins and Cyanobacterial Contaminants in the French Small-Scale Productions of Spirulina" (title) → spirulina needs toxin testing — PARTIAL
- **LF-08** Righini 2024: soy-only protein 20 m² per adult per year — PARTIAL
- **LF-04** Silverstone & Nelson 1996: "The African pygmy goats were the most productive of the domestic animals." — PARTIAL

| Source | Converts | Space | Waste | Disease/safety | Label |
|---|---|---|---|---|---|
| Legumes (soy, bean, peanut) | light → protein | 20+ m²/person | inedible residue to compost/fungi | low | PARTIAL |
| Insects (mealworm, cricket) | residue/grain → protein | small boxes | frass = fertiliser | allergy (shellfish cross-reaction); colony collapse | PARTIAL |
| Fish (tilapia) | feed → fillet (FCR ~1.3) | tanks + filter | ammonia; sludge | zoonotic bacteria; shared-loop risk | PARTIAL |
| Small livestock (goats, chickens, rabbits) | residue → milk/eggs/meat | pens + feed area | manure | zoonoses, feed competition | PARTIAL |
| Mushrooms | straw/residue → food | shelving, dark | spent substrate → compost | contaminant moulds; spore allergy | PARTIAL |
| Mycoprotein | sugar → protein | fermenter | small | sterile process needed | PARTIAL |
| Spirulina | light + CO₂ → protein | ponds/tubes | low | microcystin contamination; no true B12 | PARTIAL |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST base protein on legumes; animals and insects only on residue the crew cannot eat | LF-08, LF-25 | PARTIAL |
| 2 | SHOULD run mealworms or crickets as the first animal protein (small, low-risk) after allergy screening of every person | LF-26, LF-27, LF-28 | PARTIAL |
| 3 | SHOULD grow oyster mushrooms on inedible crop residue | LF-30 | PARTIAL |
| 4 | MAY keep small livestock (goats/chickens) under Prep 18 gates; MUST NOT feed them human-edible grain except in surplus | LF-25, LF-04 | PARTIAL |
| 5 | MAY grow spirulina only with toxin testing and never as the B12 source | LF-12, LF-32 | PARTIAL |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-food.md L224 | applies: Prep 9 | skip: 0 -->
<a id="src-lsfm-food-preserve"></a>

##### Prep 9 §9.F — Processing and preservation safety [E/T]

###### Evidence

- **LF-33** Sobel et al. 2004 (US surveillance 1990–2000): "In the lower 49 states, a noncommercial food item was implicated in 70 (91%) events, most commonly home-canned vegetables (44%)." — STRONG
- **LF-34** Shapiro et al. 1998 (US review): botulism clinical and epidemiologic review; antitoxin is the specific treatment → no antitoxin inside the habitat means prevention is the only defence — STRONG
- **LF-35** Kingamkono et al. 1999 (field study, children fed fermented gruel pH ≤ 4): enteropathogen carriage fell 27.6% → 7.8% → lactic fermentation is a real safety step — PARTIAL
- **LF-36** Lewis et al. 2005 (Kenya outbreak investigation): 317 cases, 125 deaths, home-grown maize → mouldy stored grain kills — STRONG
- **LF-37** Lane & Woloshuk 2017 (storage trial): "Impact of storage environment on the efficacy of hermetic storage bags" (title); hermetic bags protected grain from moisture and insects — PARTIAL
- **LF-01** BVAD: food processing ~4.5 CM-h/d from ready ingredients, more with crop processing (page text) → link Prep 15 labour
- **LF-04** Silverstone & Nelson 1996: "Overall, the agriculture and food processing required some 45% of the crew time." — PARTIAL
- **LF-17** Barennes 2015: polished rice → beriberi (milling step) — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST pressure-can low-acid foods only with a tested time/pressure table and a checked gauge; SHOULD prefer drying, fermenting and cold storage over canning | LF-33, LF-34 | STRONG |
| 2 | MUST discard bulging, leaking or off-smell cans unopened; botulism suspicion → Crisis 5 | LF-34 | STRONG |
| 3 | SHOULD use lactic fermentation (target pH ≤ 4, checked with strips or meter) for vegetables and cereal gruels | LF-35 | PARTIAL |
| 4 | MUST dry grain and legumes before storage and keep them in hermetic containers in a room separate from humid crop rooms; discard visibly mouldy grain (never feed to children) | LF-36, LF-37 | STRONG |
| 5 | MUST NOT over-mill the staple grain (thiamine) | LF-17 | PARTIAL |
| 6 | SHOULD budget ≥ 40–45% of crew time for agriculture + food processing in year 1 | LF-04 | PARTIAL |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-food.md L252 | applies: Prep 23; Prep 9; Prep 17 | skip: 0 -->
<a id="src-lsfm-food-seeds-reserve"></a>

##### Prep 17 §17.6 / Prep 23 §23.2 — Seed longevity and reserve sizing [T/S]

###### Evidence

- **LF-38** Solberg et al. 2020 (systematic review): "under ambient conditions, half-life is short, from 5 to 10 years, while under more optimal conditions, which for orthodox seeds is at low humidity and low temperature, half-life is more in the 40-60 years range" — STRONG
- **LF-38** Solberg 2020: "cereal rye, onion, garden lettuce, pepper, and some of the forage grasses are more short-lived" → regrow these first — STRONG
- **LF-39** Guzzon et al. 2021 (CIMMYT maize, ~48 years): germination "averaging 81.4 %" at −3 °C vs "averaging 92.1 %" at −15 °C — STRONG
- Re-cite LG-05 (Walters 2026) and Prep 17 §7 genebank standards — link, do not duplicate
- **LF-01** BVAD: potato 132 d is the longest staple cycle (above)
- **LF-04** Biosphere 2: pests "forced the use of alternative crops" → a real partial-loss event in a sealed system

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST store the seed archive dry and cold (freezer level where power allows); SHOULD keep a second archive at the coldest stable spot without power | LF-38, LF-39 | STRONG |
| 2 | MUST grow out and re-save short-lived seed (lettuce, onion, pepper, rye) on a short cycle; test germination of every lot yearly | LF-38 | STRONG |
| 3 | MUST size the food reserve to: decontamination time + replant + the longest staple cycle (≈132 d) + harvest/processing → ≥ 180 days of full rations independent of crops | LF-01 | MISSION TIEBREAK — SPECULATIVE; applied by user decision P0-31b 2026-10-09: replaces the 90-day ration figure (E90) for food in Prep 9 and Prep 23; sits inside the Prep 23 12-month consumable bridge, which holds no rations (*prior: FLAG — exceeds Prep 9/23 E90*) |
| 4 | SHOULD hold a fast-crop seed kit (lettuce, radish, sprouts) sized for 3 full replantings | LF-01 | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-food.md L276 | applies: Prep 9 | skip: 0 -->
<a id="src-lsfm-food-build"></a>

