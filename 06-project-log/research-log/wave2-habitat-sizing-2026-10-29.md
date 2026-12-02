# Wave 2 — Habitat sizing (2026-10-29)

Scope: Q1–Q9 and Q42–Q44 only. Quotes are from pages opened this pass. Existing IDs are re-cited (LP-, LF-, LW-, LA-). New IDs start at SZ-01 (no SZ- row was in the bibliography). Numbers already verified in the life-support logs are not treated as new results: P0-31c ≈25 kW/person food light (MISSION TIEBREAK); LP-01 station ECLSS 5.31 kW and TCS 8.72 kW; LA-09 CDRA ≈900 W; LF-03 Lunar Palace 365 73% dry food; LF-04 Biosphere 2 2000 m² and about 80% of nutritional needs. No pre-seal whole-diet LED trial was opened, so the 25 kW planning value is not replaced.

## Q1. Edible dry mass and kcal per kWh of modern LED light for a complete diet

**Answer.** Not found for a complete diet. No opened page reports grams of edible dry mass, or kcal, per kWh of modern LED light for a whole diet rather than one crop. Lunar Palace 365 states lamp photon flux, not electrical kWh (LF-03). The planning value stays the cautious end already on file, ≈25 kW continuous per person, and stays a MISSION TIEBREAK until a pre-seal trial measures site yield per kWh. That trial would be the only STRONG measurement.

Queries opened or searched, with no complete-diet g edible dry/kWh or kcal/kWh returned: "NASA BVAD LED edible biomass grams per kWh"; "Lunar Palace 365" electricity or kWh on the bioRxiv full text; Kusuma, Bugbee, MELiSSA, complete diet, LED, kWh. Single-crop LED papers turned up in search (lettuce energy per gram) and were not opened, so their numbers are not used.

<!-- src: wave2-habitat-sizing-2026-10-29.md L11 | applies: Prep 6; Prep 9 | skip: 0 -->
- **LF-03** "For plant cabin I, the lighting was continuous (24/0 h light/dark), with the light intensity of 300-800 μmol m −2 s −1 . For plant cabin II, the light cycle was 12/12 h light/dark" (Fu et al. 2021, bioRxiv 2021.01.12.426282, §2.3, page opened 2026-10-29). — PARTIAL. Transfer: photon flux is not watt-hours, so this run does not replace the 25 kW food-light tiebreak.
<!-- /src -->

**Transfer limit.** Do not convert a one-crop lamp trial, or an old-lamp biomass range already in LP-01, into a complete-diet kWh figure.

**no rule change.** P0-31c stands: fully lamp-grown diet ≈2–26 kW continuous per person; planning value ≈25 kW/person (cautious end) until a pre-seal trial measures site yield per kWh. MISSION TIEBREAK.

## Q2. Keep-alive power per person excluding food light

**Answer.** No new measured per-person total for air + water + thermal + controls was opened. The station aggregate already in LP-01 is not repeated and is not replaced. A 2018 exergy paper lists subsystem power, but the opened text says the inputs were taken from literature and the electrolyzer power was calculated, so that table is not a flight measurement and is not a per-person keep-alive budget. Assembly watts in Q3 are not a per-person sum.

<!-- src: wave2-habitat-sizing-2026-10-29.md L23 | applies: Prep 6 | skip: 0 -->
- **SZ-01** "Component schematics and parameters such as temperature and flow rate through components were taken from literature [1]. Subject matter experts were consulted to clarify on components for which schematics and values were unclear or unavailable." "The power necessary to operate the electrolyzer was calculated by multiplying the voltage by the current through the electrolyzer." "approximately 1.5 kW of the 4.6 kW consumed by the system". Table 1, "Power demand of each ECLS subsystem and the OGA", rows in the opened extract: ARS (without OGA) 0.742 kW; OGA 1.660 kW; Atmospheric Control and Supply 0.088 kW; Temperature and Humidity Control 0.847 kW; Water Recovery and Management 0.527 kW (NTRS 20180007962, PDF opened 2026-10-29). — PARTIAL. Transfer: this is a calculated model, not a measured keep-alive watt per person, and food light is not in it.
<!-- /src -->

