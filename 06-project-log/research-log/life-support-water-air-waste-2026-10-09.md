# Life support — water, air and body waste: build and fix jot notes — INDEX (2026-10-09)

*Jot notes. Task t20u ("Do exhaustive research into the bare essentials that support human life including EVERYTHING they would need to know about how to build a system pre-crisis and how to fix the system when you're sealed in"), water / air / body-waste track (core of ECLSS). Split into three files because of size:*

- [`life-support-water-air-waste-2026-10-09-water.md`](life-support-water-air-waste-2026-10-09-water.md) — budget, treatment chains, potability tests, loop closure %, humidity/condensate, BUILD list, OPERATE/FIX (fault tree, degraded modes, rebuild)
- [`life-support-water-air-waste-2026-10-09-air.md`](life-support-water-air-waste-2026-10-09-air.md) — O2/CO2 rates and ranges (incl. CO2-cognition studies and critiques), O2 sources, CO2 removal, Sabatier/Bosch, trace contaminants, fire, leaks, BUILD list, OPERATE/FIX
- [`life-support-water-air-waste-2026-10-09-waste.md`](life-support-water-air-waste-2026-10-09-waste.md) — quantities, treatment options with die-off times/temperatures, gas hazards, multi-barrier reuse, BUILD list, OPERATE/FIX

