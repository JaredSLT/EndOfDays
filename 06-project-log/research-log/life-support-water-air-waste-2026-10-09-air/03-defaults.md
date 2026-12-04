# Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST have ≥ 2 regenerable CO2 removal units of different principle (Prep 7) + non-regenerable LiOH (or lime) for ≥ 90 days full crew (E90 repair window, cautious end; *revised P0-31f 2026-10-09, prior: ≥ 30 days*) | LA-09, LA-25, Prep 7 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST keep a lime-based fallback (stock of slaked lime + a way to re-burn it) for indefinite sealing | own arithmetic | SPECULATIVE |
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
| 5 | MUST adopt SMAC 180-day/1000-day values as alarm limits (precedent only) | LA-13 | PRECEDENT |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L196 | applies: Prep 7; Crisis 2 | skip: 0 -->
<a id="src-lsaa-fire"></a>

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