**Transfer limit.** Do not divide the 4.6 kW model by a crew size the opened text does not state, and do not add it to the food-light line.

**no rule change.**

## Q3. OGA, CDRA, and water-processor kW; Wh per litre for VCD, RO, and distillation

**Answer.** OGA: the on-orbit status paper states 3573 W while processing and 382 W in standby. It does not tie those watts to one production set-point in the same sentence, so they are not divided by crew. CDRA: the existing LA-09 figure (about 900 W) was not re-found in the opened James 2011 extract this pass and is not repeated as new. Water processor and urine processor (vapour-compression distillation): a 2009 ground-test sentence gives time-averaged watts, not watt-hours per litre. Watt-hours per litre for ISS VCD and for a simple still were not on a page that opened (search hits for 0.446 kWh/kg UPA and 150–153 Wh/L Russian distillation did not open). Reverse osmosis: one seawater plant, four years of operation, 3.75–4.25 kWh/m³. Cautious end of that range is 4.25 kWh/m³. Unit conversion, not a new measurement: 1 kWh/m³ = 1 Wh/L, so 4.25 Wh/L. That plant is seawater, not habitat wastewater.

Queries with no opened Wh/L: "vapor compression distillation urine processor energy kWh per liter"; "Urine Processor" specific power ISS; "Water Processor Assembly" watts (the Carter ground-test watts did open; Wh/L did not). CDRA whole-assembly watts: "CDRA" "900" on NTRS 20100039645, pattern did not return the 900 W sentence.

<!-- src: wave2-habitat-sizing-2026-10-29.md L37 | applies: Prep 6; Prep 7 | skip: 0 -->
- **SZ-02** "consumes 3573 W when processing" and, in the same column-broken paragraph, "and 382 W during" standby (ISS Oxygen Generation System On-orbit, NTRS 20080036243, PDF opened 2026-10-29). — PARTIAL. Transfer: these are assembly watts from the hardware description, not a measured watt per person and not a multi-year average.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L41 | applies: Prep 6; Prep 8 | skip: 0 -->
- **SZ-03** "Based on ground tests, the WRS consumes a time-averaged 743 W-hr/hr while processing wastewater (including 320 W-hr/hr by the WPA, 315 W-hr/hr by the UPA, 94 W-hr/hr by the Avionics Air Assembly (AAA), and a maximum of 14 W-hr/hr dissipated by the Remote Power Control Module (RPCM)) and 297 W-hr/hr while in standby (including 133 W-hr/hr by the WPA, 56 W-hr/hr by the UPA, 94 W-hr/hr by the AAA, and a maximum of 14 W-hr/hr by the RPCM)." (Carter, Status of the Regenerative ECLSS Water Recovery System, NTRS 20090033097, PDF opened 2026-10-29). — PARTIAL. Transfer: ground-test assembly watts; W-hr/hr is average power, not energy per litre.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L45 | applies: Prep 8 | skip: 0 -->
- **SZ-04** "The SEC was between 3.75 and 4.25 kWh/m 3 ." "Figure 11 shows the energy consumption of the system, which is in between 3.75 kWh/m 3 and 4.25 kWh/m 3 of produced permeate water, with an average value around 4 kW/m 3 ." (Leon and Ramos, Membranes 2021;11:774, PMC8540465, page opened 2026-10-29). — STRONG for this seawater plant. Transfer: cautious end 4.25 kWh/m³ equals 4.25 Wh/L by unit identity (1 m³ = 1000 L); do not use it as the habitat wastewater or urine figure. The printed "4 kW/m 3" is left as printed and is not corrected into a new number.
<!-- /src -->

**Transfer limit.** Do not add OGA 3573 W, WPA 320 W, and UPA 315 W into one per-person keep-alive watt. They are different assemblies, and the OGA figure is not stated at the same duty as the water racks.

**no rule change.**

