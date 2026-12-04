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

