# From [`life-support-water-air-waste-2026-10-09-waste.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-waste.md) (2)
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
Edition-1 default: no faecal solids on raw-eaten crops.
Operative heat rule: about 55 °C through the whole mass for at least 1 week, or the multi-year dry alkaline hold (≥2 years).
Urine: ≥ 6 months ≥ 20 °C storage + 1-month withholding + soil incorporation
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

