# From [`life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md) (3)
##### Prep 7 §7.C — CO2 removal options [T/S]

###### Evidence

- **LA-09** James 2011 (ISS ops analysis): "CDRA failures are not uncommon"; "Each CDRA requires approximately 900W of electrical power and 200-1000W of heat load rejection"; desiccant/adsorbent bed life "averages less than 2 years of nominal operations" from "internal Zeolite Dust accumulation leading to eventual flow occlusion" — PARTIAL
- **LA-22** Jones 2014: "The ISS failure rate has been approximately constant over time. The ISS CDRA reliability has been slightly decreasing." → no reliability growth without an active fix programme — PARTIAL
- **LA-25** Brown 2026: TAS (amine) failures "drove the replacement of components (Desiccant Wheel, System Controller, Bulk Water Save Valve)"; FBCO2 "due to an error in the transference of design data, the spare pump did not contain an internal valve"; CDRAs kept "to retain redundancy and enable short periods of high crew loading" — PARTIAL
- **LA-27** LeBlanc 1970 (NASA, Apollo 13 LiOH canister breakthrough test): ground test of the improvised CM-canister fit used on Apollo 13 → improvisation needs a breakthrough test (document OCR is garbled; title-level citation only) — PARTIAL
- **LA-07** Rodeheffer 2018: submarines run 2000–5000 ppm (0.2–0.5 kPa) routinely → amine/scrubber fleets accept that level — PARTIAL
- Own arithmetic (SPECULATIVE, figures already printed): 1.31 ÷ 0.92 ≈ 1.42 kg LiOH per person-day theoretical (more in practice); lime 1.68 × 1.31 ≈ 2.20 kg per person-day. The 1.2 kg and ~1.8 kg lines used the mean 1.085 kg and are not the reserve size. A kiln belongs outside the breathing volume; otherwise the chemical reserve is finite.

###### CO2 options compared

| Option | Power | Consumables | Failure modes | Sealed repair? |
|---|---|---|---|---|
| LiOH canisters | none (fan only) | 1.31 ÷ 0.92 ≈ 1.42 kg/p/d theoretical (more in practice); the 1.2 kg line is not the reserve size | channelling, breakthrough, caustic dust | NO (store) |
| Lime (Ca(OH)2 / soda lime) | fan | 1.68 × 1.31 ≈ 2.20 kg/p/d; a kiln belongs outside the breathing volume, otherwise the reserve is finite | dust, moisture sensitivity | PARTIAL |
| Amine (TAS / submarine scrubbers) | medium-high | amine degrades; water | wheels, valves, controllers (LA-25); amine vapours in air | spares |
| Zeolite molecular sieve (CDRA, FBCO2) | ~900 W + heat (LA-09) | beds life < 2 y (dust) | valves, heaters, dust occlusion, pumps; spares mismatch (LA-25) | spares |
| Plants / algae | light power | none | crop loss; O2/CO2 drift (Bio2) | YES (seeds) |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST have ≥ 2 regenerable CO2 removal units of different principle (Prep 7) + non-regenerable LiOH (or lime) for ≥ 90 days full crew (E90 repair window, cautious end; *revised P0-31f 2026-10-09, prior: ≥ 30 days*) | LA-09, LA-25, Prep 7 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | The chemical reserve is finite unless a kiln is outside the breathing volume. Do not use an in-envelope kiln as the path for indefinite CO2 removal. Size LiOH or lime from the 95th-percentile arithmetic above, not from the mean | own arithmetic | SPECULATIVE |
| 3 | MUST verify every spare against the installed unit (fit + function test) at receipt | LA-25 | PARTIAL |
| 4 | MUST pre-build adapters for every scrubber cartridge type to every fan/duct, and test them | LA-27 | PARTIAL |
| 5 | SHOULD plan replacement sorbent beds every ≤ 2 years for zeolite units | LA-09 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L149 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-sabatier"></a>

##### Prep 7 §7.D — Closing the O2 loop: Sabatier / Bosch [S]

###### Evidence

