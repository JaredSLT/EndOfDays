# Evidence

- **LF-18** Barbosa et al. 2015 (modelled, lettuce): "Hydroponics offered 11 ± 1.7 times higher yields but required 82 ± 11 times more energy compared to conventionally produced lettuce." — PARTIAL
- **LF-08** Righini et al. 2024 (vertical farm trial, soy): one adult's protein from soy alone "would be 20 m2 of crop area, 2.4 m3 of water and 16 MWh of electricity" per year → ~44 kWh/person/day just for protein — PARTIAL
- **LF-01** BVAD: "Reference values for biomass production per unit energy range from 1.6 g/kWh (based on JSC’s VPGC) to 10 g/kWh (based on a mixed crop in South Pole Food Growth Chamber)." — PARTIAL
- **LF-01** BVAD lamp efficacy reference "LED 1.66 micromoles/J" (newer LEDs higher; Kusuma 2020 full text not readable this pass) — PARTIAL
- Own arithmetic (SPECULATIVE): wheat at 115 mol/m²·d ÷ 1.66 µmol/J ≈ 69 MJ ≈ 19 kWh per m² per day lamp energy; potato at 28 mol ≈ 4.7 kWh/m²·d. At 1.6–10 g/kWh total biomass, ~1.4 kg total dry biomass/person·d (edible ~half) → order 140–900 kWh/person·d. Electric-light food is the largest power load in the habitat (*reconciled P0-31c 2026-10-09:* this used BVAD's old 1.66 µmol/J lamp figure; with modern LEDs (÷ 1.6–2.4, LP-03) the single range is ≈ 50–625 kWh/person·d ≈ 2–26 kW, planning value ≈ 25 kW until measured — SPECULATIVE; figure above kept as the research record)
- **LF-19** Kratky 2009 (method paper): "Three non-circulating hydroponic methods for growing lettuce are described which do not require electricity, pumps or wicks." → a no-pump fall-back exists (light still needed) — PARTIAL
- **LF-20** Wheeler et al. 1990 (NFT potato): "Many tubers of both cultivars showed injury to the periderm tissue, possibly caused by salt accumulation"; water use "approximately 2 L m-2 d-1" — PARTIAL
- **LF-21** Scott & Villouta 2026 (review, NFT strawberry): failure from "dissolved oxygen depletion dynamics within recirculating nutrient solution, and exceptional susceptibility to Pythium spp. root rot" — PARTIAL
- **LF-22** Mackowiak et al. 1997 (418 days, recycled minerals): "tuber yields with reclaimed minerals were within 10% of control solutions"; "Contaminants, such as sodium and recalcitrant organics tended to increase over time" — PARTIAL
- **LF-01** BVAD: "90 to 100 kg of fertilizer salt might be required per person per year (Lunn et al., 2017). But > 50% of these nutrients could be recycled from inedible biomass" — PARTIAL
- **LF-23** Jossefa et al. 2024 (systematic review, aquaponics): "Shiga Toxin-Producing E. coli can internalize in the lettuce leaves, putting public health at risk." — PARTIAL
- **LF-24** Dorick et al. 2021 (aquaponic water sampling): "Water should be held for 8 d and up to 16 d to reduce the likelihood of foodborne pathogens to contaminate produce." — PARTIAL
- **LF-04** Silverstone & Nelson 1996 (soil): "Crop pests and diseases, especially broad mites and rootknot nematode, reduced yields, and forced the use of alternative crops." → soil is not pest-free — PARTIAL
- **LF-03** Fu 2021 (LP365): "When the CO 2 exceeded 3,000 ppm, it inhibited plant growth."; after simulated 2–4 h power loss "CO 2 returned to a stable state within 12 -24 hours" — PARTIAL
- **LF-02** Wheeler 2017: BIOS-3 CO₂ "average concentration over 10,000 ppm (1%)" → crew/plant CO₂ coupling; link Prep 7 — PARTIAL
- Aeroponics: no outcome source read this pass; highest pump dependency of all systems (roots dry within minutes) — SPECULATIVE

| System | Strengths | Main failure modes | Power dependence | Label |
|---|---|---|---|---|
| Soil / substrate beds | buffer against pump and power loss; nutrient recycling via compost | nematodes, mites, soil-borne disease; slower turnover | low (light only) | PARTIAL (LF-04) |
| NFT | low water volume; proven for potato in CELSS | pump stop → roots dry; low dissolved O₂ + Pythium; salt injury | high | PARTIAL (LF-20, LF-21) |
| DWC / raft | large water buffer; tolerates short pump stops | low O₂ if aeration fails; root rot | medium | SPECULATIVE |
| Kratky (non-circulating) | no pumps, no electricity for roots | leafy crops only; no long-cycle staples | none (light only) | PARTIAL (LF-19) |
| Aeroponics | high root O₂ | nozzle clog or pump stop kills roots fast | very high | SPECULATIVE |
| Aquaponics | fish protein + plant nutrients in one loop | shared loop = shared failure; pathogens on leaves; fish disease drops plant nutrients | high | PARTIAL (LF-23, LF-24) |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST size the power system for the food lights first (Prep 6) — it is the largest load; range ≈ 2–26 kW/person, plan ≈ 25 kW until measured (P0-31c) | LF-01, LF-08, LF-18, LP-03 | PARTIAL (arithmetic SPECULATIVE) |
| 2 | MUST use ≥ 2 different growing methods, one of them soil/substrate or Kratky, so one failure mode cannot take all crops | LF-19, LF-21 | MISSION TIEBREAK — SPECULATIVE |
| 3 | MUST NOT build aquaponics as the only loop; if used, decouple fish water from leafy-crop water and hold water 8–16 d | LF-23, LF-24 | PARTIAL |
| 4 | SHOULD measure dissolved O₂, EC and pH daily in every recirculating loop; replace solution on schedule for sodium/organics build-up | LF-21, LF-22 | PARTIAL |
| 5 | MUST stockpile make-up fertiliser salts for the non-recovered fraction (≤ 50 of 90–100 kg/person·yr) for ≥ the full bridge period, and measure actual losses | LF-01, LF-22 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 6 | MUST keep crop-room CO₂ below ~3,000 ppm unless trials show otherwise; where crew share or work in crop air, the crew limit governs (7-day mean ≤ 0.2 kPa ≈ 2,000 ppm, P0-31d); link Prep 7 air | LF-03, LA-01, LA-10 | PARTIAL |
| 7 | MUST include plant lights in power degrade tiers: seedlings and the staple in final phase keep light longest; leafy crops shed first | LF-03 | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-food.md L183 | applies: Prep 9; Prep 18 | skip: 0 -->
<a id="src-lsfm-food-protein"></a>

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