## Q4. Crop area per person, Biosphere 2 and BIOS-3, as analogs only

**Answer.** Analogs, not the habitat number. Biosphere 2: 2000 m² cropping area for eight crew over two years (LF-04, abstract re-opened). SPECULATIVE arithmetic: 2000 / 8 = 250 m²/person. That division is already in the food log and is not a new planning area. BIOS-3, the experiment in the opened abstract: 63 m² total sowing area and 2 experimenters, about 5 months (LW-22). SPECULATIVE arithmetic: 63 / 2 = 31.5 m²/person. The abstract's "315 m2 in volume" is quoted as printed and is not converted. Neither figure is the habitat canopy.

<!-- src: wave2-habitat-sizing-2026-10-29.md L57 | applies: Prep 9 | skip: 0 -->
- **LF-04** "The 2000 m2 cropping area provided about 80 percent of overall nutritional needs during the two years." The trial was "a nutritionally adequate diet for eight crew members" (Silverstone and Nelson 1996, PubMed 11538814, abstract opened 2026-10-29). — PARTIAL. Transfer: 250 m²/person is 2000/8 and is an analog under sunlight and soil, not the lamp-grown habitat area.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L61 | applies: Prep 9 | skip: 0 -->
- **LW-22** "The system included 2 experimentators and 3 phytotrons with plants (total sowing area of 63 m2)." "A 5-months period did not affect their health." (Gitelson et al. 1989, PubMed 11537393, abstract opened 2026-10-29). — PARTIAL. Transfer: 31.5 m²/person is 63/2 for that short run only; do not adopt it as the habitat canopy.
<!-- /src -->

**Transfer limit.** Both areas are closed-ecology analogs. They do not set Prep 9 canopy.

**no rule change.**

## Q5. Best measured fraction of a balanced diet in a closed run of at least 12 months

**Answer.** Lunar Palace 365 remains the best opened dry-weight figure for a run of at least 12 months: 73% of food by dry weight over 370 days, 83% by fresh weight, and 100% of the plant-based portion (LF-03). The opened full text does not give that 73% split by vitamin or mineral. Biosphere 2 ran two years and "about 80 percent of overall nutritional needs," with the diet averaging 2200 calories, 73 g protein and 32 g fat per person, and 10–20% weight loss (LF-04). That is a larger share of "needs" over a longer closure, but it is not a balanced diet without a calorie deficit, so it does not replace 73% dry weight as the best no-deficit claim. Shorter runs named on the same LF-03 page (105 days 55%, 180 days 55%, BIOS-3 90 days 48%, CEEF 28 days 92–95%) are under 12 months.

<!-- src: wave2-habitat-sizing-2026-10-29.md L73 | applies: Prep 9 | skip: 0 -->
- **LF-03** "The food regeneration rate in the system, calculated in dry weight, was 73% throughout the experiment (Fig. S5). In fresh weight, the regeneration rate was 83% instead, with a 100% plant-based food regeneration rate." (Fu et al. 2021, bioRxiv 2021.01.12.426282, §3.2, page opened 2026-10-29). — PARTIAL. Transfer: 73% dry weight over 370 days is still the best opened year-scale dry-food fraction; 100% plant-based does not mean 100% of the whole diet.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L77 | applies: Prep 9 | skip: 0 -->
- **LF-04** "The diet which averaged 2200 calories, 73 g. of protein and 32 g. of fat per person over the course of the two years." "The crew experienced 10-20 percent weight loss, most of which occurred in the first six months" (Silverstone and Nelson 1996, PubMed 11538814, abstract opened 2026-10-29). — PARTIAL. Transfer: the two-year 80% figure came with weight loss, so it is not evidence of a balanced diet supplied in full.
<!-- /src -->

**Transfer limit.** Do not plan 100% of a balanced diet from crops. Do not treat Biosphere 2's 80% as better than Lunar Palace's 73% dry weight.

**no rule change.**

## Q6. Water-only closure fraction held for at least 1 year by a bioregenerative system

