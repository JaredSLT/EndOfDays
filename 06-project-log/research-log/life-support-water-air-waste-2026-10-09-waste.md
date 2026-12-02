# Life support — BODY WASTE: build and fix jot notes (2026-10-09)

*Jot notes. Task t20u, body-waste track. Index and shared sections: [`life-support-water-air-waste-2026-10-09.md`](life-support-water-air-waste-2026-10-09.md). Companions: [`-water`](life-support-water-air-waste-2026-10-09-water.md), [`-air`](life-support-water-air-waste-2026-10-09-air.md). Same labels and precedent rule. WHO 2006 Vol 4 used as an evidence review (its numbers are risk-assessment outputs, not law); quotes from WHO 2006 are from OCR of the scanned PDF, quoted only where the OCR text is clean. Section blocks copied verbatim into the chapters named in each src marker on 2026-10-09 (user decision [P0-31](../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a–k.*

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

###### Evidence — specific systems

- **LX-05** Hill & Baldwin 2012 (field comparison): mixed latrine composting toilets "employed no proven pathogen reduction mechanism since solid end-products averaged 71,000±230,000CFU/g (fecal-origin) Escherichia coli"; vermicomposting toilets "reduced E. coli 200±244CFU/g" → ordinary 'composting toilets' rarely get hot; worms do better but still not sterile — PARTIAL
- **LX-06** Piceno et al. 2017 (Haiti thermophilic composting, DNA microarray): typical faecal bacteria "reduced below detection in finished compost"; opportunistic pathogens below detection "with the exception of Clostridium tetani" → spores survive; tetanus immunisation for handlers — PARTIAL
- **LX-07** Cabirol et al. 2002 (bench thermophilic anaerobic digestion): "removed fecal coliforms below 1000 MPN/gTS and helminth eggs down to 0.28 HELarval/gTS, at an HRT of 20 days"; "further research is needed in order to consistently remove helminth eggs" — PARTIAL
- **LX-16** Parodi 2020: Heat Melt Compactor gives "volume reduction, microbial safening and stabilization, water recovery, and radiation shielding material"; product "a sterilized tile" — PARTIAL (trash, not primary faeces processing)
- **LX-17** Young et al. 2020 (HMC gas effluent): heating trash "produces volatile gas compounds that need to be treated before venting to the cabin"; measured "acrolein, carbon disulfide, ammonia, and water vapor" → any heat/pyrolysis processor needs its own off-gas treatment — PARTIAL
- **LX-19** Chen, Ewert, Olson 2023 (trash-to-gas trade study): combustion and steam reforming need a co-reactant; "pyrolysis is a purely thermal degradation process, which can operate as a standalone system; however, a lower percentage of waste is gasified with pyrolysis" — PARTIAL
- **LX-18** McKinley, Borrego, Broyan 2022 (ISS UWMS toilet ops): pretreat dose is a balance between "too little pretreat which may allow a buildup of microbial growth and potential failure of the Urine Processor Assembly (UPA) and too much pretreat which can cause corrosion"; fan separator "failed to spin" and a "locked rotor" fault was cleared by swapping in the flown spare; Odor Bacteria Filter "did not pass the verification of the requirement of an 84 crew-day capacity for odor control" — PARTIAL
- **LA-25** Brown 2026 (ISS toilet history): "the dose pump failed to dispense pretreat. It was determined that the PEEK material in the check valve is not compatible with pre-treat"; a legacy spare then "failed to dispense pretreat again"; then "another failure occurred with the Controller which took the entire UWMS system down" → chemical compatibility of every wetted part with urine pretreat must be proven over time; keep a non-powered fallback toilet — PARTIAL

###### Options compared (synthesis; LRV/time from the evidence above; SPECULATIVE where not cited)

| Option | Kills what, how fast | Inputs | Hazards in a sealed space | Repairable? |
|---|---|---|---|---|
| Urine diversion + sealed storage (undiluted) | bacteria fast; viruses need ≥ 6 months at ≥ 20 °C (LX-04, LX-11) | containers, time, warmth | NH3 off-gas if not sealed; scaling of pipes (struvite) | YES |
| Dry storage / desiccation of faeces (+ ash/lime) | bacteria, viruses ~6 months; protozoa/Ascaris need much longer, heat, pH > 9 + NH3 (LX-01, LX-11) | lime/ash 200–500 mL per use (WHO), dry cover | dust, rewetting regrowth, flies | YES |
| Alkaline + urea (ammonia sanitisation) | Ascaris faster at pH 10–12 + NH3 2,000–6,000 mg/L (LX-01, LX-03) | lime/ash + urea (urine) | NH3 gas in cabin air | YES (lime regen in kiln, see -air) |
| Thermophilic composting (≥ 50–60 °C) | essentially all pathogens at 55–60 °C 1–2 days; WHO uses 1 month + maturation (LX-11); spores survive (LX-06) | carbon bulking, air, turning, volume | NH3, CO2, heat, O2 consumption; cold zones | YES — but hard to hold temperature at small scale (LX-05) |
| Vermicomposting | better than plain latrine composting (LX-05); not sterile | worms, bedding, moisture | flies, mites; low risk gases | YES |
| Anaerobic digestion (thermophilic 50–55 °C) | helminths to ~0.3/gTS at 20 d (LX-07); mesophilic weaker | heat, tank, gas handling | CH4 (explosive 5.3–14%), H2S (toxic), CO2 (LX-12, LX-13, LX-14, LX-15) | PARTIAL |
| Heat (pasteurise/dry ≥ 60–70 °C, or HMC-type melt) | Ascaris dominated by temperature (LX-02); 10× faster per +16 °C (LX-03) | power/heat | off-gas: acrolein, CS2, NH3 (LX-17) | PARTIAL |
| Incineration / pyrolysis | complete if < 10% carbon in ash (LX-11) | O2 (combustion) or heat (pyrolysis) | CO, smoke, O2 use — DANGEROUS inside a sealed volume | NO inside envelope |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST divert urine from faeces at source; store urine undiluted, sealed, ≥ 6 months at ≥ 20 °C before use on crops for others; ≥ 1 month for own-household non-raw crops. In a habitat every crop is shared, so the 6-month rule applies to all crop use (*P0-31i 2026-10-09*) | LX-04, LX-11 | PARTIAL–STRONG |
| 2 | MUST treat faeces by a HEAT step (≥ 55 °C through the whole mass for ≥ 1 week, or ≥ 50 °C thermophilic digestion ≥ 14 days) OR ≥ 2 years dry alkaline storage before ANY crop use; verify < 1 viable helminth egg/g TS where testable | LX-01, LX-02, LX-11 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 3 | MUST NOT treat an ordinary composting toilet as sanitising | LX-05 | PARTIAL |
| 4 | MUST add lime or ash after every defecation in dry systems (pH > 9) | LX-11, LX-01 | PRECEDENT / PARTIAL |
| 5 | MUST NOT burn waste inside the sealed envelope | LX-11 (incineration), -air (CO, O2) | MISSION TIEBREAK — SPECULATIVE |
| 6 | SHOULD use a sealed, vented, heated processor (drying/pasteurising) with its own off-gas charcoal + catalytic treatment if power allows | LX-16, LX-17 | PARTIAL |
| 7 | MUST immunise all waste handlers against tetanus (Prep 12 cross-ref) | LX-06 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-waste.md L99 | applies: Prep 10 | skip: 0 -->
<a id="src-lsxw-gas"></a>

##### Prep 10 §10.C — Gas hazards from waste in a sealed space [E/T]

###### Evidence

- **LX-09** Guidotti 1996 (review): H2S is a hazard in "sewage treatment and manure-containment operations"; "H2S provides little opportunity for escape at high concentrations because of the olfactory paralysis it causes, the steep exposure-response relationships, and the characteristically sudden loss of consciousness it can cause which is colloquially termed 'knockdown.'" — STRONG (consistent occupational evidence)
- **LX-10** Guidotti 2010 (review): H2S is "a relatively common, frequently lethal, and unique occupational hazard" — PARTIAL–STRONG
- **LX-14** NIOSH Pocket Guide (H2S, precedent): IDLH "100 ppm"; REL "C 10 ppm (15 mg/m 3) [10-minute]"; "Sense of smell becomes rapidly fatigued & can NOT be relied upon to warn of the continuous presence of H 2 S."; relative gas density 1.19 (heavier than air) — PRECEDENT
- **LX-08** Hallam et al. 2012 (case + Iowa FACE data): "A male worker entered an underground manure pit and lost consciousness. His coworker tried to rescue him and also lost consciousness in the pit."; "In most of the cases associated with sewage or livestock waste handling, victims died of asphyxiation." → rescuer deaths are the pattern — PARTIAL
- **LX-12** Manga & Muoghalu 2024 (systematic review): "CH4 emissions from pit latrines range from 0.77 to 20.30 g CH4/cap/day"; septic tanks "0.06-110.13 g CH4/cap/day" → a sealed habitat with stored wet faeces makes methane continuously — PARTIAL
- **LX-15** PubChem (methane): "Lower flammable limit: 5.3% by volume; Upper flammable limit: 14.0% by volume." — PARTIAL (reference data)
- **LA-13** SMAC: C1–C4 alkanes ceiling "10% LEL"; ammonia 3 ppm for 7 d → 1000 d — PRECEDENT
- **LX-13** Mutegoa & Sahini 2023 (review): digestion produces "hydrogen sulfide, ammonia, carbon dioxide, siloxanes and halogens"; H2S is "noxious to humans and corrosive to various appliances and metal pipes"; microaeration recommended to suppress H2S — PARTIAL
- Own arithmetic (SPECULATIVE): 4 people × 20 g CH4/day (pit-latrine high end) = 80 g/d ≈ 0.11 m³/d CH4; in a 500 m³ volume with no removal that reaches 10% LEL (0.53%) in ~24 days → catalytic oxidiser or outside vent is mandatory for any wet faecal storage.

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST keep waste storage/processing in its own ventilated, negative-pressure zone with its exhaust through charcoal + catalytic oxidiser (or vented outside) | LX-12, LX-13, LA-13 | PARTIAL |
| 2 | MUST fit fixed H2S, NH3 and %LEL (CH4) alarms in waste zones; personal H2S monitors for anyone entering tanks | LX-09, LX-14 | PARTIAL |
| 3 | MUST NOT enter any tank/pit/digester without a line, a standby person outside, and supplied air; NO unprotected rescue | LX-08, LX-09 | STRONG |
| 4 | MUST NOT rely on smell to detect H2S | LX-09, LX-14 | STRONG |
| 5 | SHOULD prefer aerobic or dry treatment over anaerobic digestion inside the envelope; if digesting, microaerate and scrub H2S | LX-13 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-waste.md L127 | applies: Prep 10; Prep 30 | skip: 0 -->
<a id="src-lsxw-reuse"></a>

##### Prep 10 §10.D / Prep 30 — Multi-barrier safe reuse on crops [E/T]

###### Evidence

- **LX-11** WHO 2006 Table 4.3 (log reductions per barrier): excreta storage without fresh additions 6; pathogen die-off over a one-month withholding period 4–6 (OCR shows 46, dash lost; check print); produce washing with water 1; produce peeling 2; produce cooking 6–7; washing in detergent removes helminth eggs "by 1-2 log units" — PRECEDENT / PARTIAL
- **LX-11** WHO 2006: "A withholding period of one month should be applied, i.e. one month should pass between fertilization and harvest."; "Treated excreta and faecal sludge should be worked into the soil as soon as possible and should not be left on the soil surface."; "Improperly sanitized excreta or faecal sludge should not be used for vegetables, fruits or root crops that will be consumed raw" — PRECEDENT
- **LX-11** WHO 2006 (urine): "The urine should be applied using close-to-the-ground fertilizing techniques, avoiding aerosol formation" — PRECEDENT
- **LX-11** WHO 2006: "Equipment used for, for example, transportation of unsanitized faeces should not be used for the treated (sanitized) product." — PRECEDENT
- **NX-16** (existing) urine struvite (Prep 30) — PARTIAL
- **LW-23** Manukovsky 2005 (BIOS-3): "To compensate for the removal of nitrogen from the system in urine and feces, it is necessary to introduce food and a nitrogen-containing additive." → if waste is NOT recycled to crops, nitrogen leaves the loop — PARTIAL
- **LW-24 / LW-20** Lunar Palace 1: "20.5% nitrogen recovery from urine, 41% solid waste degradation" → even a dedicated BLSS recovered only a fifth of urine N — PARTIAL

###### Barrier stack (worked example, SPECULATIVE sums of WHO 2006 values)

```
Target for raw-eaten crops ≈ 6 log for faeces (WHO 2006 Vol 4 reasoning)
  Treatment: thermophilic compost ≥ 55 °C ≥ 1 week ........... ~6 (validated if temperature logged everywhere)
  + Worked into soil, 1-month withholding .................... 4–6 (WHO Table 4.3)
  + Wash produce (detergent then clean water) ................ 1–2
  = ≥ 11 log → margin for cold-zone failures
Urine: ≥ 6 months ≥ 20 °C storage + 1-month withholding + soil incorporation
Root crops / leafy greens eaten raw: use only urine or fully heat-treated faeces; others → fruit trees, grains, fibre crops
```

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST stack ≥ 3 barriers for any excreta-derived fertiliser on food: validated treatment + 1-month withholding + produce washing (and cooking where possible) | LX-11 | PRECEDENT / PARTIAL |
| 2 | MUST keep separate tools, containers and gloves for raw vs treated material; log every batch (date, temperature profile, destination bed) | LX-11 | PRECEDENT |
| 3 | SHOULD return urine N to crops (stored urine or struvite) to slow nitrogen loss (Prep 30) | LW-23, LW-24, NX-16 | PARTIAL |
| 4 | MUST NOT apply excreta products by spraying (aerosol) inside the habitat | LX-11 | PRECEDENT |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-waste.md L164 | applies: Prep 10 | skip: 0 -->
<a id="src-lsxw-build"></a>

##### Prep 10 §10.E — Waste BUILD checklist [T]

- **Design rules**: urine-diverting toilets (≥ 1 per 6 people + 1 spare; SPECULATIVE ratio); separate sealed urine tanks (≥ 6 months' volume × 2 to allow batch storage: 2 L/p/d × 180 d × 2 ≈ 720 L/person); faeces chambers that alternate (one filling, one resting/treating); waste zone under negative pressure with its own exhaust treatment; no plumbing link between waste and potable water
- **Materials / spares**: toilet fans and separators (ISS UWMS fan seized, LX-18); odour/bacteria filters (capacity was short on ISS, LX-18); pretreat chemical if urine goes to a distiller (balance dose — corrosion vs microbial growth, LX-18); lime/ash stock (200–500 mL per use per WHO → ~0.5–1 L/p/d); urea source = urine itself; thermometers (probe, ≥ 3 per pile/vessel); compost bulking material (wood shavings, straw); worm starter culture; insect screens; drums with gas-tight lids
- **Gas safety**: fixed H2S/NH3/%LEL detectors; personal H2S monitors; supplied-air or SCBA set for tank entry; harness + line
- **Test gear**: pH strips/meter (target > 9 for alkaline treatment); microscope + flotation kit for helminth eggs [S]; E. coli test (shared with -water)
- **PPE**: gloves, aprons, eye protection, hand-wash stations at every waste point; tetanus vaccination (LX-06)
- **Skills**: [E] using a diversion toilet correctly, adding cover material, hand hygiene; [T] compost temperature management, urine storage batching, gas-detector use, confined-space rules; [S] helminth egg counts, digester/processor operation
<!-- /src -->

## OPERATE and FIX when sealed

<!-- src: life-support-water-air-waste-2026-10-09-waste.md L179 | applies: Crisis 3; Crisis 6 | skip: 0 -->
<a id="src-lsxw-fix"></a>

##### Crisis 3 / Crisis 6 — Waste monitoring, fault tree, degraded modes [E/T]

###### Monitoring (MISSION TIEBREAK — SPECULATIVE intervals)

| Interval | Check |
|---|---|
| Continuous | H2S, NH3, %LEL in waste zone; zone pressure negative |
| Daily | compost/processor temperatures at ≥ 3 points (core, edge, bottom); urine tank levels and labels (fill date) |
| Weekly | pH of alkaline chambers; fly/pest check; fan and filter state |
| Per batch | release only with full temperature log (≥ 55 °C ≥ 1 week everywhere) or storage time met; E. coli/helminth test where possible |

###### Fault tree — "Waste system unsafe" (text)

```
WASTE HAZARD
├─ Gas alarm (H2S / NH3 / CH4)
│  ├─ Exhaust fan or treatment down → restore fan; evacuate zone; no entry without supplied air [LX-08, LX-09]
│  ├─ Anaerobic pockets (wet faeces, sealed piles) → add bulking/air; microaerate digester [LX-13]
│  └─ Urine tank open / leaking → seal; neutralise spills
├─ Pathogen risk (batch failed temperature or time)
│  ├─ Cold zones → turn pile, insulate, re-heat; restart the clock [LX-11]
│  ├─ Rewetted dry material → regrowth risk → re-treat [LX-11]
│  └─ Faeces in urine stream → treat that urine as faeces-grade (prolonged storage) [LX-11]
├─ Diarrhoea outbreak (surge)
│  └─ Surge containment 1.5 L/event [LW-01]; dedicated toilet; lime every use; no reuse of that period's output on raw crops
└─ Mechanical (fan seized, separator, pump)
   └─ Swap spare [LX-18]; fallback to bucket + lime + sealed drum
```

###### Degraded modes (in order)

1. Processor/heat down → dry alkaline storage (lime/ash every use), sealed drums, label dates; no crop use until storage time met
2. Toilets down → bucket system: separate urine container + faeces bucket with lime/ash cover, tight lid, into sealed drum
3. Exhaust treatment down → reduce wet storage; seal drums; ventilate waste zone through spare charcoal; consider outside vent if safe
4. Space full → compact, dry, stack drums; heat-dry to cut mass (70% of faeces is water, LW-01) — the dried water can return to the water loop after treatment
<!-- /src -->

## Gaps (waste)

- WHO 2006 Vol 4 tables were OCR'd from a scan; numbers (especially Table 4.3 "4–6" log) need a print re-check.
- No source read on helminth-egg testing in field kits (microscopy skills, detection limits).
- No source read on fly/vector control specific to closed habitats beyond Prep 10.
- Heat-drying energy per kg faeces not sourced (power budget gap).
- No human-crew BLSS run has published closed faeces-to-food recycling with pathogen verification over > 1 year.
