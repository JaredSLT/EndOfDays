# Wave 3b — Power, structure, and the repair base (2026-10-29)

*Research record only. No other file was edited. Quotes are verbatim from pages opened on 2026-10-29. Numbers already verified in the power log or phase-6 notes are re-cited, not re-derived. New IDs are PW-01 onward. Laws and codes, where named, are precedent only. No attack method, no sabotage method, and no fabrication recipe.*

*Re-cited: LG-08, LG-09, LP-05, LP-19, LP-24, LP-33, LP-39, LP-41, LP-44, LP-53, EA-14, EA-33, EA-44, EA-52, EA-62, EA-63, NX-19, NX-20, TD-01.*

*Retrieval notes. DTIC returned a maintenance page on re-open of AD0439396 and AD0615640 after the first fetch had already returned the report text. NCBI Bookshelf and the WHO IRIS PDF hit a captcha or an empty shell on re-open; the Bookshelf crowding chapter text had already been returned. The Bristol PDF of Butchers et al. 2020 failed to fetch. Owens and de Weck 2016 (NX-20) full text was not among the MIT files that opened.*

## Q45. Diesel and biodiesel storage life

**Answer.** No opened study stated water content, storage temperature, and biocide use together and then gave a life in months. The life figures that were opened are for a different, narrower condition.

**PW-07** (NREL/TP-5100-75895, Christensen, Alleman, and McCormick, 2020), ASTM D4625: fuel held in vented glass jars at 43 °C ± 1 °C. The method "states that at this temperature, the rate of oxidation is accelerated roughly by a factor of four" versus 21 °C, and "One week in this test is approximately equivalent to one month." The same report says "this fourfold acceleration in aging has not been verified with modern fuels." Under that unverified equivalence:

- Blends from biodiesel with an initial induction period of at least 3 h had "sufficient oxidation reserve for greater than 12 weeks (a simulated year of storage)."
- Blends from low-induction-period biodiesel "can have high acid number within six weeks (simulated six months)."
- "fuels above the specification minimum remained stable for greater than 12 weeks of D4625 accelerated aging (one year simulated)."
- Earlier pure-biodiesel work, as cited in this report: "six months to one year" before an out-of-specification acid number when the oxidation reserve was adequate; "within four months" when the reserve was low; antioxidants, in one cited study, "up to 30 months."

Water and biocide were not test arms. **LP-39** (CRC Report 667) still has the degradation mechanism and still has no months figure. A five-year underground diesel abstract that mentions biocide was not opened beyond a bibliographic record, so its temperature and water content are not used.

**Cautious end.** Do not credit more than about four months to biodiesel or a biodiesel blend unless its induction period has been measured and is still above the specification floor. The one-week-equals-one-month rule is the method's own claim and is explicitly unverified for modern fuels in the report that was opened.

**Transfer.** Keep the existing fuel rule (cool, dry, drained, away from copper and zinc, test before use). Do not replace the six-month test interval with a longer storage life.

**no rule change**

## Q46. Preger et al. 2020

**Answer.** Cycle life, not abuse. The opened manuscript (OSTI 1650174, the 2020 *Journal of The Electrochemical Society* paper, DOI 10.1149/1945-7111/abae37) stopped cycling "once a cell reached 80% of its initial capacity" and "abort guidelines were built into the cycling program to avoid potentially abusive conditions." No thermal-runaway, vent, or fire outcome is reported.

Commercial 18650 cells, charged at 0.5C, inside manufacturer limits: "The LFP cells exhibit substantially longer cycle life spans under the examined conditions: 2500 to 9000 EFC versus 250 to 1500 EFC for NCA cells and 200 to 2500 EFC for NMC cells. Most of the LFP cells had not reached 80% capacity by the conclusion of this study." LFP lifetimes still short of 80% "were extrapolated based on the present (linear) degradation rate." "there is no universal dependence on temperature, DOD, or discharge rate." Capacity fade rose with temperature for LFP and fell for NMC in the tested window; NCA "did not exhibit a strong temperature dependence." Fade rose with depth of discharge for all three, more sharply for NCA and NMC than for LFP. Round-trip efficiency of NCA "dropping 5-10% for an increase in discharge rate from 1C to 2C."

**Transfer.** The existing preference for LFP over NMC/NCA is consistent with this cycle-life span. It is not an abuse-test result. Do not treat 2500 EFC as a guaranteed life: that is the bottom of the LFP span, and most LFP cells had not yet hit 80%.

**no rule change**

## Q47. Jordan et al. 2017 failure-mode shares

**Answer.** Mode ranks, not the LG-08 rates. **LG-08** remains the degradation-rate source (mean 0.8 %/year, median 0.5 %/year). Those rates are not recomputed here.

**PW-02** (Jordan, Silverman, Wohlgemuth, Kurtz, and VanSant, *Progress in Photovoltaics*, 2017, DOI 10.1002/pip.2866), text of the opened PDF. The extractable prose ranks modes. The Pareto bars are figures; their exact percentages were not readable as text, so no percentage share is stated.

- "Encapsulant discoloration was the most common degradation mode, particularly in older systems."
- "The highest concerns of systems installed in the last 10 years appear to be hot spots followed by internal circuitry discoloration."
- "Delamination and diode/j-box issues are also more frequent in hot and humid climates than in other climates."
- "In newer systems, encapsulant discoloration appears in hotter climates, but to a lesser degree."
- Thin-film: "glass breakage is the most dominant effect followed by absorber or transparent conductor oxidation."
- Hot-spot modules "show significantly higher power loss" than matched modules without hot spots (Mann-Whitney, "p-value<0.0001").
- Encapsulant discoloration alone "exhibited significantly lower power loss than modules affected by internal circuitry problems" (Mann-Whitney, "p-value of 0.016" in the OCR of that sentence).
- Reported module failure rates "fall mostly in the range of other consumer products," described as "failures in time in the 100- to 1000-s range." That is a failure-rate band, not the LG-08 %/year degradation rate.

**Transfer.** Spares and inspection stay on hot spots, internal circuitry, diodes, and junction boxes for newer arrays, and on delamination where the climate is hot and humid. Encapsulant yellowing is common and, in the side-by-side comparison, the smaller power loss.

**no rule change**

## Q48. Sandia NEPO cable-ageing report

**Answer.** The full report opened (SAND2005-7331, Gillen, Assink, and Bernstein, November 2005). **LP-44** already quotes the Arrhenius result. New text from the same report, not a new rate:

- "In all cases the curvature results in a lowering of the Arrhenius activation energy at lower temperatures implying that typical extrapolation of high temperature results over-estimates material lifetimes."
- Condition monitoring by modulus profiling "was found to be applicable to most materials that do not have important crystallinity including neoprene and hypalon jackets and EPR and silicone insulations." NMR relaxation "is shown to be applicable to many materials including neoprene and hypalon cable jackets and some crosslinked polyolefin cable insulations." Density "measurements are much less useful than modulus, NMR and solubility."
- "The Wear-out approach ... is especially useful for materials that show 'induction-time' behavior since condition-monitoring techniques applied to such materials may give little warning of impending end-of-life."