**Answer.** Found for one ground facility. Lunar Palace 365 (370 days) states no external water input and 100% recycling of water, and states 100% recycling regeneration of oxygen and water (LF-03). BIOS-3's opened abstract says water exchange was fully closed except for samples, but that run is described as 5 months, so it misses the 1-year bar (LW-22).

Queries that hit this result: "Lunar Palace 365 food regeneration rate nutrient closure water recycle"; bioRxiv full text "external water" and "100% recycling". No second ≥1-year bioregenerative water-closure fraction was opened.

<!-- src: wave2-habitat-sizing-2026-10-29.md L91 | applies: Prep 8 | skip: 0 -->
- **LF-03** "There was no external water input during the entire experiment, with a 100% recycling of water." "the "Lunar Palace 365" experiment achieved a 100% recycling regeneration of O 2 and water for life support of the crew members" (Fu et al. 2021, bioRxiv 2021.01.12.426282, §3.3 and §3.6, page opened 2026-10-29). — PARTIAL. Transfer: one ground facility reported 100% water recycle for 370 days; do not plan a new habitat at 100% water closure.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L95 | applies: Prep 8 | skip: 0 -->
- **LW-22** "Water exchange of ecosystem, as wall as gas exchange, was fully closed excluding liquids and gas samples taken for chemical analysis outside the system. The total closure of material turnover constituted 91%." (Gitelson et al. 1989, PubMed 11537393, abstract opened 2026-10-29). — PARTIAL. Transfer: fully closed water in this abstract is a 5-month run, not a 1-year fraction.
<!-- /src -->

**Transfer limit.** Operator-reported closure for one facility. It does not retire stored potable water.

**RULE CHANGE candidate.** "Lunar Palace 365 reported no external water input and 100% water recycling over 370 days in one ground facility (LF-03); do not plan a new habitat at 100% water closure, and do not drop the stored potable reserve."

## Q7. Element loss fractions per year (N, P, K, I, Se, Zn, Cu, Fe)

**Answer.** Not found as loss fractions per year for N, P, K, I, Se, Zn, Cu, or Fe. The opened Lunar Palace 365 text gives recovery and closure percentages for one 370-day run. Those are not annual loss fractions of an element inventory, and they are not converted into one.

Related figures on that page, not used as yearly loss fractions: urine nitrogen recovery in one sentence ("99.7% recovery of nitrogen" with 7,110 g of water from urine), 99.7% urine recovery, 67% solid-waste recovery, 98.2% system closure (LF-03). BIOS-3 total material closure 91% over about 5 months is not element-specific (LW-22).

Queries: "Lunar Palace element nitrogen phosphorus potassium loss balance zinc selenium iron"; Europe PMC Dong 2017 (PMID 28068148) did not return the abstract body; "loss fraction per year" was not in the Fu 2021 full text that opened. Iodine, selenium, zinc, copper, and iron loss fractions were absent from that text.

<!-- src: wave2-habitat-sizing-2026-10-29.md L111 | applies: Prep 30 | skip: 0 -->
- **LF-03** "the "Lunar Palace 365" experiment achieved a 100% recycling regeneration of O 2 and water for life support of the crew members, 99.7% recovery rate of urine, 67% recovery rate of solid waste, 73% of the dry weight regeneration of food, and 98.2% of the system closure degree." (Fu et al. 2021, bioRxiv 2021.01.12.426282, §3.6, page opened 2026-10-29). — PARTIAL. Transfer: 98.2% system closure and the urine and solid-waste recoveries are not yearly loss fractions for N, P, K, I, Se, Zn, Cu, or Fe.
<!-- /src -->

**Transfer limit.** Do not turn 100% minus 98.2% into a per-element percent per year.

**no rule change.** Prep 30 still has no measured multi-year loss rate to size the make-up reserve.

## Q8. Refuge CO2, O2, heat, and water per occupant — 1960s US fallout-shelter trials

