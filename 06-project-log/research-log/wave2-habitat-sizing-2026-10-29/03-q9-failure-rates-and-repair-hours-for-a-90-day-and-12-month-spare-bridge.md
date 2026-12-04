# Q9. Failure rates and repair hours for a 90-day and 12-month spare bridge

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

