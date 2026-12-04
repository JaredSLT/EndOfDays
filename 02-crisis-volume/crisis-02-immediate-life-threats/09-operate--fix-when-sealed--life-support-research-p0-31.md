# Operate & fix when sealed — life-support research (P0-31)

#### From [`life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md)

<!-- src: life-support-power-2026-10-09.md L556 | applies: Crisis 29; Crisis 3; Crisis 2 | skip: 0 -->
<a id="src-lp-7-3"></a>

##### 7.3 Fault trees (diagrams-as-text) [T]/[S]
```
FT-1  CRITICAL BUS DEAD
├─ Is any source/storage live? (meter at main bus)
│   ├─ NO → all sources down → go FT-2 (generation) + start manual tier (hand pumps, gravity)
│   └─ YES → fault between main bus and critical bus
│       ├─ Critical feeder breaker tripped / fuse blown?
│       │   ├─ YES → LOTO downstream · IR-test feeder · find fault (smell/heat/visual)
│       │   │        · reset ONCE only after fault cleared → if re-trips: isolate branch by branch
│       │   └─ NO → contactor/relay failed? (coil voltage present, contacts open)
│       │            → close MANUAL BYPASS · swap contactor
│       └─ Critical battery string isolated by BMS? → read BMS fault → FT-3
└─ Meanwhile: load-shed to tiers 1–3 (fire det, air, water) per existing order

FT-2  GENERATION LOW / ZERO (one source)
├─ PV: irradiance normal?
│   ├─ Inverter/controller faulted? (display/LED/code) ← MOST LIKELY (LP-05)
│   │   ├─ code = bus out of range → check bus, battery, breaker
│   │   ├─ code = over-temp → fans/filters → clean/swap fan
│   │   ├─ code = isolation/ground fault → IR-test strings one by one → damaged cable/connector
│   │   └─ dead/no boot → reload firmware from backup → swap control board → swap unit
│   ├─ One string low? → I-V trace → shading/soiling | bypass diode | connector | broken glass
│   └─ All modules low ~uniformly → soiling · ageing (compare to baseline curve)
├─ Wind: rotor turning? → NO: brake/yaw/bearing/ice · YES, no output: rectifier/slip ring/stator
├─ Hydro: flow? → intake blocked · YES: belt/bearing · voltage collapse: capacitor bank (SEIG)
└─ Genset (outside): fuel (water/microbes/gel) · air · start battery · cooling → FT-6

FT-3  BATTERY ALARM
├─ GAS alarm (H2/CO/HF) or smoke in battery compartment?
│   └─ YES → [E] LEAVE · close compartment · dampers shut · isolate string from OUTSIDE
│          · do NOT re-enter until gas readings clear + PPE/SCBA  → Crisis 2
├─ Over-temperature (one module)?
│   └─ isolate string · stop charge · cool · identify module · replace module (no cell surgery)
├─ Cell imbalance / low capacity?
│   └─ balance charge · capacity test · if < need for 2 months → replace (existing C29-4)
└─ BMS comms lost → treat string as unmonitored → isolate until restored

FT-4  BREAKER TRIPS REPEATEDLY
├─ Trips instantly on reset → short circuit → LOTO · IR-test · find & repair
├─ Trips after minutes/hours → overload → measure load · shed · split circuit
├─ RCD/GFCI trips → earth leakage → unplug loads one by one · wet area? · damaged tool
└─ AFCI trips → arcing → inspect terminations/cords for heat or discolouring; replace
   NEVER: up-rate the breaker · bypass the RCD · hold a breaker closed

FT-5  BURNING SMELL / SMOKE / HOT CONNECTION
├─ [E] raise alarm · isolate at the upstream breaker if safe · leave area if smoke grows
├─ [T] after isolation: thermal scan · find discoloured lug/connector/switch
└─ [T] replace the termination (re-crimp/re-torque), never tape over; log; check siblings

FT-6  GENSET WON'T START / RUNS BADLY (outside envelope only)
├─ Cranks? NO → start battery · starter · solenoid · safety shutdown latched
├─ Cranks, no fire → fuel at injector? → filters blocked (microbes/gel) · water in fuel · air lock
├─ Starts then stops → low oil / high temp / overspeed shutdown → fix cause, don't bypass
└─ Smoke / low power → fuel quality (CRC: polymers/acids) · air filter · injectors
```
<!-- /src -->

#### From [`life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md)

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

