# Life support — WATER: build and fix jot notes (2026-10-09)

*Jot notes. Task t20u ("bare essentials … how to build a system pre-crisis and how to fix the system when you're sealed in"), water track. Index and shared sections (bibliography rows, placement, quote check, blocked sources): [`life-support-water-air-waste-2026-10-09.md`](life-support-water-air-waste-2026-10-09.md). Companion files: [`-air`](life-support-water-air-waste-2026-10-09-air.md), [`-waste`](life-support-water-air-waste-2026-10-09-waste.md). Outcome evidence only for MUST/SHOULD/MAY; laws, codes, WHO guideline values, NASA SMAC / NASA-STD-3001 / ISS specs = PRECEDENT ONLY (checklist, not proof). Labels per [how-to-read](../../00-front-matter/how-to-read.md): STRONG / PARTIAL / SPECULATIVE; depth [E] everyone, [T] technician, [S] specialist; MISSION TIEBREAK = survival + health and wellbeing, cautious end of range. Section blocks copied verbatim into the chapters named in each src marker on 2026-10-09 (user decision [P0-31](../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a–k.*

*Existing rules linked, not repeated: Prep 8 (dual dissimilar treatment strings; E14 ≥ 5.3 L/person/day drinking target; 20 L/p/d emergency floor; ~50 L/p/d planning figure — EB-27); Prep 10 (TH-20, TH-21); Crisis 3 (life-support casualty procedures).*

## Placement summary

- Prep 8 §8.A — Water budget per person (drinking, food, hygiene, crops, O2 electrolysis) [E/T] (new section)
- Prep 8 §8.B — Treatment chains compared (LRV, consumables, energy, failure modes, repairability) [T/S] (new section)
- Prep 8 §8.C — Potability targets and field tests [E/T] (new section)
- Prep 8 §8.D — Closing the loop: what % is achievable, where water is lost, how to make it up [T/S] (new section)
- Prep 8 §8.E — Humidity, condensate and the crop water load [T] (new section; Prep 7 cross-ref)
- Prep 8 §8.F — Water BUILD checklist (materials, spares, test kits, tools, skills) [T] (new section; Prep 28 master checklist line)
- Crisis 3 §3.x / Crisis 6 — Water OPERATE and FIX: monitoring, intervals, fault trees, degraded modes, rebuild from local materials [E/T/S] (new subsection)
- Crisis 29 — Water treatment in power-shed tiers (line) [T]
- Prep 6 — Water-system power line (cross-ref) [S]

## Section jot notes

<!-- src: life-support-water-air-waste-2026-10-09-water.md L24 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-budget"></a>

##### Prep 8 §8.A — Water budget per person [E/T]

###### Evidence

- **LW-01** Ewert, Chen, Powell 2022 (NASA BVAD Rev2, design reference, Table 3-31, per crew member per day): potable water content 3.217 kg; water in food 0.760 kg; metabolic water 0.490 kg; out: respiration + perspiration water 2.946 kg; urine water 1.420 kg; faecal water 0.101 kg → body alone turns over ~4.5 kg/d; ~3.2 kg must be drunk or added to food — PARTIAL
- **LW-01** BVAD Table 4-20 (water use): drinking 2.00, food rehydration 0.50; ISS total 5.38 kg/CM-d; Mature Planetary Base total 9.12 kg/CM-d incl. hygiene 6.62 (shower 1.08, laundry 1.1, dish wash 3.54) → hygiene is the biggest and most elastic slice — PARTIAL
- **LW-01** BVAD Table 4-91 (crop water uptake / transpiration, kg/m²·d): wheat 11.79, white potato 4.00, soybean 4.70, rice 3.43, lettuce 2.10 → crops move far more water than people, but almost all of it comes back as humidity (see §8.E) — PARTIAL
- **EB-27** (existing) WHO Howard 2020 — keep existing Prep 8 numbers (20 L emergency floor, ~50 L planning) as the habitat default; BVAD 9.12 kg shows what a disciplined crew with recycling can live on — PARTIAL
- Own arithmetic (SPECULATIVE): OGA-type electrolysis splits water for O2: 0.895 kg O2/person/d ÷ (16/18) ≈ 1.0 kg water/person/d consumed by an electrolyser (returned only if CO2 is reduced, see -air Sabatier/Bosch)

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST budget ≥ 5.3 L/person/day accessible potable water for drinking + food (EB-27: supply should meet all hydration needs, including water taken via food; set by the highest-need group); more in heat or strenuous work. BVAD 3.217 kg (≈ 3.5 L with margin) is a sedentary, temperate-cabin mass-balance mean: use it only to size average loop throughput, never as a ration or floor (*revised P0-31a 2026-10-09; prior text in struck-text history*) | EB-27, LW-01, Prep 8 | PARTIAL |
| 2 | MUST size total domestic loop at ≥ 50 L/person/day planning (Prep 8), with a written step-down to 20 L (hygiene cut first, then laundry, then dish) | EB-27, LW-01 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 3 | MUST add ~1 L/person/day feed water for electrolytic O2 if O2 comes from water and CO2 is not reduced | LW-01 (arithmetic) | SPECULATIVE |
| 4 | MUST size crop water as a separate loop (kg/m²·d × area) and its condensate capacity separately from crew humidity | LW-01 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-water.md L47 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-chains"></a>

##### Prep 8 §8.B — Treatment chains compared [T/S]

###### Evidence

- **LW-07** WHO GDWQ 4th ed. incl. 1st+2nd addenda 2022 (guideline, Table 7.8 household treatment, baseline / maximum log reduction): free chlorine bacteria 3/6, viruses 3/6, Cryptosporidium 0/1; ceramic/carbon block filters bacteria 2/6, viruses 1/4, protozoa 4/6; membrane filtration baseline MF / UF-NF-RO: bacteria 2 / 3, viruses 0 / 3, protozoa 2 / 3; maximum MF / UF-NF-RO: bacteria 4 / 6, viruses 4 / 6, protozoa 6 / 6 ("Varies with membrane pore size"); intermittent slow sand bacteria 1/3, viruses 0.5/2, protozoa 2/4; SODIS bacteria 3/5+, viruses 2/4+, protozoa 2/4+; UV lamps bacteria 3/5+, viruses 2/5+, protozoa 3/5+; boiling bacteria 6/9+; sedimentation 0/0.5; flocculation + disinfection bacteria 7/9, viruses 4.5/6, protozoa 3/5 → no single household step covers all three pathogen groups at high LRV except boiling and good membranes — PRECEDENT (WHO evidence synthesis; numbers PARTIAL)
- **LW-07** GDWQ Table 7.7: chlorine "not effective against Cryptosporidium oocysts"; "turbidity should be kept below 1 NTU to support effective disinfection"; UV protozoa 4 log at "< 1–60 mJ/cm2" → chlorine-only chain leaves the protozoa gap; turbidity removal comes before any disinfectant — PARTIAL
- **LW-07** GDWQ: "dose with free chlorine at about 2 mg/l to clear water (< 10 nephelometric turbid- ity units [NTU]) and twice that (4 mg/l) to turbid water (> 10 NTU)"; "free chlorine residual of 0.2 mg/l in stored household water treated by chlorination" — PRECEDENT
- **LW-07** GDWQ: iodine "is generally not recommended for extended use unless the residual concentrations are controlled" — PRECEDENT
- **LW-08** Georgitis 1993 (n=14 trial, 7 days): "32 mg free iodine" daily → TSH "(122%)" rise; "One week of daily exposure to the iodine load from four tetraglycine hydroperiodide water-purification tablets causes mild impairment of thyroid function in humans." → iodine tablets = short emergency only; ISS-style iodine needs removal before drinking — PARTIAL
- **LW-07** GDWQ (boiling): "The recommended procedure for water treatment is to raise the temperature so that a rolling boil is achieved" → highest-LRV, simplest fallback; costs fuel/power — PRECEDENT / PARTIAL
- **LW-09** Hijnen 2006 (review): "The most UV-resistant organisms are viruses, specifically Adenoviruses, and bacterial spores."; bacteria and protozoa "<20 mJ/cm(2) for an MIC of 3 log" → UV dose must be set by viruses, not bacteria — STRONG (review of dose data)
- **LW-10** Wolf 2022 Lancet (meta-analysis, LMIC children): POU "filtration (n=23 studies; RR 0·50 [95% CI 0·41-0·60]), solar treatment (n=13; 0·63 [0·50-0·80]), and chlorination (n=25; 0·66 [0·56-0·77])" → filtration at point of use gave the biggest diarrhoea cut — STRONG
- **LW-11** Young-Rojanschi 2014 (bench columns): continuous vs intermittent biosand "Escherichia coli (3.71 log10 versus 1.67 log10), bacteriophage MS2 (2.25 log10 versus 0.85 log10)" → run sand filters continuously — PARTIAL
- **LW-12** Elliott 2015 (bench): schmutzdecke growth gives "E. coli reductions of up to 5-log10"; "virus reductions were modest and did not meet the 5- or 3-log10 World Health Organization performance targets" → sand alone is not a virus barrier — PARTIAL
- **LW-15** Tobin 1981 (lab + field): carbon filters "Standard plate count bacteria in the effluent increased steadily with time for 3 weeks"; "Pseudomonas aeruginosa was recovered from the effluents of all filters" → carbon goes BEFORE the disinfectant, never last — PARTIAL
- **LW-16** Su 2009 (lab): "Low flow rate, long stagnation period and high filter temperature were found favorable for bacterial growth inside." — PARTIAL
- **LW-02** Williamson, Wilson et al. 2023 (ISS WRS status, operating history): UPA "designed to recover 85% of the water content from the pretreated urine, though issues with urine quality encountered in 2009 required the recovery to be dropped to 75%"; catalytic reactor "limited to approximately a two year life due to leaking elastomer o-rings" → even the best-engineered chain lives on seals and pretreat chemistry — PARTIAL
- **LW-06** Carter, Wilson, Orozco 2012 (ISS WRS status): DA failure root cause "precipitation of calcium sulfate in the urine brine"; "Calcium is present in the urine primarily due to bone loss from the crew, whereas sulfate is present primarily due to the use of sulfuric acid in the urine pretr[eatment]" (quote cut at source line) → recovery % must be set by brine chemistry, not ambition — PARTIAL
- **LW-19** Perry & Kayatin 2017 (ISS siloxane fate): siloxanes "arise from diverse, pervasive sources aboard crewed spacecraft ranging from materials offgassing to volatilization from personal care products"; degradation products "such as dimethylsilanediol (DMSD) are highly soluble in water leading to a unique load challenge for water purification processes" → what you put in the AIR ends up in the WATER — PARTIAL

###### Chain comparison (own synthesis from LW-07/09/10/11/12/15, SPECULATIVE ranking)

| Chain | Covers | Consumables | Energy | Main failure | Repairable sealed? |
|---|---|---|---|---|---|
| A. Settle → slow/biosand filter → chlorine (residual ≥ 0.2 mg/L) | bacteria, protozoa (partial), viruses (by Cl) | sand (reusable), hypochlorite or salt for electrochlorination | ~none (gravity) / low (electrolyser) | Cryptosporidium passes Cl; sand ripening weeks; intermittent use halves LRV | YES: sand, gravel, barrels; Cl from salt electrolysis [S] |
| B. Pre-filter → ceramic/hollow-fibre UF → UV | bacteria, protozoa, viruses (UV dose by virus) | cartridges, UV lamps, O-rings | low (UV ~W scale per L/min) | fibre breach (silent), lamp age/sleeve fouling, no residual | PARTIAL: spares only; integrity test needed |
| C. RO → UV/Cl residual | all three + dissolved chemicals | RO membranes, pre-filters, antiscalant | medium-high (pump) | scaling/fouling; high reject water | NO: membranes cannot be made locally |
| D. Distillation (vapour compression or simple still) → polish (carbon/ion exchange) → residual | all (boiling-level) + salts | heat or compressor parts; carbon | high (heat) / medium (VCD) | carry-over, scale, volatile organics pass with vapour | PARTIAL: simple stills buildable; VCD not |
| E. Boil (fallback) | all three (6/9+) | fuel/power | high | recontamination after boiling; no residual | YES |
| ISS-type (urine → VCD; condensate+distillate → MF beds → catalytic oxidation → iodine/silver) | all + organics | MF beds, catalyst, pretreat chemicals, seals | high | seals, pumps, brine scaling, TOC breakthrough | NO without spares (LW-02, LA-25) |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST run two dissimilar strings (Prep 8 rule) where string 1 = buildable/repairable (Chain A or D-simple) and string 2 = high-LRV spares-based (Chain B or C) | LW-07, LW-10, Prep 8 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST put turbidity removal (settle/filter) before any disinfectant; target < 1 NTU, never disinfect > 5 NTU without raising dose | LW-07 | PRECEDENT / PARTIAL |
| 3 | MUST NOT rely on chlorine alone for protozoa — pair it with a ≤ 1 µm filter, UV or boiling | LW-07 | PARTIAL |
| 4 | MUST set UV dose for viruses (≥ 40 mJ/cm² class; adenovirus most resistant) not for bacteria | LW-09, LW-07 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 5 | MUST place carbon before, not after, the final disinfectant; replace or heat-sanitise carbon on a schedule | LW-15, LW-16 | PARTIAL |
| 6 | MUST NOT use iodine as the long-term drinking disinfectant; iodine tablets = ≤ 1-week emergency; if iodine/silver is used in storage, measure it | LW-07, LW-08 | PARTIAL |
| 7 | SHOULD run sand filters continuously (recirculate if demand is intermittent) | LW-11 | PARTIAL |
| 8 | SHOULD keep a residual (Cl ≥ 0.2 mg/L, or silver measured) in all stored drinking water | LW-07, LW-17 | PRECEDENT |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-water.md L95 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-potability"></a>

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

##### Prep 8 §8.E — Humidity, condensate and crop water load [T]

###### Evidence

- **LW-01** BVAD Table 4-1: cabin relative humidity 25 / 40 / 75 % (low / nominal / high); perspired vapour 0.036–1.973 kg/CM-d, respired 0.803–0.975 kg/CM-d — PRECEDENT / PARTIAL
- **LW-01** BVAD: "plants require higher relative humidity – about 75% – to avoid water stress and minimize nutrient solution usage. Such humidity levels are at the high end for crew comfort." → separate crop and crew air volumes or accept mould risk (TH-21) — PARTIAL
- **LW-18** Balistreri et al. 2013 (ISS CCAA CHX, abstract): "there have been several instances of CHX coatings becoming hydrophobic and repelling water"; "If the water carryover is severe and widespread, this behavior can result in an inability to maintain humidity levels" → condensing heat exchangers foul and lose function; plan cleaning/dry-outs — PARTIAL
- **LA-25** Brown 2026: upgraded CHX coating for "microbial control, siloxane resistance, and overall lifetime"; hoped to give "longer periods between CHX dry outs" → ISS needs periodic dry-outs today — PARTIAL
- Own arithmetic (SPECULATIVE): 16 m² wheat (O2 for one person, see -air) × 11.79 kg/m²·d ≈ 190 kg/d transpired water to condense per person-equivalent of wheat; potato 28 m² × 4.00 ≈ 110 kg/d → crop condensers are 10–40× crew condensers

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST keep crew areas 30–60% RH (inside BVAD 25–75 band; cautious against mould TH-21 and dry-air at low end) | LW-01, TH-21 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST size crop-zone condensers from transpiration tables × canopy area, with N+1 units | LW-01, LW-25 | PARTIAL |
| 3 | MUST plan scheduled condenser dry-out/clean and carry-over detection (water in ducts) | LW-18, LA-25 | PARTIAL |
| 4 | SHOULD collect condensate separately (crew vs crop) and treat both before drinking (siloxane/VOC load from air) | LW-19, LW-21 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-water.md L203 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-build"></a>

##### Prep 8 §8.F — Water BUILD checklist (pre-crisis) [T]

*Materials, tools and skills only; no costs. Derived from §8.A–8.E; SPECULATIVE where not cited.*

- **Design rules** [T]
  - Two dissimilar treatment strings, each sized for 100% of the 20 L/p/d floor; together for the 50 L/p/d plan (Prep 8 + defaults above)
  - Separate stores: raw, in-process, potable (sealed, dark, residual-dosed), contingency reserve (§8.D #2)
  - Gravity paths wherever possible (sand filter, storage) so string 1 works with power shed (Crisis 29)
  - Sample ports before and after every stage; isolation valves around every pump, bed and membrane (swap without draining loop)
  - Wetted materials: food-grade plastics, stainless/titanium with silver compatibility checked (LW-17); avoid brass/copper in silver-dosed lines
  - Keep urine, faeces, greywater and condensate streams separate until treated (-waste)
- **Materials / spares** [T]
  - String 1: clean graded sand + gravel (two full refills), drums/tanks, diffuser plates, hypochlorite stock AND a salt-brine electrochlorinator with spare electrodes
  - String 2: UF/ceramic cartridges and UV lamps + quartz sleeves (spare count = mission years × change rate × 2), RO membranes if used + antiscalant
  - Pumps: one installed + one spare per duty; peristaltic tubing (ISS PCPA tubes ruptured at ~2,185–3,500 h, LW-02); diaphragms; O-ring kits in every size used (catalytic reactor life ~2 years limited by O-rings, LW-02)
  - Activated carbon (granular) for polishing; ion-exchange resin if used
  - Still/distiller (simple solar or heat still) as third fallback
- **Tools** [T]: pipe cutters, solvent welding kit, thread seal, torque wrench, multimeter, pressure gauges, flow meters, spare check valves (ISS MCV unreliable, LW-02)
- **Test kit**: see §8.C
- **Skills**: [E] everyone: boil, chlorinate a container by dose table, read a chlorine comparator, recognise turbidity; [T] two+ people: operate/clean sand filter, change cartridges and lamps, membrane integrity check, E. coli test; [S] one+ person: water chemistry, electrochlorinator and still build, distillation/brine troubleshooting
<!-- /src -->

## OPERATE and FIX when sealed

<!-- src: life-support-water-air-waste-2026-10-09-water.md L230 | applies: Crisis 3; Crisis 6 | skip: 0 -->
<a id="src-lsww-fix"></a>

##### Crisis 3 / Crisis 6 — Water monitoring, maintenance, fault trees, degraded modes, rebuild [E/T/S]

###### Evidence (maintenance intervals from ISS history)

- **LW-02** ISS: PCPA peristaltic tube failure "after 2185 hours of operation" (2016); SN005 "over 3500 operating hours at the time of the failure (approximately 140% of predicted life)" — PARTIAL
- **LW-02** ISS: catalytic reactor ~2-year life (O-rings); upgraded demo reactor "within the first four (4) days of operations, the Demo Catalytic Reactor failed and was later removed due to an external water leak" (seal mismatch) → a spare that differs from the original is a new failure mode — PARTIAL
- **LW-02** ISS: "Reactor high pressure sensors are used to monitor the start and progression of a potential seal leak" → count repressurisation events as a leak trend — PARTIAL
- **LW-06** ISS: DA failed Oct 2009 from calcium sulfate scaling at 85% recovery → recovery dropped, then pretreat chemistry changed — PARTIAL
- **LA-23** Jones 2016: "Half or more of the Oxygen Generation Assembly problems are due to design errors and common cause failures" (applies to water-side ECLSS too, SPECULATIVE transfer) — PARTIAL

###### Monitoring schedule (SPECULATIVE, MISSION TIEBREAK — cautious end)

| Interval | Check | Who |
|---|---|---|
| Continuous | conductivity/TOC trend on product; tank levels; pump run hours | auto + [T] review daily |
| Daily | free Cl at taps; turbidity after filter; H2S strip at 1+ tap; leak walk-round | [E] |
| Weekly | E. coli (CBT) each string; flow rate per filter; UV lamp hours/intensity; sand-filter head loss | [T] |
| Monthly | membrane integrity / pressure-decay test; O-ring and hose inspection; stock count of spares | [T] |
| Per event | full test set after any repair, contamination, power loss > 24 h | [T] |

###### Fault tree — "Unsafe drinking water" (text)

```
UNSAFE DRINKING WATER
├─ Microbial positive (E. coli / H2S strip)
│  ├─ Residual low? ── Cl < 0.2 mg/L → check dose pump / electrochlorinator / stock strength → re-dose, flush lines, retest
│  ├─ Turbidity high? → sand filter breakthrough (scraped too deep / ripening) or pre-filter torn → bypass to string 2, re-ripen
│  ├─ Membrane breach? → pressure-decay fail → isolate cartridge, replace, disinfect downstream
│  ├─ UV fault? → lamp hours > rating / sleeve fouled / power dips → clean sleeve, replace lamp, boil meanwhile
│  ├─ Biofilm downstream (carbon, storage, taps)? → shock-chlorinate store and lines; replace carbon [LW-15, LW-16]
│  └─ Cross-connection with urine/greywater? → dye or conductivity trace; fix plumbing first
├─ Chemical (taste, odour, conductivity/TOC rising)
│  ├─ Adsorbent/IX bed exhausted → change bed (trend earlier next time) [LW-02]
│  ├─ VOC/siloxane load from air → check cabin air sources [LW-19, -air TCC]
│  └─ Leaching from new parts/hoses → flush; quarantine part
└─ Quantity (not enough water)
   ├─ Leak → isolate by zone valves; pressure test
   ├─ Recovery % down → brine scaling (Ca, SO4) / pump wear → descale, adjust pretreat, lower recovery target [LW-06]
   └─ Condensate down → CHX hydrophobic/fouled, fan fault → dry-out/clean [LW-18]
```

###### Decision levels (who may do what)

- [E] any adult: switch to boiled or reserve water; chlorinate by table; report; shut isolation valves
- [T] water technician: change cartridges/lamps/O-rings; re-ripen sand filter; run E. coli tests; swap pumps
- [S] specialist + second sign-off: change recovery target, change pretreat chemistry, cannibalise parts across strings, return a repaired string to potable service

###### Degraded modes (in order)

1. One string down → other string carries 20 L/p/d floor; hygiene cut first (BVAD hygiene 6.62 of 9.12 kg is the elastic part, LW-01)
2. Both high-tech strings down → string 1 (sand + chlorine) + boil drinking water
3. No power → gravity sand + chlorine stock; solar still/SODIS for drinking (WHO LRVs in §8.B)
4. No chlorine stock → electrochlorinate salt brine [S]; else boil
5. Reserve-only → draw contingency reserve; ration ≥ 5.3 L/p/d accessible for drink + food, never below (EB-27); stop all non-essential use (*revised P0-31a 2026-10-09*)

###### Rebuild from local materials [T/S] (SPECULATIVE except cited LRVs)

- Slow sand / biosand: barrel + washed fine sand + gravel underdrain; ripen ≥ 2–4 weeks; run continuously (LW-11, LW-12)
- Simple still: dark absorber + glass/plastic cover + condensate gutter (solar) or pot + condensing coil (heat); distillate needs residual before storage
- Electrochlorinator: salt brine + inert anodes (graphite or titanium MMO from spares) + DC supply; measure output with DPD before use [S]
- Ceramic pot filter: possible with clay + burn-out material + kiln, but quality uncertain → verify every batch with E. coli test (no source read on field-made ceramic LRV — gap)
<!-- /src -->

## Gaps (water)

- No published energy-per-litre figures read this pass for VCD, RO or simple stills — power budget lines (Prep 6) still need numbers.
- MELiSSA has no crewed water-closure % in the paper read (CE-05, rats); Lunar Palace 365 water-only closure % not found as a separate figure (only whole-system ">98%", LG-06).
- Field-made ceramic filter performance: no source read.
- GDWQ Table 7.8 rows were read from flattened PDF text; layout re-check against the printed table recommended before print (values re-read 2026-10-09).
- Long-term silver dosing health limits for drinking: not read this pass.