- **LA-11** Barta et al. 2020 (NASA COSPAR presentation): Sabatier "Only about ~50% of the O2 from metabolic CO2 can be recovered based on this H2 limitation."; Bosch "Approaches 100% efficiency in recovery of O2 from CO2" but "Requires expendable catalyst as a consumable"; "Advanced technologies generally don’t trade … well for mission duration < 400-500 days" (two-column slide text) — PARTIAL
- **LW-02** ISS: Sabatier "not been in service since October 2017"; **LA-25**: re-flight project cancelled ("technical and programmatic issues") → CO2 reduction is the least mature link — PARTIAL
- Own arithmetic (SPECULATIVE): per person/day, electrolysis H2 0.112 kg; Sabatier needs 0.199 kg H2 to reduce all 1.085 kg CO2 → ~56% of CO2 reduced, returning ~0.50 kg water; vents ~0.2 kg CH4 (flammable; SMAC C1–C4 limit = 10% LEL, LA-13). Bosch needs ~0.099 kg H2 → all CO2 reduced but leaves ~0.30 kg solid carbon/p/d to remove.

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST NOT depend on CO2 reduction for survival; treat it as a water/O2 saver only | LA-11, LW-02, LA-25 | PARTIAL |
| 2 | MAY add Sabatier for missions ≥ 400–500 days if spares and an outside vent for CH4 exist | LA-11 | PARTIAL |
| 3 | MUST budget the loss: without reduction, ~1 kg water/p/d becomes O2 + lost H2 (see -water §8.A #3) | own arithmetic | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L169 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-tcc"></a>

##### Prep 7 §7.E — Trace contaminants and off-gassing [T/S]

###### Evidence

- **LA-12** Perry 2017 (NASA/TP, ISS assembly TCC history): "offgassing rates from more than 60% of materials used on board spacecraft tend to decay over time"; Unity methanol generation rate "decreased by approximately 90%" → new habitats are dirtiest at first; plan a bake-out / flush-out — PARTIAL
- **LA-25** Brown 2026: ISS charcoal filters "were removed when water data showed they had run to failure, at about 4.25 years run time"; "For conservatism, the ISS program accepted a 3-year operational life on the charcoal filters." → breakthrough first showed up in the WATER (condensate TOC) — PARTIAL
- **LW-19** Perry & Kayatin 2017 (siloxane fate): siloxanes from materials and personal-care products load the condensate → choose personal-care products without volatile siloxanes — PARTIAL
- **LA-13** Ryder 2022 (NASA SMAC Rev B, precedent, 1 h / 24 h / 7 d / 30 d / 180 d / 1000 d, ppm): ammonia 30 / 20 / 3 / 3 / 3 / 3; carbon monoxide 425 / 100 / 55 / 15 / 15 / 15; formaldehyde 0.8 / 0.5 / 0.1 / 0.1 / 0.1 / 0.1; hydrogen 4100 (all to 180 d); C1–C4 alkanes "10% LEL"; and "Carbon dioxide (CO2) SMACs have been deleted" (managed on performance/health risk) — PRECEDENT
- **LA-13** SMAC: alkane ceiling at 10% LEL because "Toxicity of these flammable gases occurs at much higher levels than the explosive hazard" — PRECEDENT
- **LW-01** BVAD Table 4-81 (precedent): ISS combustion-product monitoring CO 5–1000 ppm, HCN 1–50, HCl 1–50, HF 1–50 ppm → fire gases need their own sensors — PRECEDENT
- **LW-25** Wheeler 1996: crop chamber tracked "the build-up of ethylene and other volatile organic compounds in the atmosphere" → crops add their own trace gases — PARTIAL
- **LG-03** (existing) Allen 2003 Bio2 trace gases — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST run two TCC paths: activated charcoal (replace ≤ 3 y or on breakthrough) + catalytic oxidiser (for CH4, CO, H2) | LA-25, LA-13 | PARTIAL |
| 2 | MUST pre-condition the sealed space (heat + ventilate before sealing) and screen materials for offgassing | LA-12 | PARTIAL |
| 3 | MUST monitor continuously: O2, CO2, CO, NH3 (waste areas), CH4/H2 (as % LEL), and one VOC sum; plus grab samples monthly | LA-13, LW-01 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 4 | SHOULD ban volatile-siloxane personal care products and aerosols | LW-19 | PARTIAL |
| 5 | A SMAC table is precedent, not a MUST alarm limit. The one CO note that stays is the labelled tiebreak already in this file | LA-13 | PRECEDENT |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L196 | applies: Prep 7; Crisis 2 | skip: 0 -->
<a id="src-lsaa-fire"></a>