**Transfer.** Keep condition monitoring. Do not treat a catalogue life, or a 10 °C rule of thumb, as the replacement date. Induction-time insulation can look acceptable until it is nearly finished.

**no rule change**

# Q49. Electrical-fire causes in closed vessels

**Answer.** Causes and shares only. The opened Major Fires Review (15 fires, about 2008–2020) does **not** publish an electrical-origin percentage. What it does publish:

- "four (27 percent) are directly attributable to improper hot work."
- "six (43 percent) of the events are directly attributable to ship's force through the improper conduct of maintenance or improper stowage of hazardous or combustible material onboard."
- "Two events (13 percent) had unknown origins."
- One event, USS *Miami*, "was the result of arson committed by a shipyard worker." Two further events had "suspicious origins." No method is recorded here.
- "improper handling and stowage of hazardous and combustible material caused or had an increase in severity in 60 percent of the fires reviewed."
- "Up until and even in the early stages of the MFR, there was a widely accepted thesis that hot work was the major hazard. Although investigators identified hot work as the origin of four of the 14 fires, the improper stowage of hazardous and combustible material was in actuality the major hazard."

**PW-04** (GAO-23-105481, April 2023): "more than $4 billion in estimated total damage from 15 major fire incidents that occurred from May 2008 through July 2020." Ships in maintenance "face a great risk of fire" because of "hot-work activities that create sparks" in "confined areas with flammable material," and because fire-suppression systems are disconnected during maintenance. GAO does not give an electrical-cause rate.

A NAVSEA news page (6 December 2021) quotes the new fire-safety director: "This includes hot work and electrical fires, which are top offenders, along with material handling and stowage." That is a ranking, not a percentage.

**LP-41** remains the home-electrical source (arcing and cable insulation). It is not a closed-vessel rate.

**Transfer.** In a closed metal volume, the opened ship evidence puts the largest stated shares on hot work and on stowed combustibles, not on a measured electrical-fault percentage. Housekeeping and a working suppression system are the documented controls. No attack or sabotage content is transferred.

**no rule change**

## Q50. Sodium-ion field failures

**Answer.** No field-failure series was opened. Searches returned laboratory cylindrical cells, pouch-cell demonstrations (including a cold-weather charge demonstration), and reviews that describe commercialisation as underway. A 2025 *Nature Communications* paper on a gel electrolyte states that the "overall performance of sodium-ion batteries, particularly regarding safety and cycle life, remains below expectations" and that the cells discussed "are prone to severe thermal runaway under extreme abuse conditions." That is a laboratory statement, not a fleet failure rate.

**Queries.** `sodium-ion battery commercial field failure OR deployment reliability`; `sodium-ion BESS fire OR failure field`.

**Transfer.** Do not treat sodium-ion as a field-proven substitute for the LFP result in Q46.

**no rule change**

## Q51. DC arc-fault field outcomes

**Answer.** **PW-05** (Johnson, Armijo, Avrutsky, Eizips, and Kondrashov, Sandia, SAND2015-4788C). The paper records field complaints and then reproduces them in the laboratory. It is not a count of fires prevented.

- "field experiences with AFCI/AFD devices have shown mixed results."
- "all products were found to either cause unwanted tripping or were ineffective at detecting harmful arc-fault events."
- Ten products were tested. "Inverter I was found to detect only 33% of the 300 W arc-faults using the UL 1699B test standard despite being a listed AFCI product."
- "two stand-alone detectors and three inverter based detectors did not detect at least one arc-fault."
- "six of the seven tested products were susceptible to masking arc-faults" when series inductance or capacitance to ground was added.
- Field situations named by the working group included a downward power step (part of the array disconnected), an upward step (energising at mid-day), converter noise, and AC-side noise on transformerless inverters. "University of Berne reported problems with elevators injecting noise on the AC side and causing DC tripping."

**Transfer.** An arc-fault device can miss a real arc and can also open a healthy circuit. It is not, by itself, the fire control. The existing cautious choice to fit arc-fault protection stays a tiebreak, not a field proof that the devices work.

**no rule change**

## Q52. LSZH smoke, and grounding

**Answer.** Smoke, yes. Grounding outcomes in enclosed volumes, no field series opened.

**PW-06** (Hull, Lebek, Pezzani, and Messa, author manuscript of *Fire Safety Journal* 43, 2008, large-scale cable burns): "It also predicts significantly greater fire gas toxicity from burning the same mass of halogen containing cable (RV-K, NYM and NO7V-K) than from burning either of the zero-halogen formulations." For three energy cables of similar construction, "the lowest toxic hazard coming from the zero-halogen cable." The same group's IAFSS vol. 9 paper, on a separate set of commercial cables: the high-acidity, higher-toxicity group "contained PVC and all those in the low toxicity and low acidity group were low smoke zero halogen (LSZH) formulations." "For 9 out of 10 of these cables, this classification coincides with increased toxicity." HCl "is considered intolerable to humans at 100 ppm although a value of 1000 ppm" is "given for incapacitation in the ISO 13571 standard."

Grounding and isolation: no enclosed-volume outcome series was opened. **LP-41** remains a dwelling statistic, not a habitat grounding result.

**Queries (grounding).** `insulation monitoring device field` and `ungrounded DC fault` enclosed volume were not returned as a habitat or ship outcome series in the pages opened.

**Transfer.** The LSZH tiebreak now has a toxicity comparison, not only a missing-data flag. It is still a cable-burn study, not a habitat fire. Halogen cable remains the higher toxic-gas case in the tests that were opened. Grounding practice is unchanged.

**RULE CHANGE candidate.** Prep 6 D-9 is a tiebreak "because no outcome data." PW-06 is outcome data on smoke toxicity (PARTIAL: bench and large-scale burns, not a sealed habitat). A drafter could move D-9 from "no outcome data" to PARTIAL without changing the action (use low-smoke, halogen-free cable inside the envelope).

## Q53. Butchers et al. 2020

**Answer.** The full PDF did not open (Bristol `untitled.pdf` failed). The abstract already cited as **LP-33** is unchanged: 24 Nepal sites; "trained operators delivered a higher standard of maintenance, however, technical issues were identified that arise during the design, manufacture and installation phases." A later Butchers, Williamson, and Booker paper (2021, *Sustainability*), abstract only, adds "trained operators leaving their position" to the same project-cycle list. No staffing headcount, shift length, or skill syllabus was in the text that opened.

**Transfer.** Keep "more than one trained operator." Do not add a number of staff.

**no rule change**

## Q54. Princess Elisabeth turbine losses

**Answer.** A primary loss table was not found.

Opened operator pages (antarcticstation.org): the station was built with eight turbines, then "a ninth"; the current "Running on Renewable Energies" page says "Along the ridge of the Princess Elisabeth Station are nine wind turbines" and "two generators were installed for security and backup." A 2022 operator note replaces one small instrument turbine at a remote GPS site, not one of the nine station machines. None of these pages gives a count of station turbines lost.

**LP-24** (Lucci, Alegre, and Vigna 2022) remains a secondary review: "At Princess Elisabeth Station, three turbines broke." That sentence was not found on an operator page this pass.

