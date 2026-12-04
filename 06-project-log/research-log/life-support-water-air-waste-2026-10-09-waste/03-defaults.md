# Defaults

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
