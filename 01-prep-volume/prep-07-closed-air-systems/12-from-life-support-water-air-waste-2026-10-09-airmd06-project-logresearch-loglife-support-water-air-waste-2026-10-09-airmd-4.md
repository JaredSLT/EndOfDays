# From [`life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md) (4)
##### Prep 7 §7.F — Fire and oxygen-generator hazards [E/T]

###### Evidence

- **LA-14** Hirsch, Williams, Beeson 2006 (NASA WSTF flammability tests): "Spacecraft fire safety emphasizes fire prevention, which is achieved primarily through the use of fire-resistant materials."; thresholds "show a near linear function of total pressure" → changing pressure or O2 % changes what burns — PARTIAL
- **LA-17** Skinner & Emery 2002 (Mir fire accounts): "You can’tjust open a window to ventilate the room." (Lazutkin); Linenger: "I grabbed the respirator off the wall, activated it, took a breath, and I didn’t get any oxygen." → respirators must be tested; smoke has nowhere to go — PARTIAL
- **LA-16 / LA-18 / LA-20** O2 candle fires/explosions (above) — PARTIAL
- **LA-20** UK MoD 2008: Tireless explosion during "a routine drill" → drills with live O2 generators are themselves an exposure — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST select interior materials for low flammability and low offgassing; keep a material list | LA-14, LA-12 | PARTIAL |
| 2 | MUST place O2 generators, stored O2 and H2 lines away from fuels, oils, sleeping areas; separate fire zones with closable doors | LA-18, LA-20 | PARTIAL |
| 3 | MUST provide emergency breathing (smoke hoods / masks with own O2) at every bunk and work area, function-tested on a schedule | LA-17 | PARTIAL |
| 4 | MUST be able to scrub smoke and CO without opening the envelope (charcoal + catalytic + filter, emergency fan path) | LA-17, LA-13 | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L218 | applies: Prep 7; Crisis 30 | skip: 0 -->
<a id="src-lsaa-leak"></a>

##### Prep 7 §7.G — Pressure and leaks [T]

###### Evidence

- **LW-01** BVAD: nominal leak "0.02 kg/day/module" (twice the 0.01 ground figure to allow for degradation) — PRECEDENT / PARTIAL
- **LG-09** (existing) NASA OIG 2024: ISS PrK leak and cracks → leaks grow and recur — PARTIAL
- Own reasoning (SPECULATIVE): an Earth-bound sealed shelter at ambient pressure leaks both ways; slight over-pressure keeps outside air (smoke, dust, agents) out but costs gas; a pressure trend (barometer vs outside) is the cheapest leak monitor.

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST log internal pressure and O2/N2 make-up use daily; rising make-up = leak hunt | LW-01, LG-09 | PARTIAL |
| 2 | MUST carry leak-finding (ultrasonic detector or soap solution) and sealant/patch kits for every wall type | LG-09 | SPECULATIVE |
| 3 | SHOULD zone the habitat with closable hatches so a leaking zone can be isolated | LG-09 | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L238 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-build"></a>

##### Prep 7 §7.H — Air BUILD checklist [T]

- **Design rules**: single-failure tolerance (Prep 7); ≥ 3 O2 sources, ≥ 3 CO2 removal paths (2 regenerable + LiOH); TCC charcoal + catalytic; sensors for O2, CO2, CO, NH3, CH4/H2 %LEL, VOC sum, smoke, each duplicated; ventilation that reaches sleeping spaces (CO2 pockets); crops in a separate air volume with a controlled exchange
- **Materials / spares**: OGA/electrolyser stack spare + H2 sensors (×2 per year of mission, LA-25); deionising beds; CO2 unit valves/heaters/fans/controller boards; sorbent beds (zeolite) every ≤ 2 y (LA-09); amine; LiOH or lime sized from the 95th-percentile rate for ≥ 90 days full crew; stored O2 cylinders + regulators as the ≥90-day bridge. Candles are emergency-only, not a 30-day stock, and there is no live burn inside the habitat. A kiln belongs outside the breathing volume; otherwise the chemical reserve is finite. Charcoal for ≥ mission years ÷ 3 changes (LA-25); catalytic oxidiser catalyst; HEPA filters; fans (N+2); duct tape and adapters (LA-27)
- **Sensors / test gear**: calibrated O2 and CO2 meters ×2 + calibration gas; CO, NH3, H2S (waste areas), %LEL meter; colorimetric detector tubes as unpowered backup; smoke detectors
- **Tools**: leak detector; pressure gauges; torque tools; soldering/electronics bench for controller repair [S]
- **Skills**: [E] read O2/CO2 display; use smoke hood; fit a LiOH canister; no live candle burn; [T] change sorbent beds, filters, sensors; calibrate gas meters; [S] electrolyser stack, controller boards
<!-- /src -->

