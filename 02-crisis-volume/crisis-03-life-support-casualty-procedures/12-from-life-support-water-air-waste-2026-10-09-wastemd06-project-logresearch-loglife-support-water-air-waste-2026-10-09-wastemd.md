# From [`life-support-water-air-waste-2026-10-09-waste.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-waste.md)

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