A 2016 Belgian parliamentary question says "other sources" claimed three of nine were out of service, and that contact was lost in June 2016 "possibly" because of a turbine. That is not an operator engineering report, and it is not used as a loss table.

**Queries.** `Princess Elisabeth Antarctica wind turbine failure three OR broke site:antarcticstation.org`; `Princess Elisabeth turbines broke Lucci`.

**Transfer.** Do not add a Princess Elisabeth failure count beyond the secondary sentence already in LP-24. The operator page that did open is evidence that backup generators were installed, which is already the hybrid lesson from Mawson (LP-25, LP-26).

**no rule change**

## Q55. Outage-hours, N-1 versus N-2

**Answer.** Not computed. No opened source gives both a field failure rate per source-year and a restoration time for inverters, batteries, and generators together.

What is already on file, and not re-derived: **LP-05** (inverters are the highest ticket count and the largest share of lost energy in one commercial fleet; no failure probability per year and no hours-down); **LP-19** (among classified battery-storage incidents, 11% were cells and 72% were early life; an incident share, not a failure rate per system-year). A 2020 fleet abstract on the NREL hub ("inverters ... fail most often (4%-6%)") was not opened as the paper, so 4–6% is not used as a rate.

Without a rate and a downtime, any "outage-hours bought" figure would be an invented input. It is not produced. Qualitatively, and only as a direction: if two sources must both be down before keep-alive is lost, the coincident outage is the overlap, which is a higher-order term than a single failure. That direction is not a number of hours.

**Transfer.** The N-2 keep-alive rule stays a mission tiebreak. This pass does not buy it, or shrink it, with an hour count.

**no rule change**

# Q56. Does a 20% margin at year 20 follow?

**Answer.** No. **SPECULATIVE** as a planning inference. The arithmetic uses only the LG-08 rates and does not re-estimate them.

LG-08: mean 0.8 %/year, median 0.5 %/year, applied as a constant fraction of the original rating (the usual reading of those field rates).

Linear, 20 years:

- 0.008 × 20 = 0.160 → 16% of the original rating.
- 0.005 × 20 = 0.100 → 10% of the original rating.

Compound, loss of remaining output, 1 − (1 − r)^20:

- 1 − (0.992)^20 = 1 − 0.8516 = 0.148 → 14.8% at the mean rate.
- 1 − (0.995)^20 = 1 − 0.9046 = 0.095 → 9.5% at the median rate.

The cautious PV-only figure in this arithmetic is 16% (linear, mean rate), not 20%. The chapter's own note that 0.8 %/year is about 15% over 20 years matches the compound result (14.8%), not a 20% result.

Inverter replacement and battery replacement, if the spares are on hand, put those components back to a new start. They do not add another permanent 20% to the generation derate. They add a logistics task (Q46, LP-05), which fails only if the spare is missing.

**Transfer.** A 20% generation margin at year 20 does not follow from the PV rates plus replacement. It is a pad above the cautious PV loss of about 16% linear (about 15% compound). Leaving it as a labelled tiebreak is consistent with that arithmetic. Treating it as a figure the degradation data require would not be.

**no rule change** (the rule is already a tiebreak; the arithmetic does not promote it to a measured must, and does not justify cutting it to 15% as if compound loss were the only uncertainty).

## Q57. Hydrogen flammability and the 0.4% and 1% alarms

**Answer.** **LP-53**: lower flammable limit 4.0% by volume, upper 75%. **EA-44**: 4.1% to 74.8% at 101.3 kPa, minimum ignition energy 0.017 mJ, no human-detectable warning.

Arithmetic on those limits, not a new measurement:

- 0.4 / 4.0 = 0.10, so 0.4% is 10% of the PubChem lower limit.
- 1.0 / 4.0 = 0.25, so 1% is 25% of that limit.
- 0.4 / 4.1 = 0.098, and 1.0 / 4.1 = 0.244, against the NASA lower limit.

Both setpoints are below every flammable-limit figure opened. Neither figure is an outcome study of an alarm. A code that sets alarms at 10% and 25% of the lower limit was not re-opened; if it is used later it is precedent only.

**Transfer.** The existing alarm at or below 0.4% and the isolate-and-ventilate point at or below 1% sit under the opened flammability limits. They stay a tiebreak. Do not raise them toward 4%.

**no rule change**

## Q58. Geothermal outages and working-fluid leaks

**Answer.** **PW-08** (Mattson, Stanford Geothermal Workshop 2017), three binary plants, isobutane inventory: a well-maintained plant "releases approximately 0.13 g-Isobutane/kWh"; a plant with equipment failures "approximately 1 g-Isobutane/kWh." Daily loss "varied from less than 100 to almost 300 pounds per day." One plant's breakdowns added 186,477 pounds on top of ordinary leakage, of which 36% was "6 different condenser tube incidences." The annual range was "from ~2,700 lbs/MW/year" with no breakdowns "to ~18,000 lbs/MW/year" at the plant with the most breakdowns.

A separate East Mesa failure-analysis record (OSTI 5532170), opened as the report text in search: on 16 November 1980 "the two isobutane turbines ... failed suddenly and catastrophically," after geothermal fluid had entered the isobutane loop through seal and tube failures. One event.

**LP-38** remains the ground-source heat-pump result (mean SPF 2.3). That is heat moved by electricity. It is not a geothermal power plant.

**What a sealed habitat can tap.** Shallow ground as a heat source or heat sink, through a closed heat-pump loop, as in LP-38. **What it cannot tap.** A geothermal power plant's brine wells, or its hydrocarbon working-fluid inventory. The opened plants leak that fluid in pounds per day, the fluid is flammable, and the machines stop when heat exchangers or turbines fail. Putting that inventory inside the envelope is the opposite of the combustion rule.

**Transfer.** Geothermal electricity is not a habitat option on this evidence. Ground-coupled heat is unchanged.

**no rule change**

## Q59. Blackouts and the wrong load-shed order

**Answer.** No open submarine or station report of a wrong load-shed order was opened this pass. **EA-52** (Apollo 13) remains the nearest opened power-down consequence: with electrical systems off, "The temperature dropped to 38 degrees Fahrenheit and condensation formed on all the walls." That is what a deep shed does. It is not a study of shedding the wrong load first. **EA-15** is a station fire, already used, not a blackout order.

**Queries.** `ISS power loss load shed`; `submarine blackout load shed open report`; `wrong load shed order station`. No primary report of an incorrect order opened.

**Transfer.** Do not write a new shed order from this pass. The existing "shed electrical loads first in a cooling failure" line is unchanged.

**no rule change**

## Q60. Copper from scrap

**Answer.** **PW-15** (Schäfer and Schmidt, *Environmental Science & Technology*, 2020; the opened institute PDF): the International Copper Association figure used for average primary copper is "51 MJ/kg Cu." For German end-of-life scrap the same paper's table gives cable scrap 14 MJ/kg at a concentration of 0.36 g/g, waste electrical equipment 21 MJ/kg at 0.1059 g/g, end-of-life vehicles 26 MJ/kg at 0.0155 g/g, incineration ash 42 MJ/kg at 0.00355 g/g, and construction waste 45 MJ/kg. The text states "the average energy demand of end-of-life Cu recycling in Germany is 28 MJ/kg." "The energy requirements for recycling copper from end-of-life products already reach the magnitude of those for primary production" once the low-grade streams are included.

