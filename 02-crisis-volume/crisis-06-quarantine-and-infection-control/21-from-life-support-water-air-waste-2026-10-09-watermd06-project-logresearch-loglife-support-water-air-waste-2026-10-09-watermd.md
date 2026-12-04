# From [`life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md)

<!-- src: life-support-water-air-waste-2026-10-09-water.md L230 | applies: Crisis 3; Crisis 6 | skip: 0 -->
<a id="src-lsww-fix"></a>

##### Crisis 3 / Crisis 6 — Water monitoring, maintenance, fault trees, degraded modes, rebuild [E/T/S]

###### Evidence (maintenance intervals from ISS history)

- **LW-02** ISS: PCPA peristaltic tube failure "after 2185 hours of operation" (2016); SN005 "over 3500 operating hours at the time of the failure (approximately 140% of predicted life)" — PARTIAL
- **LW-02** ISS: catalytic reactor ~2-year life (O-rings); upgraded demo reactor "within the first four (4) days of operations, the Demo Catalytic Reactor failed and was later removed due to an external water leak" (seal mismatch) → a spare that differs from the original is a new failure mode — PARTIAL
- **LW-02** ISS: "Reactor high pressure sensors are used to monitor the start and progression of a potential seal leak" → count repressurisation events as a leak trend — PARTIAL
- **LW-06** ISS: DA failed Oct 2009 from calcium sulfate scaling at 85% recovery → recovery dropped, then pretreat chemistry changed — PARTIAL
- **LA-23** Jones 2016: "Half or more of the Oxygen Generation Assembly problems are due to design errors and common cause failures" (applies to water-side ECLSS too, SPECULATIVE transfer) — PARTIAL

###### Monitoring schedule (SPECULATIVE, MISSION TIEBREAK — cautious end)

| Interval | Check | Who |
|---|---|---|
| Continuous | conductivity/TOC trend on product; tank levels; pump run hours | auto + [T] review daily |
| Daily | free Cl at taps; turbidity after filter; H2S strip at 1+ tap; leak walk-round | [E] |
| Weekly | E. coli (CBT) each string; flow rate per filter; UV lamp hours/intensity; sand-filter head loss | [T] |
| Monthly | membrane integrity / pressure-decay test; O-ring and hose inspection; stock count of spares | [T] |
| Per event | full test set after any repair, contamination, power loss > 24 h | [T] |

###### Fault tree — "Unsafe drinking water" (text)

```
UNSAFE DRINKING WATER
├─ Microbial positive (E. coli / H2S strip)
│  ├─ Residual low? ── Cl < 0.2 mg/L → check dose pump / electrochlorinator / stock strength → re-dose, flush lines, retest
│  ├─ Turbidity high? → sand filter breakthrough (scraped too deep / ripening) or pre-filter torn → bypass to string 2, re-ripen
│  ├─ Membrane breach? → pressure-decay fail → isolate cartridge, replace, disinfect downstream
│  ├─ UV fault? → lamp hours > rating / sleeve fouled / power dips → clean sleeve, replace lamp, boil meanwhile
│  ├─ Biofilm downstream (carbon, storage, taps)? → shock-chlorinate store and lines; replace carbon [LW-15, LW-16]
│  └─ Cross-connection with urine/greywater? → dye or conductivity trace; fix plumbing first
├─ Chemical (taste, odour, conductivity/TOC rising)
│  ├─ Adsorbent/IX bed exhausted → change bed (trend earlier next time) [LW-02]
│  ├─ VOC/siloxane load from air → check cabin air sources [LW-19, -air TCC]
│  └─ Leaching from new parts/hoses → flush; quarantine part
└─ Quantity (not enough water)
   ├─ Leak → isolate by zone valves; pressure test
   ├─ Recovery % down → brine scaling (Ca, SO4) / pump wear → descale, adjust pretreat, lower recovery target [LW-06]
   └─ Condensate down → CHX hydrophobic/fouled, fan fault → dry-out/clean [LW-18]
```

###### Decision levels (who may do what)

- [E] any adult: switch to boiled or reserve water; chlorinate by table; report; shut isolation valves
- [T] water technician: change cartridges/lamps/O-rings; re-ripen sand filter; run E. coli tests; swap pumps
- [S] specialist + second sign-off: change recovery target, change pretreat chemistry, cannibalise parts across strings, return a repaired string to potable service

###### Degraded modes (in order)

1. One string down → other string carries 20 L/p/d floor; hygiene cut first (BVAD hygiene 6.62 of 9.12 kg is the elastic part, LW-01)
2. Both high-tech strings down → string 1 (sand + chlorine) + boil drinking water
3. No power → gravity sand + chlorine stock; solar still/SODIS for drinking (WHO LRVs in §8.B)
4. No chlorine stock → electrochlorinate salt brine [S]; else boil
5. Reserve-only → draw contingency reserve; ration ≥ 5.3 L/p/d accessible for drink + food, never below (EB-27); stop all non-essential use (*revised P0-31a 2026-10-09*)

###### Rebuild from local materials [T/S] (SPECULATIVE except cited LRVs)

- Slow sand / biosand: barrel + washed fine sand + gravel underdrain; ripen ≥ 2–4 weeks; run continuously (LW-11, LW-12)
- Simple still: dark absorber + glass/plastic cover + condensate gutter (solar) or pot + condensing coil (heat); distillate needs residual before storage
- Electrochlorinator: salt brine + inert anodes (graphite or titanium MMO from spares) + DC supply; measure output with DPD before use [S]
- Ceramic pot filter: possible with clay + burn-out material + kiln, but quality uncertain → verify every batch with E. coli test (no source read on field-made ceramic LRV — gap)
<!-- /src -->

