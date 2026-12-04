# 2.3 Load-budget worksheet (diagram-as-text) [T]
```
PER-PERSON CONTINUOUS LOAD (W)              keep-alive     full
────────────────────────────────────────────────────────────────
Air: O2 by electrolysis (§2.2)                  310          310
Air: CO2 removal + fans + trace contaminant     ?*           ?*
Thermal: reject 144 W metabolic + all equipment  ?*           ?*
   (ISS ECLSS+TCS ≈ 2,300 W/person, PARTIAL)
Water: recovery + pumps + heating               ?*           ?*
Food light (lamp-grown, LED)                  0 (stores)   2,000–26,000 (plan 25,000 until measured, P0-31c)
Lighting (people), comms, computing            ~50          ~150
Medical (cold chain, O2 concentrator spare)    ~50          ~100
Fire / gas detection, alarms                    ~10          ~10
Cooking, laundry, comfort                         0         ~200
────────────────────────────────────────────────────────────────
* fill from MEASURED device data at commissioning (no verified
  per-subsystem kW found; see Gaps). Do not use nameplate alone.

SIZING CHAIN
  ΣW(full) × 24 h = daily energy (kWh/d)
  × 1/(round-trip storage eff.)  [LFP ~0.9 · lead-acid ~0.8 · H2 0.34]
  × 1/(end-of-life derate)       [PV (1-0.008)^yrs · wind (1-0.016)^yrs]
  × (1 + margin ≥0.20)           [existing tiebreak 6.5-5]
  × N+? firm capacity            [largest source OFF → still meets keep-alive]
  = nameplate generation
```
- H₂ round trip 34% DC-DC from **LP-13** (PNNL 2022 table) — PARTIAL.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L139 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-2-4"></a>

##### 2.4 Defaults — load budget
| # | Default | Evidence | Label |
|---|---|---|---|
| LB-1 | [T] **MUST** write two per-person load budgets, keep-alive and full, before choosing generation | LP-01 “keep alive” concept | PARTIAL |
| LB-2 | [T] **MUST** fill the budget from measured draw at commissioning, not nameplate; re-measure every 12 months | No outcome study; **MISSION TIEBREAK** | SPECULATIVE |
| LB-3 | [E] **MUST** count crop lighting as its own budget line and size it first; if food is lamp-grown, assume the cautious end ≈25 kW/person (range ≈2–26 kW, §2.2) until a pre-seal trial measures site yield per kWh (*revised P0-31c 2026-10-09; prior: "assume ≥2 kW/person until measured"*) | LP-02, LP-01, LP-03, §2.2; planning value **MISSION TIEBREAK** | PARTIAL / SPECULATIVE (planning value) |
| LB-4 | [T] **MUST** count electrolysis O₂ (≈310 W/person) on the keep-alive line if O₂ is made electrically | LP-04, §2.2 | PARTIAL |
| LB-5 | [S] **MUST** size firm capacity so keep-alive is met with the single largest source offline (N-1); **SHOULD** meet keep-alive with the two largest offline (N-2) | Existing Prep 6 open gap N+1 vs N+2; **MISSION TIEBREAK**, cautious end = N-2 for keep-alive | SPECULATIVE |
| LB-6 | [S] **MUST** apply end-of-life derating and ≥20% margin | Existing 6.5-1 and 6.5-5 (LG-08, NX-12/13) | (existing) |
<!-- /src -->

---

## 3. Generation options (Prep 6 §6.1–6.2 expansion; new §6.7)

<!-- src: life-support-power-2026-10-09.md L157 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-3-1"></a>

##### 3.1 Comparison table (sealed-habitat lens)
| Option | Life / degradation | Maintainability with hand tools | Materials & fuel dependence | Main failure modes | Sealed-habitat fit | Label |
|---|---|---|---|---|---|---|
| Solar PV | Modules: 2% miss warranty at 11–12 yr (LP-06); 0.5–0.8 %/yr (LG-08). Failures cluster early (LP-07) | Modules: swap only. Inverters: board/fan swap | No fuel. Cells, glass and semiconductors not fabricable | Inverter (LP-05); j-box, glass, interconnects (LP-06); PID; DC connector/switch heating and fire (LP-08) | Needs surface or skylight; no output when buried or dark | STRONG (field fleets) |
| Wind | 0.2–1.6 %/yr (NX-12/13). Blade fracture and vibration (LP-24) | Locally made turbines can be built and repaired with hand tools (LP-28); corrosion, guy wires, magnets (LP-29) | Steel, copper, NdFeB magnets, resin | Blades, gearbox, lightning, corrosion | Surface mast exposed to outside threats | PARTIAL (Antarctic and rural) |
| Micro-hydro | Long civil life; turbine and generator overhaul | Induction motor as generator (LP-31/32). Trained operators matter (LP-33) | Needs a site with head and flow | Design/manufacture/installation faults; operator turnover (LP-33) | Only with an inside or protected water source | PARTIAL |
| Biogas → engine/CHP or cooking | Plants abandoned: 54% (Nepal, LP-34); 81% functional (Kenya, LP-35) | Mixer, valve and pipe repairs are simple but must be done | Feedstock = waste stream | Mixer, main valve, gas pipe (LP-34); H₂S (LP-36) | Engine = combustion → outside only (§2.2); H₂S hazard | PARTIAL |
| Ground-source heat pump (heat, not electricity) | SPF mean 2.3; range 1.3–3.3 (LP-38) | Refrigerant work = specialist | Electricity in, heat out | Poor design/installation drags SPF down (LP-38) | Good: no combustion; moves heat | PARTIAL |
| Geothermal electricity | **Gap** — no source fetched | — | Site-specific | — | Rarely available | — |
| Fuel cell (H₂) | Telecom backup: 99.5% start reliability (LP-37); stacks assumed 30 yr in LP-13 model | Stack swap; balance of plant | Needs H₂ store; RTE 34% (LP-13) | Start failures, H₂ leaks | H₂ LFL 4% (LP-53) → H₂ storage outside or with detection | PARTIAL |
| Diesel / gas genset | Engine overhaul cycles; fuel degrades (LP-39) | Very hand-tool-repairable [T] | Fuel stock finite; oxidation, microbes, water (LP-39) | Fuel contamination, starting, cooling | Outside the envelope only (§2.2); spinning reserve (LP-27) | STRONG (ops) / PARTIAL (storage life) |
| Small fission (Kilopower/KRUSTY) | TRL 5 ground test, 28 h (LP-22) | None by crew; specialist and regulated | Fuel by state programmes only | — | Conceptual only; not crew-maintainable | SPECULATIVE for habitat |
| RTG (MMRTG) | 110 We; ≥14 yr; Pu-238 half-life 87.75 yr (LP-23) | None | Pu-238 unobtainable | Slow decay of output | Too small (≈110 W) for habitat loads | PARTIAL |
| Flywheel (storage/buffer) | >20 yr calendar life, very high cycles (LP-15) | Specialist (vacuum, bearings) | Steel/composite rotor | Self-discharge 25–55%/24 h (LP-16); rotor burst hazard | Short-term buffer only | PARTIAL |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L176 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-3-2"></a>