A United States flow-model paper (opened as the author manuscript text) separates scrap as "no. 1 scrap (>99% Cu content), no. 2 scrap (88–99% Cu), and low-grade copper-bearing scrap (10–88%), and Cu alloy scrap (around 60% Cu)." "Further energy benefits from increased recycling are limited by the lower quality of the scrap yet to be recycled."

**Transfer.** Clean, high-grade copper scrap is the stream worth keeping: lower energy and higher copper fraction. Mixed and low-grade scrap does not deliver the "recycling is almost free" claim. No process is specified.

**no rule change**

## Q61. Elastomer and seal ageing

**Answer.** **PW-09** (NASA/TM-2010-216263, "Material Properties of Three Candidate Elastomers for Space Seals Applications"): three silicones, all meeting low-outgassing limits (total mass loss under 1%, collected volatile condensable material under 0.1%, the ASTM E595 bars stated in the report). "the compression set values of the materials were found to increase significantly with test temperature, for the samples tested above refrigerated temperatures, and increase with decreasing temperature for samples tested below 0 °C." A related NASA seal exposure abstract: atomic-oxygen exposure "significantly reduced" adhesion, and "leakage rates of o-ring specimens showed modest increases after exposure to AO."

**PW-10** (title opened: "Insights for lifetime predictions of O-ring seals from five-year long-term aging tests," *Polymer Degradation and Stability*, 2020), compressed and uncompressed HNBR, EPDM, and FKM, aged up to five years at 23 °C to 150 °C. At an end-of-life criterion of 70% compression set, the paper estimates "lifetimes of 4.5 years, 50 years and 526 years at 75 °C" for HNBR, EPDM, and FKM. "When using only data from aging times up to 0.5 years and 2 years, the lifetime of EPDM O-rings at 100 °C was underestimated by 31% and 22%, respectively." The five-year data predicted that same life within ±4%.

Hydrolysis and ozone were not in the pages opened. Radiation in the NASA work that opened is atomic oxygen and ultraviolet, not a habitat dose.

**Cautious end.** Do not adopt 50 or 526 years. Those figures are at 75 °C, for a 70% compression-set criterion, and the same paper shows that short tests mis-predict. The usable point is the other one: compression set moves with temperature in both directions, a hot short test is a poor life estimate, and a seal that has taken atomic oxygen leaks more and sticks less.

**Transfer.** The yearly inspection tiebreak is not replaced by a calculated seal life. Stock replacement seals, as LG-09 already requires, because the life number is not trustworthy from a short test.

**no rule change**

# Q62. Steel and concrete in warm humid air

**Answer.** Steel, first year, from opened exposure papers. Concrete, not opened.

**PW-11** (Thandar and co-authors, *International Journal of Corrosion*, 2022), three urban Myanmar sites, high time-of-wetness, low pollution: carbon steel 13.96, 17.32, and 8.92 µm/year, all ISO category C2 on the paper's own classification. A Costa Rica central-valley paper (opened as the author PDF text) measured carbon steel "in the range from 15 to 18 µm per year," also C2, and found the ISO dose-response equation higher than the measurements. A 2025 open paper on high-rainfall Pacific Colombia (PMC11730541) reports carbon-steel rates at Quibdó "higher than in previous reports" and "exceeded the maximum category (C5)"; it also cites published rates of "296.5–500 μm/y" elsewhere. Those high figures are not a universal warm-humid rate. They are the upper published band the paper cites, and a local result above C5.

**Cautious end for a warm humid interior that is also salty or polluted:** do not plan on the 9–18 µm/year inland band. The opened high-rainfall, higher-chloride cases are several times that, up to the hundreds of micrometres per year in the cited literature. Dry, clean interior air is a different exposure and was not measured here.

**Queries (concrete).** No concrete carbonation or rebar-loss rate was opened. `concrete corrosion rate warm humid air` was not returned as a habitat-relevant number in the pages used.

**Transfer.** Bare carbon steel in warm humid air is a consumable, not a fifty-year surface. Coat it, or do not use it where it stays wet. No concrete rate is added.

**no rule change**

## Q63. Leak-rate trending beyond LG-09

**Answer.** No second leak-rate time series was opened. **LG-09** remains the only opened series: Service Module transfer-tunnel leak rate "to its highest level to date" in April 2024, called "a top safety risk," at about 25 years. Absence of other series is not claimed; this pass did not open one.

**Queries.** `spacecraft leak rate trend early warning`; `increasing leak rate` Mir OR station. No additional primary table opened.

**Transfer.** Keep measuring and trending. One station is still one station.

**no rule change**

## Q64. A trial of leak-hunt methods

**Answer.** No comparative trial in a habitat, ship, or other occupied sealed volume was opened. What was opened is not that trial.

- An industry note (Thomasnet leak-detection methods PDF): bubble, soap, and pressure-decay methods "can be used only for gross leak detection"; tracer gas is "much more precise"; pressure decay "detects the presence of a leak" and "locating the leak requires" another method. Sensitivity is given as orders of magnitude, not as a hunt-success rate.
- Schlick-Hasper and co-authors, *Packaging Technology and Science*, 2020: a comparison for dangerous-goods packagings. Airborne ultrasonic detection and pressure decay are "fundamentally excluded" or "questionable" for that duty. Not a habitat trial.
- A 2026 compressed-air study (MDPI *Energies*) ranked localisation methods by stakeholder scoring, not by a planted-leak experiment: soap bubble highest, then hissing, then ultrasonic, then a flow meter, and the authors say soap and hissing "are not feasible for large industrial facilities."

**Queries.** `comparative trial ultrasonic leak detection versus soap bubble versus tracer gas versus pressure decay`; `randomized leak hunt`.

**Transfer.** Do not rank hunt methods as if a trial had picked a winner. Pressure decay answers whether the volume leaks. It does not answer where. A local method is still required. Which local method is unproven here.

**no rule change**

## Q65. Structural early warning beyond Sampoong

**Answer.** No additional investigation report was opened. **EA-62** and **EA-63** remain the Sampoong record: a crack was visible, the floor was closed, evacuation was not ordered, and the collapse followed within hours of the alarm. That is one building. It is not generalised further this pass.

**Queries.** `Champlain Towers NIST early warning cracks`; `FIU bridge collapse cracks reported` were not opened as the investigation reports.

**Transfer.** The existing lesson stands: visible distress is a reason to move people, and waiting for a meeting is how the warning was lost. No new case is added.

**no rule change**

## Q66. 1960s US shelter occupancy

**Answer.** Human occupancy trials were opened as report text. They are short, stocked-shelter tests under conditions the investigators called optimal. They are not a closed-habitat heat balance.

**PW-12** (Hammes, University of Georgia, final-report summary, 31 December 1963, AD0439396): "Space - Eight square feet per person, exclusive of storage, although uncomfortable, would appear to be adequate for the community fallout shelter, six square feet per person for children in the elementary school fallout shelter. These conclusions are restricted to optimal temperature and adequate ventilation conditions." Water: "an average of 1 qt./person/day of water is adequate for a two-week occupancy period." Food: "an average of 814 cal./person/day ... is adequate" under those optimal temperatures. Unit conversion, not a new measurement: 8 square feet = 8 × 0.0929 = 0.74 m².

