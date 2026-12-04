# 7.3 Fault trees (diagrams-as-text) [T]/[S]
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

<!-- src: life-support-power-2026-10-09.md L616 | applies: Crisis 29 | skip: 0 -->
<a id="src-lp-7-4"></a>

##### 7.4 Swap vs repair (decision rules)
| Situation | Rule | Evidence | Label |
|---|---|---|---|
| Critical-bus device failed | [T] **MUST** swap the whole module (inverter, controller, contactor) to restore service first, then repair the removed unit offline | LP-05 (long outages = biggest loss) | PARTIAL |
| Inverter repair | [S] **SHOULD** try firmware reload → board swap → fan swap; component-level PCB repair only once spares are exhausted | LP-05 | PARTIAL |
| Li-ion cell failure | [S] **MUST** replace the whole module; **MUST NOT** open or rebuild Li-ion modules inside the envelope | LP-09, LP-10, LP-17 | PARTIAL |
| Lead-acid low capacity | [T] **SHOULD** equalise and test; **SHOULD NOT** expect desulfation to save badly sulfated cells; move weak banks to low-priority loads | LP-21, LP-20 | PARTIAL |
| Motor failed (winding) | [S] **MAY** rewind if the core is undamaged; a good-practice rewind loses no meaningful efficiency | LP-30 | PARTIAL |
| LED fixture dark | [T] **SHOULD** check and swap the driver first | LP-03 | PARTIAL |
| Wind turbine blade or bearing failure | [T] **SHOULD** park and secure the turbine; repair only in safe weather with fall protection; never run it unbalanced | LP-24 | PARTIAL |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L631 | applies: Crisis 29 | skip: 0 -->
<a id="src-lp-7-5"></a>

##### 7.5 Degraded-mode ladder (extends existing Prep 6 tiers)
```
TIER H   All sources + storage → full budget
TIER M1  One source lost → drop comfort loads; crop light to minimum photoperiod
TIER M2  Two sources lost / storage < 50% → crop light off except seed/nursery;
         electrolysis O2 continues if possible, else stored O2 per air chapter
         (never combustion-based O2); water recovery batched
TIER L   Critical DC bus only: fire det · fans/scrubbers · potable water · med fridge · lights
TIER 0   Manual: hand pumps · gravity feed · manual CO2 absorbent · chemical light
Trigger DOWN: forecast energy < budget for next 72 h (tiebreak)
Trigger UP:   storage > 80% AND forecast covers next tier for 7 d (tiebreak)
```
- Chemical O₂ generators (oxygen candles) release heat and are a fire hazard. Cross-check with the air chapter; not researched here (gap for this track).
- Load-shed order: keep the existing Prep 6 order. The C29 gap (load order untested) remains open.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L650 | applies: Crisis 29; Prep 31 | skip: 0 -->
<a id="src-lp-7-6"></a>

##### 7.6 Rebuild from scrap — feasibility
| Task | Feasible sealed? | Evidence | Label |
|---|---|---|---|
| Motor rewinding | Yes, with wire, insulation, varnish and a jig [S] | LP-30: "The change in efficiency ranged from -0.5% to +0.3%, with the overall average efficiency change of -0.1%" | PARTIAL (trained shops) |
| Induction motor → generator (micro-hydro, wind) | Yes, with capacitor excitation [S] | LP-31, LP-32 | PARTIAL |
| Small axial-flux PM wind turbine | Yes, with hand tools, but magnets must be in stock; corrosion and maintenance issues | LP-28, LP-29 | PARTIAL |
| Lead-acid refurbishment | Marginal: only "fair" batteries respond | LP-21 | PARTIAL |
| Re-crimp / re-terminate / rewire | Yes [T] | LP-08 | PARTIAL |
| PV module repair | Limited: j-box, connector and bypass diode yes; cells and glass no | LP-06 | PARTIAL |
| Li-ion cell manufacture or rebuild | No | — | SPECULATIVE |
| Power semiconductors, LED chips, PV cells | No (needs industrial fab) | — | SPECULATIVE |
| Copper or aluminium wire from scrap | Re-use yes; drawing new wire not assessed (gap) | — | SPECULATIVE |
<!-- /src -->

---

## 8. Electrical safety for maintainers (Prep 6 §6.4 expansion; Prep 22; Crisis 3)

<!-- src: life-support-power-2026-10-09.md L671 | applies: Prep 6; Prep 22 | skip: 0 -->
<a id="src-lp-8-1"></a>