**Answer.** A real occupancy series was opened (University of Georgia, Office of Civil Defense, AD0635501). It is not a sealed refuge. Fans and outdoor air were in use. No CO2 or O2 concentration per occupant was in the OCR matches for "carbon dioxide", "oxygen", or "CO2". Heat is reported as temperature and temperature-humidity index, not watts per person. Water and biscuit calories were measured under those ventilated conditions. The 72 h sealed-refuge rule stays arithmetic.

ES VII (about one week, on the order of 300 people): about 1 qt water/person/day and about 770 kcal/person/day from stocked crackers and carbohydrate supplement, plus uninventoried food people brought in. Mean daily THI 75.7°F (range of daily means 73.6–77.2°F). Ventilation judged adequate with outside dry-bulb temperatures in the 80s. ES VIII stocked-water row: 0.80 qt per person; stocked food about 655 kcal/person/day, again plus food people brought in.

Queries: "fallout shelter occupancy test 1960s CO2 oxygen"; DTIC landing page was down; archive.org OCR of AD0635501 opened. Family-occupancy AD0288228 and ventilation-simulant reports were not opened. No sealed-refuge occupancy trial was opened.

<!-- src: wave2-habitat-sizing-2026-10-29.md L127 | applies: Crisis 30 | skip: 0 -->
- **SZ-05** "Of OCD stocks, shelterees consumed approximately 1/4 lb. crackers/person/day, 1/8 lb. carbohydrate supplement/person/day, and 1 qt. water/person/day (see Table 28) giving a total of approximately 770 calories/person/day." "The overall mean daily Temperature-Humidity Index (computed on power psychrometer readings) was 75.7°F, with the lowest index being 73.6°F on 19 June, and the highest index being 77.2°F on 25 June." "These results indicate that the present ventilation equipment was adequate for the shelter with outside dry bulb temperatures in the 80s." (University of Georgia shelter occupancy studies, DTIC AD0635501, archive.org OCR opened 2026-10-29). — PARTIAL. Transfer: 1 qt/person/day and a THI near 76°F are from a ventilated shelter, not a sealed refuge, and do not replace the 72 h arithmetic or the 5.3 L drinking-plus-food floor.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L131 | applies: Crisis 30 | skip: 0 -->
- **SZ-05** "or a total of approximately 655 cal-ories/person/day (Table 57)." Water row of that table: "0.80 qt." (same report, ES VIII food-and-water section, OCR opened 2026-10-29). — PARTIAL. Transfer: a second ventilated test drank about 0.80 qt of stocked water per person per day; still not a sealed-refuge CO2 or O2 measurement.
<!-- /src -->

**Transfer limit.** Ventilated civilian shelter tests. They do not size sealed-refuge oxygen, carbon dioxide, or metabolic heat.

**no rule change.** The 72 h refuge stock stays arithmetic until a sealed occupancy trial is opened. Do not lower refuge water to 1 qt.

## Q9. Failure rates and repair hours for a 90-day and 12-month spare bridge

**Answer.** No universal spare count. The opened slide deck is a method: historical ISS maintenance is turned into mean time to repair and a repair ratio, and a mean time between failures has to be known before repair demand is predicted. The numeric result on the slides is one model case, not a habitat bill of materials: 2 crew, 28 days, expected corrective repair crew time 24.7 h (50th percentile 9.0 h; 99th 70.5 h; category total 24.70 h). SPECULATIVE scaling of 24.7 h from 28 days to 90 days or 12 months is not done. The slides do not publish the MTBF table that would feed that scaling. Component failure rates for a 90-day and a 12-month bridge were not on the opened pages.

Queries: "ISS ECLSS maintenance crew hours" (this deck opened); "Major ORU R&R Crew Time" repair-hour table was a search snippet and the PDF was not opened, so those hours are not used.

