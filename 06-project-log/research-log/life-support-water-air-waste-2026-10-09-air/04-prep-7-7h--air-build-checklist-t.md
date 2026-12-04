# Prep 7 §7.H — Air BUILD checklist [T]

- **Design rules**: single-failure tolerance (Prep 7); ≥ 3 O2 sources, ≥ 3 CO2 removal paths (2 regenerable + LiOH); TCC charcoal + catalytic; sensors for O2, CO2, CO, NH3, CH4/H2 %LEL, VOC sum, smoke, each duplicated; ventilation that reaches sleeping spaces (CO2 pockets); crops in a separate air volume with a controlled exchange
- **Materials / spares**: OGA/electrolyser stack spare + H2 sensors (×2 per year of mission, LA-25); deionising beds; CO2 unit valves/heaters/fans/controller boards; sorbent beds (zeolite) every ≤ 2 y (LA-09); amine; LiOH canisters ≥ 90 days (P0-31f; was ≥ 30 days) full crew; slaked lime stock + kiln parts [S]; O2 candles ≥ 30 days full crew + open-type firing holder; stored O2 cylinders + regulators; charcoal for ≥ mission years ÷ 3 changes (LA-25); catalytic oxidiser catalyst; HEPA filters; fans (N+2); duct tape and adapters (LA-27)
- **Sensors / test gear**: calibrated O2 and CO2 meters ×2 + calibration gas; CO, NH3, H2S (waste areas), %LEL meter; colorimetric detector tubes as unpowered backup; smoke detectors
- **Tools**: leak detector; pressure gauges; torque tools; soldering/electronics bench for controller repair [S]
- **Skills**: [E] read O2/CO2 display; use smoke hood; fit a LiOH canister; light an O2 candle safely (drilled with an inert trainer, not live); [T] change sorbent beds, filters, sensors; calibrate gas meters; [S] electrolyser stack, controller boards, kiln for lime regen
<!-- /src -->

## OPERATE and FIX when sealed

<!-- src: life-support-water-air-waste-2026-10-09-air.md L252 | applies: Crisis 3 | skip: 0 -->
<a id="src-lsaa-fix"></a>

##### Crisis 3 — Air monitoring, maintenance, fault trees, degraded modes, rebuild [E/T/S]

###### Evidence (reliability)

- **LA-24** Jones 2017: "more typical MTBFs are about 100,000 hours"; "a full life support system with 10 subsystems would have an MTBF of 1,000 hours, about 42 days" → expect a life-support failure every ~6 weeks; repair capacity is not optional — PARTIAL
- **LA-23** Jones 2016: OGA ~100 events in 6 years (above) — PARTIAL
- **LA-22** Jones 2014: CDRA reliability "slightly decreasing" over time — PARTIAL

###### Maintenance intervals (ISS evidence → habitat default, MISSION TIEBREAK cautious end)

| Item | ISS evidence | Habitat default |
|---|---|---|
| Zeolite sorbent bed | life < 2 y (LA-09) | plan change at 18 months; spare on shelf |
| Charcoal (TCC) | failed ~4.25 y, ISS uses 3 y (LA-25) | change ≤ 3 y or at first condensate-TOC rise |
| Electrolyser H2 sensors | 24 of 100 OGA events (LA-23); tech-demo failures at 3 months (LA-25) | carry ≥ 2 spare sets/year |
| Gas sensor calibration | — | monthly zero/span; swap on drift |
| Fans | — | run-hour log; spare per 2 installed |

###### Fault tree — "CO2 rising" (text)

```
CO2 > 0.2 kPa (7-day) or rising trend
├─ Generation up? → more people / exercise / fire / composting or digester in same air → cut activity, isolate source
├─ Removal down?
│  ├─ Scrubber off/tripped → check power, controller, valves, heater → restart / swap to second unit
│  ├─ Sorbent saturated/dusted → bed hours, ΔP across bed → change bed
│  ├─ Airflow short (fan, blocked duct, filter) → fan current, ΔP → clean/swap
│  └─ Local pocket (sleeping area, no flow) → portable CO2 meter map → move fan / open door
├─ Crops lost photosynthesis? → light failure / crop death → treat as loss of a removal path
└─ If ≥ 0.53 kPa: all units on + LiOH; if ≥ 1.01 kPa: emergency (Crisis 3)
```

###### Fault tree — "O2 falling" (text)

```
pO2 < 19.5 kPa or downward trend
├─ Supply down? → electrolyser trip (H2 sensor, stack, feed water) → swap/repair; meanwhile stored O2
├─ Hidden sink? → curing concrete / new soil / compost / CO2 absorbed by materials (Bio2, CE-07) → find and isolate
├─ Leak with O2-rich make-up wrong? → check make-up gas, pressure log
└─ < 18.6 kPa: stored O2 / candles (rules §7.B #2), reduce activity; < 17.2 kPa: emergency
```

###### Degraded modes (in order)

1. One regenerable CO2 unit down → second carries; reduce exercise; LiOH on standby
2. Both regenerable CO2 down → LiOH / lime canisters on fans; stop crop CO2 enrichment; ration activity
3. Electrolyser down → stored O2 → candles (emergency rules) → crops as long-term
4. Power-shed → keep CO2 removal first (CO2 rises faster in effect than O2 falls), O2 second, TCC third (Crisis 29) — SPECULATIVE ordering, cautious
5. Last resort → reduce crew metabolic load (rest), consolidate into one zone with best air

###### Rebuild from local materials [S] (SPECULATIVE)

- Lime scrubber: re-burn CaCO3 → CaO in a kiln (vent kiln gas outside or to crops), slake with water → Ca(OH)2; spread thin on trays in a fan-driven box; check breakthrough with CO2 meter
- Algae/plant O2: grow under spare lights; sized by BVAD rates (§7.B)
- Charcoal: make activated charcoal from wood/shells by charring + steam activation [S]; lower quality — test against a known VOC
<!-- /src -->

## Gaps (air)

- No outcome source read for a precise upper O2 % at normal pressure (fire) — default #4 is a tiebreak.
- Apollo 13 LiOH document OCR is unreadable; content beyond title not used.
- Chemistry figures (LiOH, lime, chlorate, Sabatier/Bosch stoichiometry) are own arithmetic, not sourced text.
- Algae (spirulina) O2 production per m² not read (MELiSSA CE-05 scales its photobioreactor to one human's O2: 0.84 kg/d).
- Ozone (from UV lamps, electrostatic cleaners) hazard: NIOSH page blocked (403); not covered.
- Hypoxic fire-prevention atmospheres: no outcome source found.