*Rules followed: outcome evidence only for MUST/SHOULD/MAY; laws, WHO guideline values, NASA SMAC / NASA-STD-3001 / ISS specs and NIOSH limits = PRECEDENT ONLY; STRONG / PARTIAL / SPECULATIVE on every claim; [E]/[T]/[S] depth; MISSION TIEBREAK = survival + health and wellbeing, cautious end of range; metric first. Section blocks merged into chapters 2026-10-09 ([P0-31](../../04-decisions/register.md#p0-31); conflicts P0-31a–k). Companion food/medicine track: [`life-support-food-medicine-2026-10-09-food.md`](life-support-food-medicine-2026-10-09-food.md).*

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

# Proposed bibliography rows

*Format matches `03-research-appendix/bibliography.md`. Status = HTTP code from box curl 2026-10-09 (PubMed pages answer 203 through the proxy; abstracts were read via NCBI E-utilities = "200 (E-utilities)"). Re-cited existing IDs (no new row): EB-27, TH-20, TH-21, CE-05, CE-07, LG-03, LG-06, LG-09, NX-16, NS-01.*

| ID | Source | URL | Status | Strength | Notes |
|---|---|---|---|---|---|
| <a id="lw-01"></a>LW-01 | Ewert MK, Chen TT, Powell CD 2022, "Life Support Baseline Values and Assumptions Document", NASA/TP-2015-218570/REV2 (NTRS 20210024855) | https://ntrs.nasa.gov/citations/20210024855 | 200 | PARTIAL (design reference; ISS values = precedent) | Tables 3-31, 4-1, 4-20, 4-34, 4-81..4-83, 4-91; CO2 text, leak rate; used by all three files; same source as LP-01 |
| <a id="lw-02"></a>LW-02 | Williamson J, Wilson JP, Robinson K, Luong H et al. 2023, "Status of ISS Water Management and Recovery", ICES-2023-097 (NTRS 20230006217) | https://ntrs.nasa.gov/citations/20230006217 | 200 | PARTIAL | UPA 85→75/70% (2009), catalytic reactor ~2-y life, PCPA tube life, 818 L reserve, Sabatier off since 2017 |
| <a id="lw-03"></a>LW-03 | NASA 2023 (20 Jun), "NASA Achieves Water Recovery Milestone on International Space Station" | https://www.nasa.gov/missions/station/iss-research/nasa-achieves-water-recovery-milestone-on-international-space-station/ | 200 | PARTIAL | 93–94% before BPA; 98% with BPA |
| <a id="lw-04"></a>LW-04 | Boyce SP, Pasadilla P, Tewes P, Joyce CJ, Wilson JP, Williamson J, Toon K 2023, "Brine Processor Assembly: A Year of Successful Operation on the International Space Station", ICES-2023-292 | https://ttu-ir.tdl.org/items/94ef8a56-6050-43ab-af9b-9b89ba02fafa | 200 | PARTIAL | >80% of water from 21.8 L brine / 26 days; ~400 L recovered |
| <a id="lw-05"></a>LW-05 | Aponte-Mendez N, Williamson J, Richeson J 2026, "Brine Processor Assembly Ground Testing for ISS Contingency Planning and Exploration Reliability Assessments", ICES 2026 (NTRS 20260003387) | https://ntrs.nasa.gov/citations/20260003387 | 200 | PARTIAL | Bladder reuse 95.4%→80.0% |
| <a id="lw-06"></a>LW-06 | Carter L, Wilson LL, Orozco N 2012, "Status of ISS Water Management and Recovery", AIAA/ICES 2012 (NTRS 20120016427) | https://ntrs.nasa.gov/citations/20120016427 | 200 | PARTIAL | DA failure Oct 2009 from calcium sulfate (bone-loss Ca + sulfuric pretreat) |
| <a id="lw-07"></a>LW-07 | WHO 2022, *Guidelines for drinking-water quality*, 4th ed. incorporating the 1st and 2nd addenda, ISBN 978-92-4-004506-4 | https://iris.who.int/server/api/core/bitstreams/69c17edd-ee26-425b-9d34-33799377e886/content | 200 | PRECEDENT (LRV tables = PARTIAL evidence synthesis) | Tables 7.7, 7.8, 7.10; chlorine dosing; iodine; boiling |
| <a id="lw-08"></a>LW-08 | Georgitis WJ, McDermott MT, Kidd GS 1993, "An iodine load from water-purification tablets alters thyroid function in humans", *Mil Med* 158(12):794–7, PMID 8108021 | https://pubmed.ncbi.nlm.nih.gov/8108021/ | 200 (E-utilities) | PARTIAL | n=14, 7 days, TSH +122% |
| <a id="lw-09"></a>LW-09 | Hijnen WA, Beerendonk EF, Medema GJ 2006, "Inactivation credit of UV radiation for viruses, bacteria and protozoan (oo)cysts in water: a review", *Water Res* 40(1):3–22, PMID 16386286 | https://pubmed.ncbi.nlm.nih.gov/16386286/ | 200 (E-utilities) | STRONG | Adenovirus/spores most UV-resistant |
| <a id="lw-10"></a>LW-10 | Wolf J, Hubbard S, Brauer M et al. 2022, "Effectiveness of interventions to improve drinking water, sanitation, and handwashing with soap on risk of diarrhoeal disease in children in LMICs", *Lancet* 400:48–59, PMID 35780792 | https://pubmed.ncbi.nlm.nih.gov/35780792/ | 200 (E-utilities) | STRONG | POU filtration RR 0.50 |
| <a id="lw-11"></a>LW-11 | Young-Rojanschi C, Madramootoo C 2014, "Intermittent versus continuous operation of biosand filters", *Water Res* 49:1–10, PMID 24316177 | https://pubmed.ncbi.nlm.nih.gov/24316177/ | 200 (E-utilities) | PARTIAL | Continuous > intermittent |
| <a id="lw-12"></a>LW-12 | Elliott M, Stauber CE, DiGiano FA, Fabiszewski de Aceituno A, Sobsey MD 2015, "Investigation of E. coli and Virus Reductions Using Replicate, Bench-Scale Biosand Filter Columns and Two Filter Media", *IJERPH* 12(9):10276–99, PMID 26308036 | https://pubmed.ncbi.nlm.nih.gov/26308036/ | 200 (E-utilities) | PARTIAL | Up to 5 log E. coli; viruses modest |
| <a id="lw-13"></a>LW-13 | Wang A, McMahan L, Rutstein S, Stauber C, Reyes J, Sobsey MD 2017, "Household Microbial Water Quality Testing in a Peruvian DHS: Evaluation of the Compartment Bag Test for E. coli", *Am J Trop Med Hyg* 96(4):970–5, PMID 28500818 | https://pubmed.ncbi.nlm.nih.gov/28500818/ | 200 (E-utilities) | PARTIAL–STRONG | Field CBT = lab |
| <a id="lw-14"></a>LW-14 | Khush RS, Arnold BF, Srikanth P et al. 2013, "H2S as an indicator of water supply vulnerability and health risk in low-resource settings: a prospective cohort study", *Am J Trop Med Hyg* 89(2):251–9, PMID 23716404 | https://pubmed.ncbi.nlm.nih.gov/23716404/ | 200 (E-utilities) | PARTIAL | H2S strip ~ total coliforms (R² 0.87); no indicator predicted diarrhoea |
| <a id="lw-15"></a>LW-15 | Tobin RS, Smith DK, Lindsay JA 1981, "Effects of activated carbon and bacteriostatic filters on microbiological quality of drinking water", *Appl Environ Microbiol* 41(3):646–51, PMID 6784673 | https://pubmed.ncbi.nlm.nih.gov/6784673/ | 200 (E-utilities) | PARTIAL | Bacterial growth on carbon filters |
| <a id="lw-16"></a>LW-16 | Su F, Luo M, Zhang F, Li P, Lou K, Xing X 2009, "Performance of microbiological control by a point-of-use filter system for drinking water purification", *J Environ Sci (China)* 21(9):1237–46, PMID 19999972 | https://pubmed.ncbi.nlm.nih.gov/19999972/ | 200 (E-utilities) | PARTIAL | Low flow/stagnation/heat → biofilm |
| <a id="lw-17"></a>LW-17 | Garcia Fernandez RE, Adam N, Callahan M 2025, "Extended Study on the Material Compatibility of Coated Metals and Silver Biocide…", ICES-2025-3 (NTRS 20250003896) | https://ntrs.nasa.gov/citations/20250003896 | 200 | PARTIAL | Silver depletion by metal surfaces; coatings hold 200–400 ppb at 52 weeks |
| <a id="lw-18"></a>LW-18 | Balistreri SF, Steele JW, Caron ME, Laliberte YJ, Shaw LA 2013, "ISS Common Cabin Air Assembly Condensing Heat Exchanger Hydrophilic Coating Operation, Recovery, and Lessons Learned" (NTRS 20130000766, abstract) | https://ntrs.nasa.gov/citations/20130000766 | 200 | PARTIAL (abstract only) | CHX coatings turning hydrophobic → carry-over |
| <a id="lw-19"></a>LW-19 | Perry JL, Kayatin MJ 2017, "The Incidence and Fate of Volatile Methyl Siloxanes in a Crewed Spacecraft Cabin", ICES 2017 (NTRS 20170010355) | https://ntrs.nasa.gov/citations/20170010355 | 200 | PARTIAL | Siloxanes → DMSD water load |
| <a id="lw-20"></a>LW-20 | Dong C, Fu Y, Xie B, Wang M, Liu H 2017, "Element Cycling and Energy Flux Responses in Ecosystem Simulations Conducted at the Chinese Lunar Palace-1", *Astrobiology* 17(1):78–86, PMID 28068148 | https://pubmed.ncbi.nlm.nih.gov/28068148/ | 200 (E-utilities) | PARTIAL | >99% plant water via transpiration |
| <a id="lw-21"></a>LW-21 | Zhao T, Liu G, Liu D, Yi Y, Xie B, Liu H 2022, "Water recycle system in an artificial closed ecosystem — Lunar Palace 1: treatment performance and microbial evolution", *Sci Total Environ* 806:151370, PMID 34728198 | https://pubmed.ncbi.nlm.nih.gov/34728198/ | 200 (E-utilities) | PARTIAL | LP365 370-day MBAR; condensate met drinking standard |
| <a id="lw-22"></a>LW-22 | Gitelson II, Terskov IA, Kovrov BG et al. 1989, "Long-term experiments on man's stay in biological life-support system", *Adv Space Res* 9(8):65–71, PMID 11537393 | https://pubmed.ncbi.nlm.nih.gov/11537393/ | 200 (E-utilities) | PARTIAL | BIOS-3: water and gas fully closed; total closure 91% |
| <a id="lw-23"></a>LW-23 | Manukovsky NS, Kovalev VS, Somova LA, Gurevich YL, Sadovsky MG 2005, "Material balance and diet in bioregenerative life support systems: connection with coefficient of closure", *Adv Space Res* 35(9):1563–9, PMID 16175682 | https://pubmed.ncbi.nlm.nih.gov/16175682/ | 200 (E-utilities) | PARTIAL | BIOS-3 closure 66.2%; nitrogen balance |
| <a id="lw-24"></a>LW-24 | Fu Y, Li L, Xie B et al. 2016, "How to Establish a Bioregenerative Life Support System for Long-Term Crewed Missions to the Moon or Mars", *Astrobiology* 16(12):925–36, PMID 27912029 | https://pubmed.ncbi.nlm.nih.gov/27912029/ | 200 (E-utilities) | PARTIAL | LP1 105 d: O2 and water recycled; 55% food; same source as LF-07 |
| <a id="lw-25"></a>LW-25 | Wheeler RM, Mackowiak CL, Stutte GW et al. 1996, "NASA's Biomass Production Chamber: a testbed for bioregenerative life support studies", *Adv Space Res* 18(4–5):215–24, PMID 11538800 | https://pubmed.ncbi.nlm.nih.gov/11538800/ | 200 (E-utilities) | PARTIAL | 1200 d; 540 kg O2; 94,700 kg condensate |
# Proposed bibliography rows (2)

| ID | Source | URL | Status | Strength | Notes |
|---|---|---|---|---|---|
| <a id="la-01"></a>LA-01 | Law J, Van Baalen M, Foy M et al. 2014, "Relationship between carbon dioxide levels and reported headaches on the International Space Station", *J Occup Environ Med* 56(5):477–83, PMID 24806559 | https://pubmed.ncbi.nlm.nih.gov/24806559/ | 200 (E-utilities) | PARTIAL | Odds ×2 per mmHg; < 2.5 mmHg for < 1% headache |
| <a id="la-02"></a>LA-02 | Satish U, Mendell MJ, Shekhar K et al. 2012, "Is CO2 an indoor pollutant?…", *Environ Health Perspect* 120(12):1671–7, PMID 23008272 | https://pubmed.ncbi.nlm.nih.gov/23008272/ | 200 (E-utilities) | PARTIAL | n=22; decrements at 1,000 ppm; "Confirmation … needed" |
| <a id="la-03"></a>LA-03 | Allen JG, MacNaughton P, Satish U et al. 2016, "Associations of Cognitive Function Scores with Carbon Dioxide, Ventilation, and Volatile Organic Compound Exposures in Office Workers…", *Environ Health Perspect* 124(6):805–12, PMID 26502459 | https://pubmed.ncbi.nlm.nih.gov/26502459/ | 200 (E-utilities) | PARTIAL | VOCs and CO2 independently associated |
| <a id="la-04"></a>LA-04 | Zhang X, Wargocki P, Lian Z, Thyregod C 2017, "Effects of exposure to carbon dioxide and bioeffluents…", *Indoor Air* 27(1):47–64, PMID 26825447 | https://pubmed.ncbi.nlm.nih.gov/26825447/ | 200 (E-utilities) | PARTIAL | Pure CO2 no effect; bioeffluents at 3,000 ppm did |
| <a id="la-05"></a>LA-05 | Scully RR, Basner M, Nasrini J et al. 2019, "Effects of acute exposures to carbon dioxide on decision making and cognition in astronaut-like subjects", *NPJ Microgravity* 5:17, PMID 31240239 | https://pubmed.ncbi.nlm.nih.gov/31240239/ | 200 (E-utilities) | PARTIAL | No dose-response 600–5000 ppm |
| <a id="la-06"></a>LA-06 | Du B, Tandoc MC, Mack ML, Siegel JA 2020, "Indoor CO2 concentrations and cognitive function: A critical review", *Indoor Air* 30(6):1067–82, PMID 32557862 | https://pubmed.ncbi.nlm.nih.gov/32557862/ | 200 (E-utilities) | PARTIAL–STRONG | 37 studies |
| <a id="la-07"></a>LA-07 | Rodeheffer CD, Chabal S, Clarke JM, Fothergill DM 2018, "Acute Exposure to Low-to-Moderate Carbon Dioxide Levels and Submariner Decision Making", *Aerosp Med Hum Perform* 89(6):520–5, PMID 29789085 | https://pubmed.ncbi.nlm.nih.gov/29789085/ | 200 (E-utilities) | PARTIAL | n=36; no effect up to 15,000 ppm |
| <a id="la-08"></a>LA-08 | Bloomfield PM, Connell CJW, Shaw DM et al. 2026, "Systematic review and meta-analysis of acute hypoxia and cognition…", *Neurosci Biobehav Rev* 184:106603, PMID 41672258 | https://pubmed.ncbi.nlm.nih.gov/41672258/ | 200 (E-utilities) | STRONG (acute) | g −0.48; normobaric worse |
| <a id="la-09"></a>LA-09 | James JT, Meyers VE, Sipes W, Scully RR 2011, "Crew Health and Performance Improvements with Reduced Carbon Dioxide Levels and the Resource Impact to Accomplish Those Reductions", AIAA/ICES (NTRS 20100039645) | https://ntrs.nasa.gov/citations/20100039645 | 200 | PARTIAL | CDRA 900 W; bed life < 2 y (zeolite dust) |
| <a id="la-10"></a>LA-10 | Cole R, Wear M, Young M, Cobel C et al. 2017, "Relationship Between Carbon Dioxide Levels and Reported Congestion and Headaches on the ISS", AsMA abstract (NTRS 20160012725) | https://ntrs.nasa.gov/citations/20160012725 | 200 | PARTIAL (abstract) | < 1.5 mmHg for < 1% congestion |
| <a id="la-11"></a>LA-11 | Barta DJ, Stanley C, Lange K, Roohi SN et al. 2020, "Improving the Recovery of Oxygen from Carbon Dioxide", 43rd COSPAR (presentation; NTRS 20205009884) | https://ntrs.nasa.gov/citations/20205009884 | 200 | PARTIAL | Sabatier ~50%; Bosch ~100% + catalyst |
| <a id="la-12"></a>LA-12 | Perry JL 2017, "Trace Contaminant Control During the International Space Station's On-Orbit Assembly and Outfitting", NASA/TP-2017-219689 (NTRS 20170012333) | https://ntrs.nasa.gov/citations/20170012333 | 200 | PARTIAL | Offgassing decays (>60% materials); methanol −90% |
| <a id="la-13"></a>LA-13 | Ryder V 2022, *Spacecraft Maximum Allowable Concentrations for Airborne Contaminants*, JSC-20584 Rev B (NTRS 20230001817) | https://ntrs.nasa.gov/citations/20230001817 | 200 | PRECEDENT | CO, NH3, HCHO, H2, alkanes 10% LEL; CO2 SMACs deleted |
| <a id="la-14"></a>LA-14 | Hirsch D, Williams J, Beeson H 2006, "Pressure Effects on Oxygen Concentration Flammability Thresholds of Materials for Aerospace Applications" (NTRS 20070005041) | https://ntrs.nasa.gov/citations/20070005041 | 200 | PARTIAL | Thresholds ~linear in total pressure |
| <a id="la-15"></a>LA-15 | Haug RD, Myers DA, Tanzar GF 1967, "Improved chlorate candle provides concentrated oxygen source", NASA Tech Brief 67-10095 (NTRS 19670000095) | https://ntrs.nasa.gov/citations/19670000095 | 200 | PARTIAL | Recipe; 99+% O2 |
| <a id="la-16"></a>LA-16 | NASA History 2022, "25 Years Ago: Fire Aboard Space Station Mir" | https://www.nasa.gov/history/25-years-ago-fire-aboard-space-station-mir/ | 200 | PARTIAL | 2,500 uses then fire; latex glove contamination |
| <a id="la-17"></a>LA-17 | Skinner K, Emery M 2002, "Fire In Space — What Do You Do?", System Safety Society preprint (NTRS 20030068062) | https://ntrs.nasa.gov/citations/20030068062 | 200 | PARTIAL | Crew quotes; failed respirator |
| <a id="la-18"></a>LA-18 | NASA Engineering and Safety Center, Technical Bulletin 09-05, "Self-Contained Oxygen Generator: Effects of Organic Contamination, Briquette Fracturing, Pressure Containment, and Variations in Chemical Composition" (NESC 07-051-E) | https://www.nasa.gov/wp-content/uploads/2015/04/nesctechbulscog09-05final.pdf | 200 | PARTIAL–STRONG | Oil contamination, iron hot spots, venting; US Navy open containment |
| <a id="la-19"></a>LA-19 | NASA Lessons Learned (LLIS) lesson 1143, "ISS Program/Solid Fuel Oxygen Generator (SFOG) Utilization" | https://llis.nasa.gov/lesson/1143 | 200 (script-rendered; text not retrievable) | PRECEDENT — NOT quote-verified | Content seen only in a search extract; spaceref mirror 410; **NOT quote-verified** (page script-rendered); not counted as verified; not used as the sole support of any default |
| <a id="la-20"></a>LA-20 | UK Ministry of Defence 2008, press release on HMS Tireless Board of Inquiry (wired-gov mirror) | https://www.wired-gov.net/wg/wg-news-1.nsf/0/EE7AA5BE508462CC80257466004C4B98?OpenDocument | 200 | PARTIAL | Oil contamination; SCOG emergency-only; 35 recommendations |
| <a id="la-21"></a>LA-21 | Johnson CW 2009, "Degraded modes" paper (Univ. Glasgow, JWSSC 2009) — HMS Tireless section | https://www.dcs.gla.ac.uk/~johnson/papers/JWSSC2009/Degraded_Modes.pdf | 200 | PARTIAL | Electrolysers tripped (ice in H2 piping) → routine SCOG use |
| <a id="la-22"></a>LA-22 | Jones HW 2014, "Reliability Growth in Space Life Support Systems", ICES 2014 (NTRS 20140011165) | https://ntrs.nasa.gov/citations/20140011165 | 200 | PARTIAL | ISS failure rate constant; CDRA slightly worsening |
| <a id="la-23"></a>LA-23 | Jones HW 2016, "We Can't Count on Repairing All Failures Going to Mars", ICES 2016 (NTRS 20190004915) | https://ntrs.nasa.gov/citations/20190004915 | 200 | PARTIAL | OGA 100 events 2009–14; ≥50% common cause |
| <a id="la-24"></a>LA-24 | Jones HW 2017, "Developing Reliable Life Support for Mars", ICES 2017 (NTRS 20170010347) | https://ntrs.nasa.gov/citations/20170010347 | 200 | PARTIAL | System MTBF ~1,000 h (42 days) |
| <a id="la-25"></a>LA-25 | Brown CA, Toon KP, Hornyak DM, Premer A et al. 2026, "International Space Station as a Testbed for Exploration ECLSS: 2026 Status", ICES 2026 (NTRS 20260003280) | https://ntrs.nasa.gov/citations/20260003280 | 200 | PARTIAL | Charcoal 4.25 y; TAS/FBCO2/UWMS failures; spare-pump design-data error; BPA 1.3 L/d |
| <a id="la-26"></a>LA-26 | Takada K, Hornyak D, Garr J, Van Keuren S et al. 2023, "Status of the Advanced Oxygen Generation Assembly", ICES 2023 (NTRS 20230008013) | https://ntrs.nasa.gov/citations/20230008013 | 200 | PARTIAL | Stack, H2 dome, H2 sensors, DI bed redesign |
| <a id="la-27"></a>LA-27 | LeBlanc JC 1970, "Apollo 13 LiOH canister breakthrough test", NASA TM (NTRS 19720021432) | https://ntrs.nasa.gov/citations/19720021432 | 200 | PARTIAL (title-level only; OCR unreadable) | Improvised canister tested on ground; **NOT quote-verified** (title-level only; OCR unreadable); not counted as verified |
| <a id="la-28"></a>LA-28 | NASA 2026, "International life support" history feature (PDF, nasa.gov uploads 2026/03) | https://www.nasa.gov/wp-content/uploads/2026/03/international-life-support.pdf | 200 | PARTIAL | Candle ≈ 1 L lithium perchlorate ≈ 1 crew-day; fire-resistant screen |
# Proposed bibliography rows (3)

| ID | Source | URL | Status | Strength | Notes |
|---|---|---|---|---|---|
| <a id="lx-01"></a>LX-01 | Musaazi IG, McLoughlin S, Murphy HM et al. 2023, "A systematic review and meta-analysis of pathogen reduction in onsite sanitation systems", *Water Res X* 18:100171, PMID 37250291 | https://pubmed.ncbi.nlm.nih.gov/37250291/ | 200 (E-utilities) | STRONG | T99: bacteria 4.8 d, viruses 29 d, protozoa >341 d, Ascaris 429 d |
| <a id="lx-02"></a>LX-02 | Pecson BM, Barrios JA, Jiménez BE, Nelson KL 2007, "The effects of temperature, pH, and ammonia concentration on the inactivation of Ascaris eggs in sewage sludge", *Water Res* 41(13):2893–902, PMID 17524448 | https://pubmed.ncbi.nlm.nih.gov/17524448/ | 200 (E-utilities) | PARTIAL–STRONG | 50 °C dominant; 20 °C ~nothing in 80 d |
| <a id="lx-03"></a>LX-03 | Fidjeland J, Nordin A, Pecson BM, Nelson KL, Vinnerås B 2015, "Modeling the inactivation of ascaris eggs as a function of ammonia concentration and temperature", *Water Res* 83:153–60, PMID 26143272 | https://pubmed.ncbi.nlm.nih.gov/26143272/ | 200 (E-utilities) | PARTIAL | 10× faster per +16 °C |
| <a id="lx-04"></a>LX-04 | Vinnerås B, Nordin A, Niwagaba C, Nyberg K 2008, "Inactivation of bacteria and viruses in human urine depending on temperature and dilution rate", *Water Res* 42(15):4067–74, PMID 18718625 | https://pubmed.ncbi.nlm.nih.gov/18718625/ | 200 (E-utilities) | PARTIAL–STRONG | < 20 °C viruses persist; 6 mo ≥ 20 °C safe |
| <a id="lx-05"></a>LX-05 | Hill GB, Baldwin SA 2012, "Vermicomposting toilets, an alternative to latrine style microbial composting toilets…", *Waste Manag* 32(10):1811–20, PMID 22658870 | https://pubmed.ncbi.nlm.nih.gov/22658870/ | 200 (E-utilities) | PARTIAL | Latrine composting no proven pathogen reduction |
| <a id="lx-06"></a>LX-06 | Piceno YM, Pecora-Black G, Kramer S et al. 2017, "Bacterial community structure transformed after thermophilically composting human waste in Haiti", *PLoS One* 12(6):e0177626, PMID 28570610 | https://pubmed.ncbi.nlm.nih.gov/28570610/ | 200 (E-utilities) | PARTIAL | C. tetani survived |
| <a id="lx-07"></a>LX-07 | Cabirol N, Rojas Oropeza M, Noyola A 2002, "Removal of helminth eggs and fecal coliforms by anaerobic thermophilic sludge digestion", *Water Sci Technol* 45(10):269–74, PMID 12188556 | https://pubmed.ncbi.nlm.nih.gov/12188556/ | 200 (E-utilities) | PARTIAL | 0.28 eggs/gTS at 20 d HRT |
| <a id="lx-08"></a>LX-08 | Hallam DM, Liao J, Choi K 2012, "Manure pit injuries: Rare, deadly, and preventable", *J Emerg Trauma Shock* 5(3):253–6, PMID 22988406 | https://pubmed.ncbi.nlm.nih.gov/22988406/ | 200 (E-utilities) | PARTIAL | Rescuer death pattern |
| <a id="lx-09"></a>LX-09 | Guidotti TL 1996, "Hydrogen sulphide", *Occup Med (Lond)* 46(5):367–71, PMID 8918153 | https://pubmed.ncbi.nlm.nih.gov/8918153/ | 200 (E-utilities) | STRONG | Olfactory paralysis; knockdown |
| <a id="lx-10"></a>LX-10 | Guidotti TL 2010, "Hydrogen sulfide: advances in understanding human toxicity", *Int J Toxicol* 29(6):569–81, PMID 21076123 | https://pubmed.ncbi.nlm.nih.gov/21076123/ | 200 (E-utilities) | PARTIAL–STRONG | Review |
| <a id="lx-11"></a>LX-11 | WHO 2006, *Guidelines for the safe use of wastewater, excreta and greywater*, Vol. 4: Excreta and greywater use in agriculture | https://iris.who.int/server/api/core/bitstreams/aac72370-9562-4545-92c7-19a2d03370c8/content | 200 | PRECEDENT (used as evidence review) | Scanned PDF, OCR'd on box; Tables 4.2–4.6 |
| <a id="lx-12"></a>LX-12 | Manga M, Muoghalu CC 2024, "Greenhouse gas emissions from on-site sanitation systems: A systematic review and meta-analysis…", *J Environ Manage* 357:120736, PMID 38574706 | https://pubmed.ncbi.nlm.nih.gov/38574706/ | 200 (E-utilities) | PARTIAL | Pit latrine CH4 0.77–20.30 g/cap/d |
| <a id="lx-13"></a>LX-13 | Mutegoa E, Sahini MG 2023, "Approaches to mitigation of hydrogen sulfide during anaerobic digestion process — A review", *Heliyon* 9(9):e19768, PMID 37809492 (PMC10559078) | https://pmc.ncbi.nlm.nih.gov/articles/PMC10559078/ | 200 | PARTIAL | H2S corrosion; microaeration |
| <a id="lx-14"></a>LX-14 | NIOSH Pocket Guide to Chemical Hazards — Hydrogen sulfide | https://www.cdc.gov/niosh/npg/npgd0337.html | 200 via WebFetch; 403 to box curl | PRECEDENT | IDLH 100 ppm; smell fatigues |
| <a id="lx-15"></a>LX-15 | PubChem, Methane (CID 297), Flammable Limits | https://pubchem.ncbi.nlm.nih.gov/compound/297 | 200 | PARTIAL (reference data) | LFL 5.3%, UFL 14.0% |
| <a id="lx-16"></a>LX-16 | Parodi J, Trieu S, Young J, Pace G et al. 2020, "Performances of the Heat Melt Compactor System in Various Operational Scenarios", ICES-2020-326 (NTRS 20205004360) | https://ntrs.nasa.gov/citations/20205004360 | 200 | PARTIAL | ~1 kg trash/astronaut/day; sterilised tile |
| <a id="lx-17"></a>LX-17 | Young J, Trieu S, Parodi J, Richardson TMJ et al. 2020, "Gas Effluent Analysis of the Heat Melt Compactor", ICES-2020-374 (NTRS 20205004359) | https://ntrs.nasa.gov/citations/20205004359 | 200 | PARTIAL | Acrolein, CS2, NH3 off-gas |
| <a id="lx-18"></a>LX-18 | McKinley M, Borrego M, Broyan JL Jr 2022, "NASA Universal Waste Management System and Toilet Integration Hardware Operations on ISS – Issues, Modifications and Accomplishments", ICES-2022-073 (NTRS 20220005710) | https://ntrs.nasa.gov/citations/20220005710 | 200 | PARTIAL | Pretreat balance; fan seized; odour filter short |
| <a id="lx-19"></a>LX-19 | Chen TT, Ewert MK, Olson JA 2023, "Benefits of Trash-to-Gas Versus Jettison of Waste Via Trash-Lock for Mars Transit", ICES-2023-047 (NTRS 20230000658) | https://ntrs.nasa.gov/citations/20230000658 | 200 | PARTIAL | Combustion/steam reforming vs pyrolysis |

# Proposed placement

| Item | Chapter § | Tag |
|---|---|---|
| Water budget per person + defaults | Prep 8 new §8.A | [E/T] |
| Treatment chain table + defaults | Prep 8 new §8.B (extends existing dual-string rule) | [T/S] |
| Potability targets, test kit | Prep 8 new §8.C; Prep 28 checklist line | [E/T] |
| Loop closure %, loss list, make-up | Prep 8 new §8.D; Prep 23 reserves cross-ref (water reserve sizing) | [T/S] |
| Humidity/condensate/crop water load | Prep 8 new §8.E; Prep 7 cross-ref; Prep 9 (food) crop area cross-ref; Prep 10 mould (TH-21) | [T] |
| Water BUILD checklist | Prep 8 new §8.F; Prep 28 master checklist; Prep 33 (skills) | [T] |
| Water OPERATE/FIX: schedule, fault tree, decision levels, degraded modes, rebuild | Crisis 3 new subsection; Crisis 6 (contamination) line; Crisis 29 power-shed line | [E/T/S] |
| O2/CO2 rates and ranges incl. CO2-cognition critique | Prep 7 new §7.A (extends §7.1–7.2) | [E/T] |
| O2 source comparison, candle rules | Prep 7 new §7.B; Crisis 2 §2.1 fire line | [T/S] |
| CO2 removal comparison, lime fallback | Prep 7 new §7.C | [T/S] |
| Sabatier/Bosch arithmetic | Prep 7 new §7.D; Prep 6 power cross-ref | [S] |
| Trace contaminants, SMAC precedent, offgassing bake-out | Prep 7 new §7.E; Prep 4 (layout/materials) line; Prep 5 (construction materials) line | [T/S] |
| Fire + O2-generator hazards | Prep 7 new §7.F; Crisis 2 §2.1 | [E/T] |
| Pressure and leaks | Prep 7 new §7.G; LG-09 cross-ref | [T] |
| Air BUILD checklist | Prep 7 new §7.H; Prep 28; Prep 33 | [T] |
| Air OPERATE/FIX: intervals, CO2 and O2 fault trees, degraded modes, rebuild | Crisis 3 new subsection; Crisis 29 power-shed ordering | [E/T/S] |
| Waste quantities | Prep 10 new §10.A | [E/T] |
| Waste treatment comparison with die-off times | Prep 10 new §10.B; Prep 30 (nutrient return) cross-ref | [T/S] |
| Waste gas hazards, confined-space rule | Prep 10 new §10.C; Prep 7 TCC cross-ref; Crisis 3 casualty (H2S rescue) line | [E/T] |
| Multi-barrier reuse on crops | Prep 10 new §10.D; Prep 30 §30.x; Prep 9 (food) cross-ref | [E/T] |
| Waste BUILD checklist | Prep 10 new §10.E; Prep 28; Prep 12 (tetanus immunisation) line | [T] |
| Waste OPERATE/FIX | Crisis 3 / Crisis 6 new subsection; Crisis 30 (outbreak surge) line | [E/T] |
| Reliability (MTBF ~42 days; common-cause; verify spares) | Prep 11 (maintenance/spares) or Prep 31 (reliability) cross-ref lines; Prep 23 spares | [T/S] |

## Quote check

- Script check 2026-10-09 (`/workspace/lsdraft/qcheck.py`): every quoted string in Evidence bullets of the three split files (198 quote segments, 0 unmatched) was found verbatim (case, whitespace, punctuation and dash/quote-mark normalised) in saved source text in the box scratch folder `/workspace/ls-src` (NTRS PDFs via pdftotext, PubMed abstracts via NCBI E-utilities, WHO IRIS PDFs via the IRIS bitstream API, web pages via curl/WebFetch). WHO 2006 Vol 4 is a scanned PDF and was OCR'd with tesseract; its quotes were checked against the OCR text and only clean passages were quoted.
- Not quote-verified: LA-19 (LLIS page script-rendered); LA-27 (Apollo 13 OCR unreadable — title-level only). Own arithmetic is marked SPECULATIVE and is not a quote.

## Blocked or partial sources

- NASA LLIS lesson 1143: page returns 200 but content is script-rendered (no text via curl, WebFetch or the /api path); spaceref mirror returns 410; Wayback 403 → LA-19 kept as unverified precedent; substance carried by LA-18 (NESC) and LA-28.
- NIOSH Pocket Guide pages (H2S, CO, NH3, ozone): 403 to box curl; H2S read via WebFetch (saved); CO, NH3, ozone not read.
- BBC HMS Tireless page: fetch hung (not used; MoD + Glasgow sources used instead).
- NTRS abstract-only records: CDRA 2013 status, UPA precipitation 2017, CHX 2013 (LW-18 abstract used), ECLSS 2013, microbial anomalies 2010.
- WHO IRIS handle/bitstream web URLs return HTML/403; IRIS REST API bitstream URLs work (used in LW-07, LX-11).
- Apollo 13 LiOH test document (NTRS 19720021432): scan OCR unreadable.

## Remaining gaps (all three systems)

- Energy per litre for VCD, RO and simple stills, and heat-drying energy per kg faeces — no source read; Prep 6 power budget lines still open.
- No sourced upper O2 % limit at normal pressure for fire; no hypoxic fire-prevention evidence found.
- Long-run (≥ 1 year) water-only closure % for a bioregenerative system not found (LP365 gives whole-system ">98%" only); MELiSSA has no crewed water figure (rats).
- Algae O2 per m², field-made ceramic filter LRV, helminth-egg field testing, ozone hazard from UV/ionisers, silver drinking-water health limits — not read.
- Chemistry quantities (LiOH, lime, chlorate, Sabatier/Bosch, CH4 accumulation) are own stoichiometry, labelled SPECULATIVE.