**PW-13** (Svaeri, Protective Structures Development Center, AD0615640, 1965): a 200-person shelter with about 100 simulated occupants. "When conditioned air was supplied at a minimum rate of 3 cfm per person, effective temperatures as high as 90 deg were attained and maintained within the shelter." "a minimum ventilation rate of 3 cfm is not adequate for cooling this shelter space." A New York City ventilation summary (AD0631475, February 1966) used "one person/10 sq.ft." and reported effective temperature above 85 °F in underground shelters at the local summer design condition when ventilation was poor.

A measured carbon-dioxide production per occupant was not in the readable pages. One Canadian mock-up used stoves "as five occupants" and is not a human CO2 result. The 480-person Fort Belvoir PDF (AD0666213) was too garbled on the critical ventilation number to quote.

**Transfer.** Do not import 0.74 m² or 8 square feet as a living-space floor. The investigators limited that figure to optimal temperature and a two-week stay. 3.5 m² stays the checklist tiebreak (Q72). The heat result that does transfer: 3 cubic feet per minute per person of conditioned air was not enough to hold that shelter, and effective temperature reached 90 °F.

**no rule change**

## Q67. Miami, Cullen, Soyuz 11, Salyut 7

**Answer.** No new timeline is written.

- USS *Miami*: the Major Fires Review names the fire as one of the fifteen and classifies the origin as arson by a shipyard worker. The method is not stated. The Navy investigation narrative was not opened. **EA-14** (a newspaper account of the Navy report) is not re-opened and is not used for a new clock time.
- Cullen (Piper Alpha): no text copy opened. Skipped.
- Soyuz 11: no English primary opened. Skipped.
- Salyut 7: no English primary opened. Skipped.

**Queries.** `USS Miami fire investigation report PDF`; `Cullen Piper Alpha report text`; `Soyuz 11 commission report English NASA`; `Salyut 7 1985 official English`.

**Transfer.** None. Do not add a timeline.

**no rule change**

## Q68. Hydrogen release

**Answer.** No new measured hydrogen-release report was opened. **LP-53** and **EA-44** are flammability limits, not release quantities. Preger 2020 (Q46) avoided abusive conditions and does not report gas volume. The geothermal report (Q58) is isobutane, not hydrogen.

**Queries.** `hydrogen release battery technical report measured volume`; `McMicken hydrogen` was not re-opened (EA-43 remains the earlier citation, not re-read).

**Transfer.** None beyond the limits already used in Q57.

**no rule change**

## Q69. Inspection interval after a leak

**Answer.** No outcome study was opened that ties "inspect similar parts within one week" to a prevented breach. "Within one week" stays a tiebreak.

What was opened is a different interval, for a different defect. Pipeline papers on in-service welds delay inspection so that hydrogen cracks, if they will form, have formed: CSA Z662 "suggested delay time of 48 hours"; ASME B31.4 "no sooner than 12 hours"; one model "reducing the inspection delay time to 30 minutes or less" only with post-weld heating; one experiment saw two cases delayed 15 hours. Those are "wait before inspecting this weld," not "inspect the sister part within seven days of a leak." Using them to shorten or lengthen C30-4 would mix two problems. They are also codes, so precedent only.

**Transfer.** C30-4 stays a mission tiebreak.

**no rule change**

# Q70. Skill retention and drill cadence

**Answer.** Bounds from training research. Not a habitat trial.

**TD-01** (Arthur, Bennett, Stanush, and McNelly, 1998), the opened PDF: meta-analysis of "189 independent data points extracted from 53 articles." "skill loss ranging from an effect size (d) of -0.01 immediately after training to a d of -1.4 after more than 365 days of nonuse." "Physical, natural, and speed-based tasks were less susceptible to skill loss than cognitive, artificial, and accuracy-based tasks."

**PW-20** (procedural-skill meta-analysis, *Psychological Bulletin*, DOI 10.1037/bul0000481; abstract opened; the matching dissertation is Tatel, 2023): "1,344 effect sizes from 457 reports." "mean differences in SD units grew stronger by 0.08/month for accuracy-based performance measures and 0.06/month for speed-based and mixed performance measures." "half of initial skill acquisition performance gains were lost after approximately 6.5 months for accuracy, 13 months for speed, and 11 months for mixed performance."

In-situ simulation latent-threat rates: not opened. The systematic review named in the wave-0 retrieval list (PMID 37725494) was not fetched. No habitat drill trial is claimed.

**Cautious end.** The accuracy half-life of about 6.5 months of nonuse is the short bound. It is not a measured best drill interval. Cognitive accuracy decays faster than speeded physical skill in both sources. A drill cadence tighter than "once a year" is the direction of the accuracy result. The number of days is not given by these papers.

**Transfer.** Do not write "drill every 6.5 months" as a rule. Do not claim a habitat trial. The tiebreak on drill interval can cite these bounds as the reason a year with no practice is already past the accuracy half-loss in the later meta-analysis.

**RULE CHANGE candidate.** Only if a chapter states a drill interval as if it were measured. The evidence does not pick the interval. It bounds nonuse.

## Q71. Large sealed buildings, as bounds only

**Answer.** No new failure report was opened. **EA-33** remains the bound already in the corpus: Biosphere 2's rigid shell saw pressure swings "far greater" than the structure could take, on the order of ±5,000 Pa, unless an expansion volume absorbed them. No city layout is drawn from that. No second sealed-building failure was opened this pass, so the bound is not widened.

**Transfer.** The expansion-volume rule (C30-D3) is unchanged.

**no rule change**

## Q72. WHO 2018 crowding, and 3.5 m²

**Answer.** **PW-14** (*WHO Housing and Health Guidelines*, 2018, crowding chapter as returned from the Bookshelf text). Recommendation: "Strategies should be developed and implemented to prevent and reduce household crowding." Strength: "Strong."

Certainty, in the same chapter: "The certainty of the evidence relating to TB and other respiratory infectious diseases was assessed as high." Gastroenteritis, other infectious diseases, and mental health: "moderate to high." Sleep: "low." "the systematic review found high certainty evidence that crowding is associated with an increased risk of TB and diarrhoea."

The guideline does not set a square-metre threshold. "Each Member State should choose an appropriate way to measure the amount of crowding in a household, including a threshold that can be used to define a household as crowded."

The shelter trials (Q66) found 0.74 m² tolerable only for about two weeks at optimal temperature. That is not an outcome threshold for years of living, and it is far below 3.5 m².

**Transfer.** 3.5 m² (about 37.7 square feet) stays a checklist tiebreak. WHO supplies the health direction (less crowding; high-certainty harm for tuberculosis and diarrhoea) and refuses a universal area number. No outcome threshold in square metres was opened.

**no rule change**

## Q73. Owens and de Weck 2016 spares mass