<!-- src: wave2-habitat-sizing-2026-10-29.md L145 | applies: Prep 23; Prep 31 | skip: 0 -->
- **SZ-06** "Mean Time to Repair (MTTR)" defined as "The average crew-time to complete a non-R&R". "The repair ratio is used to define the Mean Time Between Repairs (MTBR) when a component's Mean Time Between Failures (MTBF) and induced failure factor (K-Factor) are known." "Parameters for this study: 2 crew members in SH for 28 days." Corrective repair crew time: 50th "9.0", expected value "24.7", 99th "70.5"; category total "24.70" (Lynch, Assessment of Crew Time for Maintenance and Repair Activities for Lunar Surface Missions, 9 March 2022, NTRS 20220002626, PDF opened 2026-10-29). — PARTIAL. Transfer: use MTBF, repair hours, and a risk target in the existing BOM worksheet; do not stock from 24.7 h, and do not treat that 28-day model as a 90-day or 12-month spare count.
<!-- /src -->

**Transfer limit.** One modeled 28-day, 2-person case. It does not set spare quantities.

**no rule change.** Prep 23 still sizes E90 and the 12-month bridge from local failure rates and repair times. No universal spare count.

## Q42. Zinc, potassium, copper — stores, time to deficiency on zero intake, make-up mass

**Answer.** Body stores and adult intake targets were opened. A zero-intake time to deficiency was not on those pages for zinc, potassium, or copper. Make-up masses below are SPECULATIVE arithmetic: daily intake times 365. They are intake stand-ins, not measured closed-system losses. Where the adult life-stage table has a range, the cautious (higher) end is the lactation figure, because under-stocking the make-up is the unsafe end. Zero-intake clocks were searched via the ODS fact sheets and were not stated there. A near-zero zinc depletion trial (about 0.23 mg/day, signs by about 4–5 weeks) appeared in search and was not opened, so it is not used.

Zinc store: about 1.5 g in women and 2.5 g in men. Intake table, ages 19+: men 11 mg/day, women 8 mg/day, pregnancy 11 mg/day, lactation 12 mg/day. Cautious end 12 mg/day. SPECULATIVE: 12 mg/day × 365 = 4380 mg = 4.38 g elemental zinc per person-year.

Potassium store: about 45 mmol/kg, "about 140 g for a 175 pound adult." Ages 19–50: men 3400 mg/day, women 2600 mg/day, pregnancy 2900 mg/day, lactation 2800 mg/day. Cautious end 3400 mg/day. SPECULATIVE: 3400 × 365 = 1,241,000 mg = 1.241 kg elemental potassium per person-year. The same page says urine still loses a minimum of about 195 mg/day and that balance is not achieved below about 400–800 mg/day. That is not a time-to-deficiency, and store divided by 195 mg/day is not used as a clock.

Copper store: 50–120 mg in an average adult. Ages 19+: 900 mcg/day, pregnancy 1000 mcg/day, lactation 1300 mcg/day. Cautious end 1300 mcg/day. SPECULATIVE: 1300 × 365 = 474,500 mcg = 474.5 mg elemental copper per person-year. The page says copper deficiency is uncommon and does not give a zero-intake time. Fecal loss "about 1 mg/day" includes non-absorbed dietary copper, so it is not a zero-intake loss.

<!-- src: wave2-habitat-sizing-2026-10-29.md L163 | applies: Prep 30 | skip: 0 -->
- **SZ-07** "The total amount of zinc in the body is approximately 1.5 grams (g) in women and 2.5 g in men." Table 1, ages 19+: male 11 mg, female 8 mg, pregnancy 11 mg, lactation 12 mg (NIH Office of Dietary Supplements, Zinc fact sheet for health professionals, page opened 2026-10-29). — PARTIAL. Transfer: body zinc is about 1.5–2.5 g; the cautious adult make-up stand-in is 12 mg/day (4.38 g/year, SPECULATIVE arithmetic), not a measured time to deficiency on zero intake.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L167 | applies: Prep 30 | skip: 0 -->
- **SZ-08** "The total amount of potassium in the adult body is about 45 millimole (mmol)/kg body weight (about 140 g for a 175 pound adult; 1 mmol = 1 milliequivalent [mEq] or 39.1 mg potassium)." "a minimum of 5 mmol (about 195 mg) potassium is excreted daily in urine." "potassium balance cannot be achieved with intakes less than about 400–800 mg/day." Table, ages 19–50: male 3,400 mg, female 2,600 mg, pregnancy 2,900 mg, lactation 2,800 mg (NIH Office of Dietary Supplements, Potassium fact sheet, page opened 2026-10-29). — PARTIAL. Transfer: about 140 g in a 175 lb adult; cautious make-up stand-in 3400 mg/day (1.241 kg/year, SPECULATIVE arithmetic); no zero-intake deficiency time was on the page.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L171 | applies: Prep 30 | skip: 0 -->
- **SZ-09** "Only small amounts of copper are typically stored in the body, and the average adult has a total body content of 50–120 mg copper." "Copper deficiency is uncommon in humans." Table, ages 19+: 900 mcg, pregnancy 1,000 mcg, lactation 1,300 mcg (NIH Office of Dietary Supplements, Copper fact sheet, page opened 2026-10-29). — PARTIAL. Transfer: store 50–120 mg; cautious make-up stand-in 1300 mcg/day (474.5 mg/year, SPECULATIVE arithmetic); no zero-intake clock was on the page.
<!-- /src -->

