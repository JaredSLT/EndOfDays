# Evidence — specific systems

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