**Answer.** The mass figures in **NX-20** were not read. The AIAA 2016 paper remains the OpenAlex abstract already on file. MIT files that did open are other Owens and de Weck works: a 2016 reliability paper whose abstract says doubling reliability "results in a 24% reduction in corrective maintenance mass" in one Mars-transit case, and a 2014 thesis with a Mars One resupply figure of 10,410 kg. Those are not the 2016 in-space-manufacturing paper. They are not substituted for it.

**Queries.** `Owens de Weck 2016 spares mass PDF site:dspace.mit.edu`; `Systems Analysis of In-Space Manufacturing Applications` PDF. The 2016 ISM full text was not the file that opened.

**Transfer.** None. Do not cite 10,410 kg or 24% as NX-20.

**no rule change**

## Q74. Prater 2017

**Answer.** **NX-19** (Prater and co-authors, *Rapid Prototyping Journal*, 2017), findings as opened: "21 parts" printed on orbit and compared with ground prints; "operating the FDM process in microgravity has no substantive effect on the material produced."

The phase-I test record is not that sentence alone. A Marshall briefing PDF (2016, opened) lists flight-versus-ground differences: ultimate tensile strength "17.1%" higher in the flight tensile specimens, elongation "−30.4%," compressive strength "−25.1%," and says "differences in manufacturing processing conditions between flight and ground specimens preclude a definitive assessment." A later Prater paper (2018/2019, abstract opened) assigns those phase-I gaps to process settings and, after phase II, finds "no engineering-significant microgravity effects."

**Transfer.** A plastic printer can make a test coupon in microgravity without an engineering-significant material change, once the process settings match. That is not a qualified part, and it is not a reliability number for a load-bearing spare. The phase-I percent gaps are a warning against treating the first prints as identical to the ground prints.

**no rule change**

## Q75. Parts made in space or in Antarctic workshops, then used

**Answer.** Separate the demonstration from use.

Space, opened NASA page (22 December 2014, "Space Station 3-D Printer Builds Ratchet Wrench"): a ratchet file was "approved by safety and other NASA reviewers" and printed in four hours, 104 layers, 4.48 by 1.29 inches. NASA: "This wrench will not be used in space" and "will be returned to the ground for analysis and testing, along with the other parts printed in space." The same page: "We wanted to work this just like we would for tools that the astronauts will 3-D print and use on the station." The likeness was the approval path. The use did not happen. Phase-I specimens (NX-19) were returned and tested. That is a demonstration, not a qualified installed part.

Journalism that called the ratchet a working tool the crew would use is not followed. The NASA page contradicts it.

Antarctic workshops: the operator construction page says machinery "is checked and repaired" in a station space. It does not name a part that was made there and then used. No maintenance history listing made-and-used parts was opened.

**Queries.** `Antarctic workshop manufactured spare used`; `ISS 3D printed part installed flight hardware`.

**Transfer.** Count on-orbit plastic printing as a demonstrated process for coupons and for a tool that was deliberately not put into service. Do not count it as a qualified spare. Do not count an Antarctic workshop as a proven parts factory on this pass.

**no rule change**

## Q76. Recycled printer plastic

**Answer.** Outcomes only. No settings are repeated as a recipe.

**PW-16** (Syaifuddin, Suryanto, and Suprayitno, *Journal of Mechanical Engineering Science and Technology*, 2021): PLA re-extruded 12 times. "a gradual decrease of tensile strength from each recycle with a total of 20% (13.22 MPa)." "After the 9th recycle, PLA experienced a drastic tensile strength decrease, in which the 12th recycle tensile strength had a 14% (8.17 MPa) reduction." "morphology defects such as void, flakes, and cracks appeared after the 6th recycle." The authors' conclusion: not recommended past six extrusions.

A 2022 *Polymers* paper (MDPI, "Thermal and Mechanical Degradation of Recycled Polylactic Acid Filaments"): "After three recycling steps, the maximum tensile strength and strain at break of the horizontally fabricated specimens reduced by 38.7% and 26.3%, respectively." Molecular weight "was reduced to 90,021 g/mol after five recycles" from 175,888 g/mol. A review citing Żenkiewicz reports a smaller change, about 5.2% tensile strength after ten extrusions. The studies do not agree.

**Cautious end.** Use the larger opened loss, about 39% of tensile strength by the third recycle in the 2022 filament study, not the 5% result. Contamination in the opened work is voids, flakes, cracks, and a large drop in molecular weight, not a measured dose of dirt.

**Transfer.** Recycled PLA feedstock is weaker, and the loss is already large by a few cycles. It is not a substitute for a tested spare. No process is transferred.

**no rule change**

## Q77. Machine tools remote stations actually used

**Answer.** Not found in a maintenance history.

The Princess Elisabeth construction page says a space is where "every single piece of machinery is checked and repaired." It names no lathe, mill, or other machine tool, and it is not a maintenance log. No British Antarctic Survey, McMurdo, or Mawson maintenance history listing the tools that were used was opened.

**Queries.** `Antarctic station machine shop lathe mill maintenance history`; `British Antarctic Survey workshop tools used`; `McMurdo machine shop maintenance`.

**Transfer.** The existing tiebreak (hold a lathe, mill, welder, and hand tools) is still a tiebreak. This pass does not promote it with a station inventory.

**no rule change**

# Q78. Why a sealed habitat cannot make cells, power semiconductors, LED chips, or PV cells

**Answer.** Class constraints only. No step, temperature schedule, or recipe is added.