**Transfer limit.** Fact-sheet summaries of intake standards, not closed-habitat balance trials. The yearly grams are arithmetic on those intakes.

**RULE CHANGE candidate.** "Add zinc and copper to the yearly element balance beside N, P, K, iodine, and selenium; until a measured loss fraction exists, size make-up at the cautious adult life-stage intake (zinc 12 mg/day, copper 1300 mcg/day, potassium 3400 mg/day), and label those masses as intake stand-ins, not measured losses."

## Q43. Selenium and iron loss

**Answer.** Confirmed before the new search: the food track and Prep 30 quantify neither selenium nor iron as a loss mass. Selenium there is a deficiency outcome and a test-and-supplement rule (NX-18), not a gram-per-year loss. Iron is not in that nutrient-gap list as a loss. Closed-system loss fractions for either element were not found (see Q7).

Selenium body content, opened review: people accumulate up to 3–20 mg, depending on region and diet. ODS adult RDA, ages 19–50: 55 mcg/day, pregnancy 60 mcg/day, lactation 70 mcg/day. Cautious end 70 mcg/day. SPECULATIVE: 70 × 365 = 25,550 mcg = 25.55 mg elemental selenium per person-year. Zero-intake time: not on the opened pages. The ODS page ties Keshan disease to chronic intakes of no more than 10 mcg/day in affected areas, and says at least 20 mcg/day protected adults in that account. That is not a zero-intake clock.

Iron: most of the 3 to 4 g of elemental iron in adults is in hemoglobin. The opened page does not split a storage mass out of that 3–4 g, and it does not give a zero-intake time. It does describe deficiency as a sequence (stores, then erythropoiesis, then anemia) without a duration. Ages 19–50: men 8 mg/day, women 18 mg/day, pregnancy 27 mg/day, lactation 9 mg/day. Cautious end if pregnancy is possible: 27 mg/day. SPECULATIVE: 27 × 365 = 9855 mg = 9.855 g elemental iron per person-year. If pregnancy is out of scope, the cautious non-pregnant end on the same table is 18 mg/day. SPECULATIVE: 18 × 365 = 6570 mg = 6.57 g/year. A measured mg/day iron loss was not on the page ("small amounts" only).

<!-- src: wave2-habitat-sizing-2026-10-29.md L187 | applies: Prep 30 | skip: 0 -->
- **SZ-10** "People absorb Se preferentially from solid food and accumulate up to 3-20 mg of this element, depending on the geographic region and traditional diet." (Selenium Metabolism and Biosynthesis of Selenoproteins in the Human Body, Biochemistry (Moscow) 2022, PMID 35501994, PMC8802287, page opened 2026-10-29). — PARTIAL. Transfer: body selenium up to 3–20 mg is a review range, not a habitat loss fraction.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L191 | applies: Prep 30 | skip: 0 -->
- **SZ-11** Table, ages 19–50: male and female 55 mcg, pregnancy 60 mcg, lactation 70 mcg. "Adults in these areas had average selenium intakes of no more than 10 mcg/day; intakes of at least 20 mcg/day are needed to protect adults from the disease" (NIH Office of Dietary Supplements, Selenium fact sheet, Keshan paragraph, page opened 2026-10-29). — PARTIAL. Transfer: cautious make-up stand-in 70 mcg/day (25.55 mg/year, SPECULATIVE arithmetic); Keshan here is chronic low intake, not days to deficiency on zero intake.
<!-- /src -->

