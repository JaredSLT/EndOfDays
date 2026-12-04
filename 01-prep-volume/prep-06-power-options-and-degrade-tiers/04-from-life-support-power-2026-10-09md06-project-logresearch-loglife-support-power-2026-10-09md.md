# From [`life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md)

<!-- src: life-support-power-2026-10-09.md L64 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-2-1"></a>

##### 2.1 Evidence
- **LP-01** BVAD Rev2 (NASA 2022):
  - "Some minimum or “keep alive” level of power is required in any human mission to assure crew survival and higher levels will be required for comfort and mission objectives." → Two budgets: keep-alive and full — PARTIAL (spacecraft design reference).
  - Table 3-2 (ISS): ECLSS 5.31 kW · TCS 8.72 kW · EPS 2.02 kW. → ECLSS ÷ 6 crew ≈ 0.9 kW/person; ECLSS + TCS ≈ 2.3 kW/person — PARTIAL (microgravity; ISS crew size taken from LP-04 "entire six crew").
  - O₂ consumed 0.895 kg/CM-d; total metabolic heat load 12.426 MJ/CM-d → ≈ 144 W heat per person to reject (arithmetic) — STRONG (physiology reference value).
  - Plant growth (LP-01): growing area 65.29 m²/CM for an all-ELS-crop diet; "Reference values for biomass production per unit energy range from 1.6 g/kWh ... to 10 g/kWh"; "Note that lamp and ballast values in Table 4-88 have not been updated based on modern LED lighting." → PARTIAL.
- **LP-02** Righini et al. 2024 (soy in a vertical farm): "total yearly protein requirement of a reference adult would be 20 m2 of crop area, 2.4 m3 of water and 16 MWh of electricity" → 16 MWh ÷ 8,760 h ≈ **1.83 kW continuous per person, for protein only** — PARTIAL (one crop, modelled from a controlled-environment trial).
- **LP-03** Kusuma, Pattison, Bugbee 2020:
  - Fixture efficacy limits "3.4 µmol J −1 for white + red fixtures, and 4.1 µmol J −1 for blue + red".
  - "A typical L70 for LED fixtures is 50,000 h".
  - "catastrophic failure of the LED driver, which often fails before the LEDs have reached the L70".
  - → Efficacy has a hard ceiling; the driver is the weak link — STRONG (physics and engineering review).
- **LP-04** Schaezler & Cook 2015 (ISS O₂):
  - "Electrolysis is the primary means for replacing metabolic consumption of oxygen."
  - The Elektron can "produce enough oxygen to support the entire six crew onboard the ISS".
  - → Electrolysis oxygen is an electrical load — STRONG (ISS ops).
- **Gap:** no verified per-subsystem kW for the OGA/CDRA/WPA. BVAD gives only the ECLSS aggregate.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L86 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-2-2"></a>

##### 2.2 Arithmetic (all SPECULATIVE in detail, directionally STRONG)
- **Electrolysis O₂ power per person:**
  - 2 H₂O → 2 H₂ + O₂; HHV 285.8 kJ/mol H₂O.
  - 1 kg O₂ = 31.25 mol O₂ = 62.5 mol H₂O → 17.9 MJ = **4.96 kWh/kg O₂ theoretical**.
  - At 60% system efficiency (assumption) ≈ 8.3 kWh/kg × 0.895 kg/d ≈ 7.4 kWh/d ≈ **~310 W continuous per person**.
  - At 70% ≈ 265 W. The ≈310 W figure is a speculative worked example (60 % efficiency is an assumption, and it uses the mean oxygen rate). It is not a MUST and it is not the cautious end.
- **Combustion O₂ draw (why combustion must be outside):**
  - Diesel ≈ CH₁.₈ → ~3.4 kg O₂ per kg fuel (stoichiometric).
  - 10 kWe genset at ~30% efficiency (fuel ~42.8 MJ/kg) ≈ 2.8 kg fuel/h → ≈ 9.6 kg O₂/h ≈ 230 kg O₂/d.
  - That equals the O₂ use of ≈ **257 people** at 0.895 kg/CM-d.
  - Plus CO, NOx, particulates (see DL-15/DL-16).
- **Electric-lit food (order of magnitude):**
  - Full diet ≈ 0.6–0.8 kg dry edible/person-d (assumption); harvest index ~0.5 → 1.2–1.6 kg biomass/d.
  - At BVAD 10 g/kWh → 120–160 kWh/d (5–6.7 kW). At 1.6 g/kWh → 750–1,000 kWh/d (31–42 kW).
  - BVAD values are older lamp tech (HPS ≈ 1.7 µmol/J vs LED 2.7–4.1, LP-03) → modern LED roughly ÷ 1.6–2.4.
  - → Single range (P0-31c, reconciled with the food track): **≈2–26 kW continuous per person (≈50–625 kWh/person/day) for a fully lamp-grown diet with modern LEDs** = BVAD 120–1,000 kWh/d (LP-01) ÷ LED gain 1.6–2.4 (LP-03). Righini protein-only 1.83 kW (≈44 kWh/d, LP-02) is a floor for one slice of the diet, not a full-diet figure; scaled to BVAD's 65.29 m²/CM all-crop area it gives ≈6 kW. The range ≈2–26 kW per person, including about 25 kW, stays speculative and is not a planning MUST (*revised P0-31c 2026-10-09; prior: "~2–4 kW … plausible"*).
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L107 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-2-3"></a>

##### 2.3 Load-budget worksheet (diagram-as-text) [T]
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
| LB-3 | [E] **MUST** count crop lighting as its own budget line from measured draw. About 25 kW per person is not a planning MUST; the jot range stays speculative | LP-02, LP-01, LP-03, §2.2; planning value **MISSION TIEBREAK** | PARTIAL / SPECULATIVE (planning value) |
| LB-4 | [T] **MUST** put measured electrical oxygen on the keep-alive line if O₂ is made electrically. The ≈310 W figure is a speculative worked example, not a MUST | LP-04, §2.2 | PARTIAL |
| LB-5 | [S] **MUST** size firm capacity so keep-alive is met with the single largest source offline (N-1). N-2 is a labelled tiebreak, not also a MUST, and it does not close the gap | Existing Prep 6 open gap N+1 vs N+2; **MISSION TIEBREAK** | SPECULATIVE |
| LB-6 | [S] **MUST** apply end-of-life derating and ≥20% margin | Existing 6.5-1 and 6.5-5 (LG-08, NX-12/13) | (existing) |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L157 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-3-1"></a>

