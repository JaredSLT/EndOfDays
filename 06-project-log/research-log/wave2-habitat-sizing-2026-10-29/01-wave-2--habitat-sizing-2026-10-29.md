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

