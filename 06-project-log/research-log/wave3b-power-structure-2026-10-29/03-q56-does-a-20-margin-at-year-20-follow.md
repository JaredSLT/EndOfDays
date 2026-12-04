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

