# From [`life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md)

<!-- src: life-support-power-2026-10-09.md L556 | applies: Crisis 29; Crisis 3; Crisis 2 | skip: 0 -->
<a id="src-lp-7-3"></a>

##### 7.3 Fault trees (diagrams-as-text) [T]/[S]
```
FT-1  CRITICAL BUS DEAD
├─ Is any source/storage live? (meter at main bus)
│   ├─ NO → all sources down → go FT-2 (generation). The manual tier was not designed; the crisis card goes to refuge. Gravity feed is about 1 g only. A bag of absorbent does not scrub unless air moves
│   └─ YES → fault between main bus and critical bus
│       ├─ Critical feeder breaker tripped / fuse blown?
│       │   ├─ YES → LOTO downstream · IR-test feeder · find fault (smell/heat/visual)
│       │   │        · reset ONCE only after fault cleared → if re-trips: isolate branch by branch
│       │   └─ NO → contactor/relay failed? (coil voltage present, contacts open)
│       │            → close MANUAL BYPASS · swap contactor
│       └─ Critical battery string isolated by BMS? → read BMS fault → FT-3
└─ Meanwhile: shed in one order only: breath (fans and scrubber), then heat rejection (not comfort HVAC), then water, then everything else

FT-2  GENERATION LOW / ZERO (one source)
├─ PV: irradiance normal?
│   ├─ Inverter/controller faulted? (display/LED/code) ← MOST LIKELY (LP-05)
│   │   ├─ code = bus out of range → check bus, battery, breaker
│   │   ├─ code = over-temp → fans/filters → clean/swap fan
│   │   ├─ code = isolation/ground fault → IR-test strings one by one → damaged cable/connector
│   │   └─ dead/no boot → paper card: meter, bypass, swap. Firmware reload is not the first step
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

