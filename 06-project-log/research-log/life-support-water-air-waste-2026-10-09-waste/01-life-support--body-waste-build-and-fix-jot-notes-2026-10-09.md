# Life support — BODY WASTE: build and fix jot notes (2026-10-09)

*Jot notes. Task t20u, body-waste track. Index and shared sections: [`life-support-water-air-waste-2026-10-09.md`](../life-support-water-air-waste-2026-10-09.md). Companions: [`-water`](../life-support-water-air-waste-2026-10-09-water.md), [`-air`](../life-support-water-air-waste-2026-10-09-air.md). Same labels and precedent rule. WHO 2006 Vol 4 used as an evidence review (its numbers are risk-assessment outputs, not law); quotes from WHO 2006 are from OCR of the scanned PDF, quoted only where the OCR text is clean. Section blocks copied verbatim into the chapters named in each src marker on 2026-10-09 (user decision [P0-31](../../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a–k.*

*Existing rules linked, not repeated: Prep 10 (TH-20 WHO sanitation 2018; TH-21 dampness/mould; hygiene and pest control); Prep 30 (urine struvite NX-16; nutrient balance); faith-composting addendum (phase3) for human remains — separate topic.*

## Placement summary

- Prep 10 §10.A — Quantities per person (faeces, urine, menstrual, trash) [E/T] (new section)
- Prep 10 §10.B — Treatment options compared with pathogen die-off times/temperatures [T/S] (new section)
- Prep 10 §10.C — Gas hazards from waste (NH3, H2S, CH4) in a sealed space [E/T] (new section; Prep 7 TCC cross-ref)
- Prep 10 §10.D / Prep 30 — Multi-barrier safe reuse on crops [E/T] (new section)
- Prep 10 §10.E — Waste BUILD checklist [T] (new section)
- Crisis 3 / Crisis 6 — Waste OPERATE and FIX: monitoring, fault tree, degraded modes, rebuild [E/T] (new subsection)
- Crisis 30 (if outbreak/diarrhoea surge) — waste-system surge line [E/T]

## Section jot notes

<!-- src: life-support-water-air-waste-2026-10-09-waste.md L22 | applies: Prep 10 | skip: 0 -->
<a id="src-lsxw-quantities"></a>

##### Prep 10 §10.A — Quantities per person [E/T]

###### Evidence

- **LW-01** BVAD Rev2 2022 Table 3-31: faecal solids 0.032 kg/CM-d (range 4–102 g), faecal water 0.101 kg; urine solids 0.061 kg, urine water 1.420 kg (0.8–2.45) — PARTIAL
- **LW-01** BVAD Table 4-34 + text: "The feces produced is 123 g/CM-d (Table 4-34) and is 70% water by mass initially."; design (HIDH) "must be capable of collecting and containing an average of 150 grams (by mass) and 150 mL (by volume) of fecal matter per crewmember per defecation at an average two defecations per day"; plus "containment of 1.5 L of diarrhea discharge" — PRECEDENT / PARTIAL
- **LW-01** BVAD: urine devices "capacity to accommodate urine output volume of 3,000 mL/CM on the first flight day and 2,000mL/CM-d after that" — PRECEDENT
- **LW-01** BVAD Table 4-36: menstrual hygiene products 97.2 g/CM-month (listed in waste table) — PARTIAL
- **LX-16** Parodi et al. 2020 (NASA Heat Melt Compactor): missions "generate on average about one kilograms of trash per astronaut per day"; "Uncontained and unprocessed waste is a health hazard and a habitat storage problem." — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST size faeces handling for 300 g and 300 mL per person per day (2 × 150), urine for 2 L/p/d (3 L on day 1 / heat), and an outbreak surge of 1.5 L diarrhoea per event | LW-01 | PRECEDENT / PARTIAL |
| 2 | MUST plan ~1 kg/p/d of non-body trash (packaging, wipes) as its own stream | LX-16 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-waste.md L43 | applies: Prep 10 | skip: 0 -->
<a id="src-lsxw-treatment"></a>

##### Prep 10 §10.B — Treatment options compared [T/S]

###### Evidence — die-off and indicator organisms

- **LX-01** Musaazi et al. 2023 (meta-analysis, 1,382 data points, onsite sanitation): "The overall median T99 values were 4.8 days, 29 days, >341 days, and 429 days for bacteria, viruses, protozoan (oo)cysts, and Ascaris eggs, respectively."; "the storage of fecal sludge for 6 months adequately controls hazards from viruses and bacteria, but much longer storage times or alkaline treatment with urea and low moisture or heat is needed to control hazards from protozoa and helminths" — STRONG (meta-analysis)
- **LX-01** Musaazi 2023: "the application of urea with enough lime or ash to reach a pH of 10 - 12 and a sustained concentration of 2,000 - 6,000 mg/L of non-protonated NH3-N reduced Ascaris eggs more rapidly than without urea" — PARTIAL (lab-scale)
- **LX-02** Pecson et al. 2007 (lab, Ascaris in sludge): "At 50 degrees C, the effect of temperature was dominant, such that no effect of pH or ammonia was observed."; "at 20 degrees C no pH effect was seen over 80 d (very little inactivation occurred)" → cold storage does not kill Ascaris; heat does — PARTIAL–STRONG
- **LX-03** Fidjeland et al. 2015 (model from 4 studies): "The required treatment time was found to decrease 10-fold for each 16 °C temperature increase." — PARTIAL
- **LX-11** WHO 2006 Vol 4 (guideline / evidence review): "thermophilic digestion (50 °C for 14 days) and composting in aerated piles for one month at 55-60 °C (plus 2-4 months of further maturation) are recommended"; "composting at 55-60 °C for 1-2 days is sufficient to kill essentially all pathogens"; "It is common that cold zones form within the digested or compost material, resulting in local areas with less inactivation." — PRECEDENT / PARTIAL
- **LX-11** WHO 2006 Table 4.4 (large-scale): alkaline pH > 9 for > 6 months (temperature > 35 °C and/or moisture < 25%); composting > 50 °C for > 1 week ("Minimum requirement"); incineration "Fully incinerated (<10% carbon in ash)" — PRECEDENT
- **LX-11** WHO 2006 Table 4.5 (storage of dry excreta): 2–20 °C ambient → 1.5–2 years; > 20–35 °C → > 1 year, with "survival of a certain percentage (10-30%) of Ascaris eggs (24 months)" reported in one source — PRECEDENT / PARTIAL
- **LX-11** WHO 2006: "Normal moisture levels do not inactivate Ascaris eggs. Moisture levels below 5% are needed"; "Rewetting may result in growth of Salmonella and E. coli." — PARTIAL
- **LX-11** WHO 2006 helminth target: treated faeces < 1 helminth egg per g total solids (Table 4.2); E. coli < 1000 per g total solids — PRECEDENT
- **LX-04** Vinnerås et al. 2008 (lab, urine): "urine stored at temperatures below 20 degrees C carries a high risk of containing viable viruses"; "the current recommended storage time for urine of 6 months at 20 degrees C or higher is safe for unrestricted use and could probably be shortened, especially for undiluted urine"; ammonia threshold "approximately 40 mM NH(3)" below which organisms persisted much longer — PARTIAL–STRONG
- **LX-11** WHO 2006 Table 4.6 (urine, larger systems): 4 °C ≥ 1 month → viruses, protozoa may remain; 4 °C ≥ 6 months → viruses; 20 °C ≥ 1 month → viruses; 20 °C ≥ 6 months → "Probably none" (all crops); "The urine should preferably not be diluted." — PRECEDENT