Lithium-ion cells, from industry dry-room guides opened this pass (Volta Foundation, 2024; Innovatrix, 2025; a Bry-Air application note): production "is not feasible" without a dry room. The stated band for cell assembly is a dew point "around -40 °C" or "−35 °C to −45 °C," described as under about 1% relative humidity, because lithium compounds "react with water" and the stated results are swelling, shorter life, and gas. Particle control in the same guides is about ISO 6 to ISO 8, not a ordinary room, and the dry-room plant is a desiccant system with a high air-change rate. One comparison page states that semiconductor fabrication targets a stricter particle class (ISO 3 to ISO 5 in that page's wording) than a battery dry room.

LED chips and PV cells were not given a separate opened process paper. They are not claimed to have the same dew point. They sit in the same class of problem as the semiconductor line that was contrasted above: a particle-controlled cleanroom and high-purity feedstock, which the opened battery guides already treat as a plant, not a bench.

**Habitat inference, SPECULATIVE.** A habitat that is held at ordinary room humidity (the occupied-zone band already in Prep 11) is wet by comparison with a −40 °C dew point. The dry room is a dedicated plant, not a corner of the shop. Nothing opened says a crew can build that plant from habitat stores. The inference stops there. It is not a finding that every small cell is physically impossible. It is a finding that the opened constraint class is a factory environment the habitat air does not provide.

**Transfer.** The existing "not fabricable" line for cells, power semiconductors, LED chips, and PV cells stays. The new support is the dry-room dew point and the particle-class gap, not a process. Stock the finished parts.

**no rule change**

---

# Sources opened (new IDs)

| ID | Work | Locator opened | Grade of the best quote |
|---|---|---|---|
| PW-01 | Preger et al. 2020, *J. Electrochem. Soc.* 167:120532, DOI 10.1149/1945-7111/abae37 | https://www.osti.gov/servlets/purl/1650174 | PARTIAL (cells, not a fleet) |
| PW-02 | Jordan et al. 2017, *Prog. Photovolt.* 25:318–326, DOI 10.1002/pip.2866 | regulations.gov USTR-2018-0001-0020 attachment_4 | PARTIAL (literature compilation) |
| PW-03 | US Navy Major Fires Review, 19 Oct 2021 | https://s3.documentcloud.org/documents/21089015/for-release-major-fires-review-19-oct-21.pdf | PARTIAL (15 fires) |
| PW-04 | GAO-23-105481, 20 Apr 2023 | https://www.gao.gov/assets/gao-23-105481.pdf | PARTIAL |
| PW-05 | Johnson et al. 2015, SAND2015-4788C | https://www.osti.gov/servlets/purl/1648699 | PARTIAL (lab reproduction of field complaints) |
| PW-06 | Hull, Lebek, Pezzani, Messa 2008, *Fire Safety J.* 43:140–150, author manuscript | https://knowledge.lancashire.ac.uk/id/eprint/1065/1/Comparison_of_toxic_product_yields-_Hull-1065.pdf | PARTIAL |
| PW-07 | Christensen, Alleman, McCormick 2020, NREL/TP-5100-75895 | https://permanent.fdlp.gov/gpo246337/75895.pdf | PARTIAL (accelerated storage) |
| PW-08 | Mattson 2017, Stanford Geothermal Workshop, isobutane emissions | https://pangea.stanford.edu/ERE/pdf/IGAstandard/SGW/2017/Mattson.pdf | PARTIAL (three plants) |
| PW-09 | NASA/TM-2010-216263, candidate elastomer seal properties | https://ntrs.nasa.gov/api/citations/20100023279/downloads/20100023279.pdf | PARTIAL |
| PW-10 | "Insights for lifetime predictions of O-ring seals from five-year long-term aging tests," 2020 | ScienceDirect abstract of that title | PARTIAL (abstract; hot ageing) |
| PW-11 | Thandar et al. 2022, urban Myanmar steel, *Int. J. Corrosion* | Wiley open article 10.1155/2022/4301767 | PARTIAL |
| PW-12 | Hammes, University of Georgia shelter occupancy summary, 31 Dec 1963, AD0439396 | DTIC PDF text; re-open later hit a maintenance page | PARTIAL |
| PW-13 | Svaeri, 200-person shelter ventilation, AD0615640, 1965 | DTIC record text | PARTIAL (simulated occupants) |
| PW-14 | WHO Housing and Health Guidelines, 2018, crowding chapter | NCBI Bookshelf NBK535289 text; PDF re-open failed | STRONG on the TB/diarrhoea association; the area threshold is absent |
| PW-15 | Schäfer and Schmidt 2020, copper energy, *Environ. Sci. Technol.* | institute PDF of the paper | PARTIAL (one country's model) |
| PW-16 | Syaifuddin, Suryanto, Suprayitno 2021, recycled PLA, JMEST 5:62–72 | journal abstract page | PARTIAL |
| PW-17 | "Thermal and Mechanical Degradation of Recycled Polylactic Acid Filaments," *Polymers* 2022 | MDPI article page | PARTIAL |
| PW-18 | NASA, 22 Dec 2014, station ratchet print | https://www.nasa.gov/missions/station/space-station-3-d-printer-builds-ratchet-wrench-to-complete-first-phase-of-operations/ | STRONG that this print was not used |
| PW-19 | Volta Foundation, 1 Oct 2024, battery dry rooms | https://volta.foundation/battery-bits/the-not-so-dry-topic-of-battery-dry-rooms | PARTIAL (industry guide) |
| PW-20 | Procedural skill retention meta-analysis, *Psychological Bulletin*, DOI 10.1037/bul0000481 | APA record abstract | PARTIAL (abstract) |

<!-- src: wave3b-power-structure-2026-10-29.md L1 | applies: Prep 6 | skip: 0 -->
- **PW-07** "One week in this test is approximately equivalent to one month" at 43 °C under ASTM D4625, and "this fourfold acceleration in aging has not been verified with modern fuels" (NREL/TP-5100-75895). Low-reserve biodiesel blends "can have high acid number within six weeks (simulated six months)." Water and biocide were not in the test. — PARTIAL. Transfer: do not credit biodiesel with more than about four months unless the induction period is measured.
- **LP-39** still has no months figure for diesel storage life. — PARTIAL. Transfer: the six-month fuel test stays a tiebreak.
- **PW-01** "2500 to 9000 EFC versus 250 to 1500 EFC for NCA cells and 200 to 2500 EFC for NMC cells. Most of the LFP cells had not reached 80% capacity" (Preger et al. 2020, OSTI 1650174). Abort limits "avoid potentially abusive conditions." Abuse outcomes are not in this paper. — PARTIAL. Transfer: LFP's longer cycle span is a cycling result, not an abuse result.
- **PW-02** "The highest concerns of systems installed in the last 10 years appear to be hot spots followed by internal circuitry discoloration." "Encapsulant discoloration was the most common degradation mode, particularly in older systems." (Jordan et al. 2017). LG-08 rates are not re-derived. — PARTIAL. Transfer: inspect hot spots and internal circuitry on newer arrays.
- **LP-44** full report: high-temperature Arrhenius extrapolation "over-estimates material lifetimes," and condition monitoring of induction-time materials "may give little warning of impending end-of-life" (SAND2005-7331). — PARTIAL. Transfer: monitor cable condition; do not trust a catalogue life.
- **PW-03** of 15 major ship fires, "four (27 percent)" were improper hot work and "six (43 percent)" were ship's-force maintenance or bad stowage; stowage "caused or had an increase in severity in 60 percent" (Major Fires Review, 2021). No electrical-origin percentage is stated. — PARTIAL. Transfer: combustibles and hot work dominate the opened shares.
- **PW-04** "more than $4 billion in estimated total damage from 15 major fire incidents" from May 2008 through July 2020, in confined spaces during maintenance (GAO-23-105481). — PARTIAL. Transfer: a closed vessel under maintenance is the high-loss case in this review.
- **PW-05** "all products were found to either cause unwanted tripping or were ineffective at detecting harmful arc-fault events"; one listed inverter detected "only 33% of the 300 W arc-faults" (Johnson et al. 2015). — PARTIAL. Transfer: arc-fault devices both miss arcs and open healthy circuits.
- **PW-06** "significantly greater fire gas toxicity from burning the same mass of halogen containing cable" than from the zero-halogen cables tested (Hull et al. 2008). — PARTIAL. Transfer: halogen-free cable has the lower toxic yield in these burns.
- **LP-53** lower flammable limit "4.0%" by volume. Arithmetic: 0.4/4.0 = 0.10 and 1.0/4.0 = 0.25. — STRONG on the limit. Transfer: the 0.4% and 1% setpoints are 10% and 25% of that limit and stay a tiebreak.
- **PW-08** a maintained binary plant "releases approximately 0.13 g-Isobutane/kWh"; with failures "approximately 1 g-Isobutane/kWh"; losses "almost 300 pounds per day" (Mattson 2017). — PARTIAL. Transfer: do not bring a geothermal working fluid inside the envelope.
- **LG-08** mean 0.8 %/year and median 0.5 %/year. SPECULATIVE arithmetic: 0.008 × 20 = 0.16, and 1 − (0.992)^20 = 0.148. A 20% margin at year 20 does not follow. — SPECULATIVE. Transfer: 20% remains a pad, not a derived must.
<!-- /src -->

<!-- src: wave3b-power-structure-2026-10-29.md L2 | applies: Prep 33; Crisis 30 | skip: 0 -->
- **LG-09** remains the only leak-rate series opened: the Service Module rate rose "to its highest level to date." No second series was opened. — PARTIAL. Transfer: keep trending; do not claim a general warning time.
- **PW-09** silicone seal "compression set values ... increase significantly with test temperature" above refrigerated temperatures "and increase with decreasing temperature for samples tested below 0 °C" (NASA/TM-2010-216263). — PARTIAL. Transfer: do not treat a room-temperature set number as the cold or hot result.
- **PW-10** at 75 °C and 70% compression set, estimated lives "4.5 years, 50 years and 526 years" for HNBR, EPDM, and FKM, while tests shorter than two years "underestimated" a measured EPDM life by 22% to 31% (2020 five-year ageing paper, abstract). — PARTIAL. Transfer: do not adopt the long estimates; short tests run optimistic.
- **PW-11** urban warm sites with high time-of-wetness: carbon steel 8.92 to 17.32 µm/year, category C2 (Thandar et al. 2022). A high-rainfall coastal paper reports rates above category C5. Concrete was not opened. — PARTIAL. Transfer: bare steel in warm humid air is a first-year loss, and the coastal case is the cautious end.
- **EA-62** and **EA-63** remain the only early-warning collapse opened this pass. No further case was opened. — PARTIAL. Transfer: visible distress is still the reason to move people.
- **PW-14** crowding evidence for tuberculosis and diarrhoea was graded "high," and the guideline sets no square-metre threshold: each state "should choose" its own measure (WHO 2018). — STRONG. Transfer: 3.5 m² stays a tiebreak because no outcome threshold in square metres was opened.
- Pipeline weld papers suggest waiting 12 to 48 hours before inspecting the same weld for hydrogen cracks. That is not evidence for inspecting a sister part within one week of a leak. — PARTIAL. Transfer: "within one week" stays a tiebreak.
- No comparative trial of leak-hunt methods in a sealed occupied volume was opened. Pressure decay "detects the presence of a leak" and does not locate it (industry methods note). — PARTIAL. Transfer: a local method is still required; which one is unproven.
<!-- /src -->

# Sources opened (new IDs) (2)

<!-- src: wave3b-power-structure-2026-10-29.md L3 | applies: Prep 31 | skip: 0 -->
- **PW-15** primary copper "51 MJ/kg"; German end-of-life recycling average "28 MJ/kg"; cable scrap "14 MJ/kg" at 0.36 g/g, incineration ash "42 MJ/kg" at 0.00355 g/g (Schäfer and Schmidt 2020). No. 1 scrap is ">99% Cu"; low-grade scrap is "10–88%." — PARTIAL. Transfer: keep high-grade copper; low-grade scrap saves much less energy.
- **NX-19** "operating the FDM process in microgravity has no substantive effect on the material produced" (Prater et al. 2017). The phase-I briefing also records a 17.1% tensile gap and says process differences "preclude a definitive assessment." — PARTIAL. Transfer: a coupon result, not a qualified spare.
- **PW-18** NASA: the station ratchet "will not be used in space" and "will be returned to the ground for analysis" (22 Dec 2014). — STRONG. Transfer: separate a printed demonstration from a part that is used.
- **PW-16** recycled PLA tensile strength fell "20% (13.22 MPa)" over 12 extrusions; "void, flakes, and cracks appeared after the 6th recycle" (Syaifuddin et al. 2021). — PARTIAL. Transfer: recycled feedstock is already damaged by a few cycles.
- **PW-17** after three recycles, horizontal PLA tensile strength "reduced by 38.7%" (*Polymers*, 2022). — PARTIAL. Transfer: use the larger opened loss, not the smaller one.
- **NX-20** spares-mass figures were not in any full text opened this pass. — PARTIAL. Transfer: do not invent a spares mass from a different Owens paper.
- **PW-19** lithium-ion production dry rooms are held near a "−40 °C" dew point because the chemistry "will react with water" (Volta Foundation, 2024). Semiconductor lines are described as a stricter particle class than that dry room. — PARTIAL. Transfer: the habitat's ordinary air is not a cell factory or a chip line. No process is transferred.
- Antarctic maintenance histories naming the machine tools that were used were not found. — PARTIAL. Transfer: the tool-list tiebreak stays a tiebreak.
<!-- /src -->

<!-- src: wave3b-power-structure-2026-10-29.md L4 | applies: Prep 4; Prep 22 | skip: 0 -->
- **PW-12** "Eight square feet per person, exclusive of storage, although uncomfortable, would appear to be adequate" only "under optimal temperature and adequate ventilation" for a two-week shelter test (Hammes 1963). Unit conversion: 8 square feet = 0.74 m². — PARTIAL. Transfer: do not use 0.74 m² as a living-space floor.
- **PW-13** at "3 cfm per person," shelter effective temperature "as high as 90 deg" and "3 cfm is not adequate" (Svaeri 1965, simulated occupants). A human CO2 production figure was not in the readable pages. — PARTIAL. Transfer: 3 cubic feet per minute per person did not hold that shelter.
- **TD-01** skill loss from "d of -0.01 immediately after training to a d of -1.4 after more than 365 days of nonuse" (Arthur et al. 1998, 189 data points). — STRONG. Transfer: a year without practice is already a large loss on this review. Not a habitat trial.
- **PW-20** "half of initial skill acquisition performance gains were lost after approximately 6.5 months for accuracy" (procedural-skill meta-analysis, DOI 10.1037/bul0000481, abstract). — PARTIAL. Transfer: a bound on nonuse, not a drill interval.
<!-- /src -->

<!-- src: wave3b-power-structure-2026-10-29.md L5 | applies: Crisis 29 | skip: 0 -->
- **LP-05** inverters are the highest ticket count and the largest energy loss in the opened fleet, with no hours-down attached. N-1 versus N-2 outage-hours were not computed. — PARTIAL. Transfer: do not invent an outage-hour credit for a second spare source.
- **EA-52** with power off, cabin temperature "dropped to 38 degrees Fahrenheit and condensation formed on all the walls." No open report of a wrong load-shed order was found. — PARTIAL. Transfer: a deep shed makes the volume cold and wet. The shed order is unchanged.
- **LP-33** "trained operators delivered a higher standard of maintenance" at 24 micro-hydro sites; the full paper did not re-open. — PARTIAL. Transfer: train more than one operator. No headcount is added.
- **LP-24** "At Princess Elisabeth Station, three turbines broke" is a secondary review. The operator pages opened this pass do not publish that loss table. — PARTIAL. Transfer: do not promote the secondary count to a primary figure.
<!-- /src -->

WAVE_STATUS: DONE