<!-- src: wave2-habitat-sizing-2026-10-29.md L195 | applies: Prep 30 | skip: 0 -->
- **SZ-12** "Most of the 3 to 4 grams (g) of elemental iron that is present in adults is found in hemoglobin." "Humans typically lose only small amounts of iron in urine, feces, sweat, and shed skin cells. Losses are greater in menstruating women because of blood loss." Table, ages 19–50: male 8 mg, female 18 mg, pregnancy 27 mg, lactation 9 mg (NIH Office of Dietary Supplements, Iron fact sheet, page opened 2026-10-29). — PARTIAL. Transfer: total body iron 3–4 g is mostly hemoglobin, not a storage clock; cautious make-up stand-in if pregnancy is in scope is 27 mg/day (9.855 g/year, SPECULATIVE arithmetic).
<!-- /src -->

**Transfer limit.** Intake standards and one review of body selenium. Not closed-system loss fractions. Food-track confirmation: selenium and iron loss masses were absent there.

**RULE CHANGE candidate.** "Until a habitat loss fraction is measured, record selenium make-up at 70 mcg/day and iron make-up at 27 mg/day when pregnancy is in scope (18 mg/day for women 19–50 if pregnancy is out of scope); label both as intake stand-ins, and keep the existing selenium test-and-supplement rule."

## Q44. Biosphere 2 soil carbon versus oxygen liability

**Answer.** No new mass-balance input. The Eos paper (Severinghaus et al. 1994, DOI 10.1029/94EO00285) did not open: the DOI redirect reached a publisher interstitial, not the article. Soil carbon in kilograms and oxygen liability in kilograms or kilomoles were therefore not quoted. The existing CE-07 record (oxygen from about 21% to 14% over 16 months, soil organic matter respired, carbon dioxide into concrete) is not re-quoted and is not given a tighter mass. No arithmetic on atmosphere volume was done.

Queries: "Severinghaus oxygen loss Biosphere 2 soil organic carbon kg"; DOI page; Wiley full text. Academia and ResearchGate hits were not opened, so their kilomole figures are not used.

**Transfer limit.** None this pass. Do not add a kilogram soil-carbon or oxygen-sink term from an unopened table.

**no rule change.**

## ID list added this pass

| ID | Item | Use |
|---|---|---|
| SZ-01 | NTRS 20180007962, ECLSS exergy paper | Q2, model only |
| SZ-02 | NTRS 20080036243, ISS OGS on-orbit | Q3, OGA watts |
| SZ-03 | Carter, NTRS 20090033097 | Q3, WPA and UPA watts |
| SZ-04 | Leon and Ramos 2021, PMC8540465 | Q3, seawater RO |
| SZ-05 | DTIC AD0635501, University of Georgia shelter occupancy | Q8 |
| SZ-06 | Lynch 2022, NTRS 20220002626 | Q9 |
| SZ-07 | NIH ODS Zinc fact sheet | Q42 |
| SZ-08 | NIH ODS Potassium fact sheet | Q42 |
| SZ-09 | NIH ODS Copper fact sheet | Q42 |
| SZ-10 | Biochemistry (Moscow) 2022, PMID 35501994 | Q43, body selenium |
| SZ-11 | NIH ODS Selenium fact sheet | Q43 |
| SZ-12 | NIH ODS Iron fact sheet | Q43 |

Re-cited, not new: LF-03, LF-04, LW-22. LA-09 and LP-01 were not re-opened and their numbers were not repeated.

WAVE_STATUS: DONE
