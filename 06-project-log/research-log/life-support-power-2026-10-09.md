# Research log — Life support: POWER (generation · storage · distribution · control)

| Field | Value |
|---|---|
| **Date** | 2026-10-09 (America/Toronto) |
| **Track** | Life-support bare essentials → POWER |
| **Status** | Jot notes · merged into chapters 2026-10-09 (user decision [P0-31](../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a..P0-31j |
| **Writes** | Research record; section blocks copied verbatim into the chapters named in each src marker (P0-31) |
| **Reuses existing IDs** | LG-08 · NX-12 · NX-13 · NX-14 · NX-15 (PV/wind degradation, Li-ion storage) · DL-13 / DL-15 / DL-16 (cooking fire, combustion, indoor air) |
| **New IDs** | LP-01 … LP-54 (see the Proposed bibliography rows section) |
| **Quote check** | Every quoted string in §2–§8 checked by script against cached source text in `/workspace/lp-src/` (outside the wiki). Result at end of file |

## 0. Reading key
- Bindingness: **MUST / SHOULD / MAY**
- Labels:
  - **STRONG**: repeated operational or field outcome, or plain physics/chemistry
  - **PARTIAL**: a real analog that differs materially (lab test, a different sector, a single site, a model)
  - **SPECULATIVE**: inference, arithmetic built on assumptions, or no direct evidence
- **MISSION TIEBREAK**: evidence can't decide. Choose for survival plus health and wellbeing, at the cautious end of the range. Always labelled SPECULATIVE. Candidates for `04-decisions/tiebreaks.md`
- Depth tags:
  - [E] everyone
  - [T] technician / trained operator
  - [S] specialist (electrical engineer, battery or controls specialist)
- Precedent rule: laws, codes and standards (NEC, NFPA 70E, OSHA LOTO, IEC) are **precedent only**, never the reason for a default. NFPA/CPSC/UL **data** used as data.
- Units: metric first, imperial in ( ).
- `→` = inference drawn from the quote.

---

## 1. Headline findings (jot)
- **Combustion is incompatible with a sealed volume.** A 10 kWe diesel burns habitat oxygen at roughly the rate of ~250 people (arithmetic §2.2). → [MUST] combustion air and exhaust stay entirely outside the sealed envelope, or there is no combustion generation.
- **Batteries are the biggest closed-atmosphere fire and toxic-gas hazard.** Li-ion fires release HF at 20–200 mg/Wh (LP-10). A 10 kWh bank in a 1,000 m³ (35,300 ft³) habitat gives 8–80× the IDLH (arithmetic §4.2). → [MUST] separate, isolatable, vented battery compartment; LFP over NMC; propagation barriers.
- **Food lighting dwarfs every other load when crops are grown under lamps.**
  - Protein alone: ~1.8 kW continuous per person (LP-02).
  - ECLSS: ~0.9 kW per person on ISS (LP-01 ÷ 6 crew).
  - → The load budget must be built around crop light.
- **Most power-system failures are not in the expensive core part.**
  - PV: inverters dominate tickets and lost energy; modules are a small fraction (LP-05).
  - Grid batteries: only 11% of classified incidents were directly due to cells; most were balance of system (BOS) and controls; 72% came during build, commissioning or the first 2 yr (LP-19).
  - → Spares go to inverter boards, controllers, fans, contactors and LED drivers. Burn in ≥24 months before sealing (tiebreak).
- **Polar analog (Antarctica).**
  - Wind turbines do break: Mawson lost 1 of 2 in 2017; Princess Elisabeth lost 3; a Czech station had 4 of 8 left (LP-24, LP-25).
  - Diesel backup was retained everywhere (LP-24).
  - Direct drive was chosen over gearboxes because of gearbox problems (LP-27).
- **Human factors dominate.**
  - Most electrical fatalities involve no lockout attempt (LP-46).
  - Trained operators deliver better micro-hydro maintenance; operator departure is a shock (LP-33).
  - Biogas plants are abandoned over failed mixers, valves and pipes (LP-34).
- **Repairable from scrap (feasible):**
  - motor rewinding, with no meaningful efficiency loss when done to good practice (LP-30);
  - induction motor used as a generator (LP-31, LP-32);
  - small wind turbines built with hand tools (LP-28).
- **Not reliably repairable:**
  - badly sulfated lead-acid (pulse charging failed, LP-21);
  - Li-ion cells, PV cells, power semiconductors and LED chips (no feasible sealed-habitat fabrication; SPECULATIVE).

---

## 2. Load budget (Prep 6 new §6.6)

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
  - At 70% ≈ 265 W. Cautious end: **use 310 W**.
- **Combustion O₂ draw (why combustion must be outside):**
  - Diesel ≈ CH₁.₈ → ~3.4 kg O₂ per kg fuel (stoichiometric).
  - 10 kWe genset at ~30% efficiency (fuel ~42.8 MJ/kg) ≈ 2.8 kg fuel/h → ≈ 9.6 kg O₂/h ≈ 230 kg O₂/d.
  - That equals the O₂ use of ≈ **257 people** at 0.895 kg/CM-d.
  - Plus CO, NOx, particulates (see DL-15/DL-16).
- **Electric-lit food (order of magnitude):**
  - Full diet ≈ 0.6–0.8 kg dry edible/person-d (assumption); harvest index ~0.5 → 1.2–1.6 kg biomass/d.
  - At BVAD 10 g/kWh → 120–160 kWh/d (5–6.7 kW). At 1.6 g/kWh → 750–1,000 kWh/d (31–42 kW).
  - BVAD values are older lamp tech (HPS ≈ 1.7 µmol/J vs LED 2.7–4.1, LP-03) → modern LED roughly ÷ 1.6–2.4.
  - → Single range (P0-31c, reconciled with the food track): **≈2–26 kW continuous per person (≈50–625 kWh/person/day) for a fully lamp-grown diet with modern LEDs** = BVAD 120–1,000 kWh/d (LP-01) ÷ LED gain 1.6–2.4 (LP-03). Righini protein-only 1.83 kW (≈44 kWh/d, LP-02) is a floor for one slice of the diet, not a full-diet figure; scaled to BVAD's 65.29 m²/CM all-crop area it gives ≈6 kW. Planning value until a pre-seal trial measures site yield per kWh: the cautious (upper) end, ≈25 kW/person — MISSION TIEBREAK — SPECULATIVE (*revised P0-31c 2026-10-09; prior: "~2–4 kW … plausible"*).
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L107 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-2-3"></a>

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

# 3.2 Evidence (quotes)
- **PV fleet field data**
  - **LP-05** Golnas & Voss (SunEdison), 3,600 tickets across 450 systems in 27 months:
    - inverters show the "Highest frequency of issues" and "Largest share of energy loss";
    - "50% of energy loss caused by 5% of incidents";
    - "Largest losses represent long outages";
    - "Identified module failures represent a very small fraction".
    - → Spares and skills go to inverters — PARTIAL (one operator, commercial fleet).
  - **LP-06** IEA-PVPS T13-01:2014:
    - "Due to transportation damages 5% of all failure cases occur. The most important failures in the field are j-box failure, glass breakage, defective cell interconnect, loose frame, and delamination."
    - "Two percent of the PV modules are predicted not meet the manufacturer's warranty after 11-12 years".
    - → Inspect on arrival; hold spare modules ≥2–5% — STRONG (multi-fleet review).
  - **LP-07** IEA-PVPS T13-09:2017 (paraphrase, not quoted): failures accumulate in early years; bypass-diode defects spread over roughly the first 10 years; PID can cause very fast degradation → burn-in before sealing — STRONG.
  - **LP-08** Laukamp et al. 2013 (Fraunhofer ISE, ~180 PV fire/heat cases):
    - "Installation faults and product defects ... caused roughly 35 % of damages, each".
    - Aged DC switches: "testing of aged DC switches found increased resistance ... Operating the switches several times reduced the resistance markedly".
    - → Commissioning quality and exercising DC switches — PARTIAL.
- **Wind (polar analog)**
  - **LP-24** Lucci, Alegre, Vigna 2022 (Antarctic Science):
    - "only one permanent and four summer stations use renewables to meet more than 50% of their energy needs";
    - "vibrations and fractures of the rotor blades have been some of the key technical issues";
    - "At Princess Elisabeth Station, three turbines broke";
    - "only four of the initial eight turbines remained fully operational";
    - direct drive "with no gearbox and no lubricant fluids, which reduces maintenance";
    - "wind power is the only source of energy at Princess Elisabeth Station during the dark winter months".
    - → Expect turbine attrition; keep dissimilar backup — STRONG (multi-station review).
  - **LP-25** AAD Mawson wind page: "In 2017, one of the turbines suffered a critical failure and is no longer operational." → One of two turbines lost after ~14 yr — STRONG (single operator, primary).
  - **LP-26** AAD 2004 magazine (first year at Mawson): "typically providing 60 percent of the station load"; "At times, the penetration has reached 80 percent." → Wind–diesel hybrid, not wind only — STRONG.
  - **LP-27** Waterhouse (AAD electrical engineer):
    - direct-drive turbines chosen because of gearbox problems at Casey;
    - "one 128 kilowatt diesel genset is run at all times to provide spinning reserve, typically at a minimum load of 50 kilowatts".
    - → Hybrid systems keep a grid-forming source online — PARTIAL.
  - **LP-28** Sumanik-Leary et al. 2013: locally manufactured turbines built "with basic hand tools"; "20% lower net present cost" where maintenance services exist → feasible to build, but they need maintenance — PARTIAL.
  - **LP-29** Neves et al. 2015 (blueEnergy, Nicaragua): corrosion, guy-wire failures ("one of them less than a year after installation"), magnet corrosion → stator failure, lightning — PARTIAL.
- **Micro-hydro**
  - **LP-33** Butchers et al. 2020 (24 Nepal sites): "trained operators delivered a higher standard of maintenance, however, technical issues were identified that arise during the design, manufacture and installation phases"; shocks include "departure of trained operators" → train ≥2 operators per site — PARTIAL.
  - **LP-31** Smith, *Motors as Generators for Micro-hydro Power*: "a guide to the use of induction motors for electricity generation in remote locations" → STRONG precedent for the technique (practitioner manual).
  - **LP-32** Kathamba, Kenya: "An IP55 1.5 kW 3phase induction motor ... was selected for use as the generator" → PARTIAL (single site).
- **Biogas**
  - **LP-34** Lohani et al. 2025 (2,559 Nepal households): "54% of biogas plants had been abandoned, primarily due to a malfunctioning mixer, the main valve or the gas pipe" → spares and cleaning — PARTIAL.
  - **LP-35** ABC Kenya 2022: functionality raised "from 60 to 81%" with programme support; survey: "82% of all available biodigesters were functional" → support systems matter — PARTIAL.
  - **LP-36** Vranová et al. 2026 (H₂S): "rapid loss of consciousness"; "sudden loss of the ability to detect the gas by smell" → never rely on smell; fixed H₂S detection — STRONG (toxicology).
- **Fuel cells and diesel**
  - **LP-37** Kurtz, Saur, Sprik (NREL/TP-5400-60730): "The start reliability of the analyzed systems was 99.5%"; "continuous run time of 65 hours" → good backup start reliability — PARTIAL (telecom).
  - **LP-39** CRC Report 667 (2014): "As diesel fuel ages, it can degrade via thermal and oxidative processes to form polymers and acids" — promoted by heat, oxygen, acids and "certain metals such as copper and zinc"; water at tank bottoms promotes microbes → STRONG (mechanism). **No storage-life months figure verified**; the 6–12-month claim seen in search came from a vendor blog → SPECULATIVE.
- **Heat pumps**
  - **LP-38** Bradford (EST) 2013: "the mean SPF was 2.2 for air source heat pumps and 2.3 for ground source heat pumps" → about 2× resistance heat (SPF 1.0) on average; poor installs drop to 1.3 — PARTIAL.
- **Nuclear (conceptual and operational-safety only)**
  - **LP-22** Gibson et al. 2018 (KRUSTY):
    - "core temperature varied less than 4 percent off its nominal operating setpoint of 800 °C during thermal load variations of over 175 percent" → self-regulating behaviour in a test;
    - "an array of 250-We engines could produce a maximum power level of 2 kWe but still be able to produce the required 1 kWe if half of the engines or heat pipes failed" → redundancy-by-array idea — PARTIAL (28-h ground test, TRL 5; not a fielded product).
  - **LP-23** NASA MMRTG fact sheet: 110 W electric; "Operating Life At least 14 yrs" → too small for a habitat; at most a sensor or beacon backup — PARTIAL.
  - → **No crew-built or crew-maintained fission. No design detail recorded (out of scope by rule).**
- **Flywheels**
  - **LP-15** Amiryar & Pullen 2017: "high cycle life (hundreds of thousands), long calendar life (more than 20 years)"; "flywheel self-discharge at a much higher rate than other storage mediums and flywheel rotors can be hazardous" — PARTIAL.
  - **LP-16** Amiryar & Pullen 2020: "25% discharge at 0.01 Pa" over 24 h → minutes-to-hours buffering only — PARTIAL.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L237 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-3-3"></a>

##### 3.3 Defaults — generation
| # | Default | Evidence | Label |
|---|---|---|---|
| G-1 | [E] **MUST NOT** run any combustion engine, burner or biogas engine on habitat air or exhaust it into habitat air. Combustion air intake and exhaust go fully outside the sealed envelope; if that can't be guaranteed, no combustion generation | §2.2 arithmetic (≈257 person-equivalents of O₂ per 10 kWe); DL-15/16 | STRONG (stoichiometry) |
| G-2 | [S] **MUST** have ≥2 dissimilar generation types able to carry keep-alive | Existing Prep 6; LP-24 (turbine attrition, diesel retained), LP-25 | STRONG |
| G-3 | [S] **SHOULD** prefer direct-drive (gearless) wind turbines | LP-27, LP-24 | PARTIAL |
| G-4 | [T] **SHOULD** treat the inverter as the most likely PV outage; keep spare inverter(s), boards and fans; restore long outages first | LP-05 | PARTIAL |
| G-5 | [T] **MUST** inspect PV modules on arrival and hold ≥5% spare modules (cautious end) | LP-06; **MISSION TIEBREAK** | SPECULATIVE |
| G-6 | [T] **MAY** use biogas only with ≥2 trained operators, spare mixer, valves and pipe, a routine cleaning schedule, and fixed H₂S plus CH₄ detection | LP-34, LP-35, LP-36 | PARTIAL |
| G-7 | [T] **SHOULD** use micro-hydro where a protected flow exists, with ≥2 trained operators | LP-33, LP-31 | PARTIAL |
| G-8 | [T] **SHOULD** store fuel cool, dry, water-drained, away from copper and zinc fittings; test fuel every 6 months before relying on it | LP-39; interval **MISSION TIEBREAK** | PARTIAL / SPECULATIVE (interval) |
| G-9 | [S] **SHOULD** keep a grid-forming source online in hybrid systems (battery inverter or minimum-loaded genset) | LP-27 | PARTIAL |
| G-10 | [T] **SHOULD** heat with heat pumps rather than resistance where hardware allows; commission and verify SPF | LP-38 | PARTIAL |
| G-11 | [S] **MAY** use H₂ fuel cells as backup only if H₂ is stored outside the envelope or under two-stage H₂ detection: alarm at ≤0.4% vol (10% LFL, matching the SMAC hydrogen value in the air track), isolate and ventilate at ≤1% vol (25% LFL) (*revised P0-31g 2026-10-09*) | LP-37, LP-53; alarm level **MISSION TIEBREAK** | PARTIAL / SPECULATIVE (alarm level) |
| G-12 | [E] **MUST NOT** plan on fission or RTG power unless supplied and maintained by a specialist programme; no crew design work | LP-22, LP-23 | SPECULATIVE (habitat) |
<!-- /src -->

---

# 4. Storage (Prep 6 new §6.8; Crisis 2 fire cross-link)

<!-- src: life-support-power-2026-10-09.md L261 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-4-1"></a>

##### 4.1 Comparison table
| Chemistry / type | Cycle life | Calendar life & temperature | Closed-atmosphere hazard | Notes | Label |
|---|---|---|---|---|---|
| Li-ion LFP | 4,800 cycles at 80% DOD (LP-13); longest-lived in Sandia test (LP-12) | 16 yr (LP-13); temperature-sensitive (LP-12) | Onset 195 °C; least gas (50 mmol); CO 4% (LP-09); vent gas 0.02 mol/Ah, max 446 °C (LP-11); HF 20–200 mg/Wh across types (LP-10) | Best Li-ion safety choice | STRONG (lab) |
| Li-ion NMC | 3,040 cycles (LP-13) | 13 yr (LP-13) | 0.07 mol/Ah vent gas, CO 36%, vent gas to 1,050 °C (LP-11); CO 13% (LP-09) | Avoid inside the envelope | STRONG (lab) |
| Sodium-ion (NVPF) | — | — | 0.05 mol/Ah; vent gas max 265 °C (LP-11) | Little field data (gap) | PARTIAL |
| Lead-acid | 3–4 yr at 1 cycle/day (LP-13); field MTTF 5.5 yr (LP-20) | 14 yr on float at 25 °C; 5 yr in UPS conditions (LP-13) | H₂ when charging (LFL 4%, LP-53); acid | Desulfation doesn't save badly sulfated cells (LP-21) | STRONG |
| Nickel-iron | Very long | "up to 25 years" (LP-14) | H₂ evolution during charge (LP-14) | Abuse-tolerant; low energy, 19–55 Wh/kg | PARTIAL |
| Vanadium/redox flow | Stack ~10–12 yr; pumps MTBF 12–13 yr (LP-13) | Electrolyte "essentially does not degrade" (LP-54) | Aqueous, non-flammable electrolyte, but corrosive | Many pumps and seals to maintain | PARTIAL |
| Pumped hydro | — | 60 yr; RTE 80% (LP-13) | None | Needs elevation and water mass | PARTIAL |
| Hydrogen (electrolyser + fuel cell) | — | Stacks modelled 30 yr (LP-13) | H₂ LFL 4% | RTE 34% | PARTIAL |
| Thermal storage (hot/cold mass) | — | — | — | Use directly for thermal loads; gap: no closed-habitat data | SPECULATIVE |
| Flywheel | 100,000s of cycles (LP-15) | >20 yr (LP-15) | Rotor burst | 25–55%/day self-discharge (LP-16) | PARTIAL |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L279 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-4-2"></a>

##### 4.2 Evidence (quotes)
- **LP-09** Golubkov et al. 2014: "the cell containing LFP showed the best safety characteristics. The LFP cell had the highest onset temperature (195 °C), the smallest temperature increase during the thermal runaway (210 °C), the lowest amount of produced gas (50 mmol) and the lowest percentage of toxic CO in the gas (4%)" → STRONG (controlled lab). Also: "Batteries with higher energy content (5.7 W h and 9.9 W h) performed worse in safety tests."
- **LP-11** Ferdigg et al. 2025: "LFP releases the least amount of vent gas at 0.02 mol/Ah (41% H2, 27% CO2, 8% CO), followed by NVPF at 0.05 mol/Ah" → STRONG (lab).
- **LP-10** Larsson et al. 2017:
  - "large amounts of hydrogen fluoride (HF) may be generated, ranging between 20 and 200 mg/Wh";
  - "The immediate dangerous to life or health (IDLH) level for HF is 0.025 g/m 3 (30 ppm)";
  - "an even greater risk in confined or semi-confined spaces".
  - → STRONG (lab, multiple cell types).
  - **Arithmetic:** 10 kWh bank → 0.2–2 kg HF. In 1,000 m³ (35,300 ft³) → 200–2,000 mg/m³ = **8–80× IDLH**. In a 200 m³ (7,060 ft³) module → 40–400× — SPECULATIVE (assumes full release and even mixing; directionally STRONG).
- **LP-12** Sandia (Preger group) 2026 poster: "This data represents the broadest, long-term public study of Li-ion cell performance and safety". Cells still "Above 80% capacity" after ~8 yr of cycling: LFP 9 of 33; NCA 0 of 31; NMC 0 of 32 (table values). "LFP and NMC cells exhibited an inverse dependence on temperature during cycling." → LFP lasts longest; temperature control matters — STRONG (long lab study).
- **LP-13** PNNL-33283 (2022): calendar life LFP 16 yr, NMC 13 yr; lead-acid "calendar life of a lead-acid battery kept on float at 25°C is estimated at 14 years"; flow battery "Pumps have a mean time before failure of 12–13 years" → PARTIAL (grid cost-model assumptions).
- **LP-14** Abarro et al. 2023 (NiFe): "can last up to 25 years without deterioration under overcharged or overdischarged conditions"; issues: "the passivation of the Fe electrode and the inherent hydrogen gas evolution during charging" → PARTIAL (review).
- **LP-17** ISS Li-ion thermal-runaway propagation test (NASA 2017): battery ORU of 30 cells, "3.95 V/cell End of Charge Voltage", "10 year (60,000 cycles) life"; result "No propagation of TR to adjacent cells"; design used flame-trap pressure relief, radiant heat barriers and cell spacing → a pack can be designed to contain one failing cell — STRONG (full-scale test, flight design).
- **LP-18** ISS Li-ion status (NASA 2018): "Batteries being operated at EOCV of 3.95V"; "Batteries are performing well after ~10,500 LEO cycles" → charge derating used operationally, with healthy capacity after ~10,500 cycles — STRONG (flight ops).
- **LP-19** EPRI 2024 (BESS failures):
  - "the majority (72%) of failures where the system age is known happen during construction, commissioning, or within the first two years of operation";
  - "Only 3 incidents, or 11% of classified incidents, are attributed directly to the cells";
  - "Between 2018 and 2023, the global grid-scale BESS failure rate has dropped 97%".
  - → STRONG (global incident database; small classified n = 26).
- **LP-20** Carrasco et al. 2014 (13,000+ Moroccan solar home systems): battery "MTTF was 5.5 years"; "batteries operate even when the remaining capacity is much lower than 80%" → plan lead-acid replacement at ~5 yr; degraded banks still give partial service — STRONG (large field programme).
- **LP-21** Cooper 2002 (WVU thesis): "pulse charging failed to improve the condition of sulfated batteries. Pulse charging did resulted in substantial improvements if the battery's condition was classified as fair." → PARTIAL.
- **LP-53** PubChem hydrogen: "Lower: 4.0%; upper: 75% (% by vol)" → STRONG.
- **Lead-acid H₂ arithmetic (Faraday):**
  - 1 Ah = 0.0373 mol e⁻ → 0.0187 mol H₂ per cell per Ah of overcharge ≈ 0.456 L at 25 °C.
  - 48 V bank (24 cells) equalising at 10 A → ≈ 4.5 mol/h ≈ 110 L/h H₂.
  - Sealed 20 m³ (706 ft³) room: 1% (25% LFL) in ≈ 1.8 h; 4% LFL in ≈ 7 h.
  - → Ventilation is non-negotiable — STRONG physics; numbers indicative.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L311 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-4-3"></a>

##### 4.3 Battery compartment concept (diagram-as-text) [S]
```
        HABITAT (sealed, crew)          │  BATTERY COMPARTMENT (isolatable)
  ┌────────────────────────────────┐    │  ┌──────────────────────────────┐
  │  DC critical bus ◄──fused feed─┼────┼──┤ LFP strings A | B (separate)  │
  │  gas alarm repeater (H2,CO,HF) │    │  │ cells spaced + heat barriers  │
  │  manual isolation handles      │    │  │ per-string fuse + contactor   │
  └────────────────────────────────┘    │  │ temp sensor per module (BMS)  │
          ▲ fire-rated wall + sealed     │  │ H2 / CO / HF sensors high+low │
          │ cable penetrations           │  │ dedicated vent → OUTSIDE or   │
          │ (no shared ductwork)         │  │   sealed sacrificial volume   │
                                         │  │ dampers close on alarm        │
                                         │  └──────────────────────────────┘
  Rule: a battery event must be survivable with the compartment written off.
```
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L331 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-4-4"></a>

# 4.4 Defaults — storage
| # | Default | Evidence | Label |
|---|---|---|---|
| S-1 | [S] **MUST** use LFP (or a demonstrably less flammable chemistry) for any Li-ion bank; **MUST NOT** use NMC/NCA bulk storage inside, or sharing air with, the habitat | LP-09, LP-11, LP-12 | STRONG (lab) |
| S-2 | [S] **MUST** house every battery bank in a compartment that can be isolated from habitat air, vented to outside or to a sealed sacrificial volume, with fire-rated walls and sealed penetrations | LP-10 + §4.2 arithmetic; LP-53 | PARTIAL |
| S-3 | [S] **MUST** build packs so one cell's thermal runaway does not propagate (spacing, heat barriers, flame-trap vents), and prove it by a single-cell trigger test on one module before sealing | LP-17 | STRONG (ISS) |
| S-4 | [T] **MUST** monitor H₂, CO and HF in the battery compartment, with a repeater alarm in the habitat. Cautious-end set points: H₂ alarm ≤0.4% vol (10% LFL; SMAC hydrogen value, air track), isolate + ventilate ≤1% vol (25% LFL); HF and CO at or below occupational short-term limits (*revised P0-31g 2026-10-09; prior: H₂ ≤1% vol*) | LP-10, LP-53, LA-13; set points **MISSION TIEBREAK** | SPECULATIVE |
| S-5 | [T] **SHOULD** charge Li-ion below maximum voltage (precedent: ISS 3.95 V/cell), hold cells cool (≤25 °C target, ≤35 °C hard limit) and part-charged when idle | LP-17, LP-18, LP-12, existing 6.5-3 (NX-14/15) | PARTIAL |
| S-6 | [S] **SHOULD** hold ≥2 dissimilar storage types (e.g., LFP plus lead-acid or NiFe) or ≥2 physically separated strings | Dissimilar redundancy (existing P0-19); **MISSION TIEBREAK** | SPECULATIVE |
| S-7 | [S] **MUST** size lead-acid/NiFe ventilation by Faraday arithmetic at maximum charge current so H₂ stays below the 0.4% vol alarm (*revised P0-31g 2026-10-09; prior: ≤1%*) | §4.2 arithmetic, LP-53, LP-14 | STRONG (physics) |
| S-8 | [T] **SHOULD** plan lead-acid replacement at ~5 yr (field MTTF) and stock accordingly; keep using degraded banks for partial loads | LP-20, LP-13 | STRONG |
| S-9 | [T] **SHOULD NOT** rely on pulse desulfation to recover badly sulfated lead-acid; **MAY** try it on batteries in fair condition | LP-21 | PARTIAL |
| S-10 | [S] **MAY** use flow batteries; stock spare stacks or membranes, pumps and seals for the 10–12 yr renewals | LP-13, LP-54 | PARTIAL |
| S-11 | [S] **MAY** use NiFe where weight doesn't matter and long life does | LP-14 | PARTIAL |
| S-12 | [S] **MAY** use flywheels only as seconds-to-hours buffers | LP-15, LP-16 | PARTIAL |
<!-- /src -->

---

## 5. Distribution, protection, electrical fire (Prep 6 new §6.9)

<!-- src: life-support-power-2026-10-09.md L355 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-5-1"></a>

##### 5.1 Evidence
- **LP-40** Gerber, Vossos et al. 2018 (LBNL): "a medium sized office building using DC distribution has an expected baseline of 12% savings, but may also save up to 18%"; "DC is most advantageous in buildings with large solar capacity, large battery capacity, and high voltage distribution" → PARTIAL (simulation).
- **LP-41** NFPA Home Electrical Fires (2020–2024 US):
  - "arcing from operating equipment was the source in 64 percent of fires";
  - "Cable wire or cable insulation was the item first ignited in the largest share of home electrical fires (36 percent)".
  - → Arcing in wiring and connections is the dominant mode — STRONG (national data; houses, not habitats).
- **LP-43** CPSC (GFCI economics memo): "An earlier UL study found GFCI protection to be 81% to 95% effective in preventing electrocution deaths" → estimate from incident review → PARTIAL.
- **LP-42** CPSC (AFCI economics memo): AFCIs "could have prevented 50% or more of these fires" → **estimate, not an observed outcome** → PARTIAL.
- **LP-08** Laukamp 2013: aluminium cable mishandling and DC connectors caused fires; the inverter is a "hot-spot" → PARTIAL.
- **LP-44** Assink, Gillen, Bernstein 2005 (Sandia NEPO cable ageing): "curvature results in a lowering of the Arrhenius activation energy at lower temperatures implying that typical extrapolation of high temperature results over-estimates material lifetimes" → **don't trust 10 °C-rule-of-thumb lifetimes for cable; condition-monitor** — STRONG (lab, 5-yr programme).
- **Gaps:**
  - DC arc physics and DC arc detection outcomes: no source fetched.
  - Grounding/isolation-monitoring outcomes: no source fetched.
  - LSZH (low-smoke zero-halogen) cable outcome data: no source fetched.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L374 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-5-2"></a>

##### 5.2 Architecture sketch (diagram-as-text) [S]
```
 GEN A (PV)──MPPT──┐                       ┌──► CRITICAL DC BUS (fire det, fans,
 GEN B (wind/hydro)┼──► MAIN DC BUS ──┬────┤     scrubbers, water pump, med fridge,
 GEN C (fuel cell /│     (fused,      │    │     emergency light)  ← own fuse panel,
   outside genset)─┘     isolation    │    │     own battery string, manual bypass
                         monitor)     │    └──► ESSENTIAL (crop light, cooking)
 BATT A ──fuse/contactor──┤           │         ← load-shed contactors by tier
 BATT B ──fuse/contactor──┘           └──► INVERTER(S) → AC loads (≥2, one spare)
 Every feed: overcurrent device · lockable isolator · label · meter point
 Wet areas / hand-held tools: RCD/GFCI. Living/sleep circuits: AFCI where available.
```
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L391 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-5-3"></a>

##### 5.3 Defaults — distribution and protection
| # | Default | Evidence | Label |
|---|---|---|---|
| D-1 | [S] **SHOULD** use a DC backbone where PV and batteries dominate; **MAY** use AC where rotating generators dominate | LP-40 | PARTIAL |
| D-2 | [S] **MUST** give the critical bus its own protection, storage string and manual bypass, separate from essential and comfort loads | Existing degrade tiers; LP-05 (long outages cause most loss) | PARTIAL |
| D-3 | [S] **MUST** put overcurrent protection on every conductor and a lockable isolator on every source and feeder | Precedent (electrical codes) + LP-41 | PARTIAL |
| D-4 | [E] **MUST** fit residual-current (GFCI/RCD) protection on all wet-area, outdoor, workshop and hand-tool circuits | LP-43 | PARTIAL |
| D-5 | [S] **SHOULD** fit arc-fault protection on living and sleeping circuits | LP-42 (estimate), LP-41; **MISSION TIEBREAK** (cautious = fit) | SPECULATIVE |
| D-6 | [T] **MUST** use one DC connector family with matched crimp tools; never mix brands; torque every lug to spec and mark it | LP-08 | PARTIAL |
| D-7 | [T] **SHOULD** operate DC isolators and switches several times every 12 months, and thermally scan connections under load every 3 months | LP-08; intervals **MISSION TIEBREAK** | SPECULATIVE (interval) |
| D-8 | [S] **SHOULD** run cables cool, out of hot zones, and condition-monitor insulation (visual, bend, IR test) rather than trust rated life | LP-44 | PARTIAL |
| D-9 | [S] **SHOULD** use low-smoke, halogen-free cable inside the envelope | No outcome data; **MISSION TIEBREAK** | SPECULATIVE |
| D-10 | [S] **SHOULD** use an isolation monitor on ungrounded DC systems and a single documented earthing point | No outcome data; **MISSION TIEBREAK** | SPECULATIVE |
<!-- /src -->

---

## 6. Build pre-crisis (Prep 6 new §6.10–6.12; Prep 5 BOM; Prep 22 training)

<!-- src: life-support-power-2026-10-09.md L413 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-6-1"></a>

##### 6.1 Design rules (jot)
- Burn-in:
  - 72% of BESS failures came in construction, commissioning or ≤2 yr (LP-19);
  - PV failures cluster early (LP-06, LP-07);
  - → [S] **MUST** run the complete plant in its final configuration, at realistic load, before sealing. Duration **MISSION TIEBREAK: ≥24 months** (cautious end of the LP-19 "first two years of operation" window) — SPECULATIVE.
- Fault-tolerant arrays: the KRUSTY concept of many small converters so half can fail (LP-22) → [S] **SHOULD** prefer several smaller inverters, chargers and generators over one large unit — PARTIAL.
- Commissioning quality (installation faults ≈ 35% of PV fire damage, LP-08) → [S] **MUST** have an independent second-person check of every termination against a written checklist — PARTIAL.
- Diesel or genset only outside the envelope (G-1).
- Batteries in their own compartment (S-2).
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L427 | applies: Prep 6; Prep 5 | skip: 0 -->
<a id="src-lp-6-2"></a>

# 6.2 Spares — materials list (no costs) [T]
| Item | Basis | Quantity rule (tiebreak unless noted) |
|---|---|---|
| Complete spare inverter per inverter type | LP-05 | ≥1 per type; ≥2 if a single type serves the critical bus |
| Inverter control boards, power boards, cooling fans, contactors | LP-05 ("control software", "various PCBs") | 2 sets per type |
| Charge controllers (MPPT) | LP-05 | 1 per 4 in service, minimum 1 |
| PV modules | LP-06 | ≥5% of installed |
| MC4-type connectors (one family) + crimp dies | LP-08 | ≥10% of installed count |
| DC/AC fuses, breakers, isolators of each rating | LP-41 | ≥2 of each rating, ≥10% of installed |
| LED drivers (grow and room lights) | LP-03 | ≥20% of installed drivers |
| LED boards/fixtures | LP-03 (L70 50,000 h ≈ 5.7 yr continuous) | Stock for one full relamp by age over the mission |
| Battery cells/modules (LFP) | LP-13, LP-12 | One string's worth, stored part-charged and cool (NX-14/15) |
| Lead-acid or NiFe | LP-20 | Lead-acid replacement set every ~5 yr |
| Wind: blade set, bearings, yaw/brake parts, slip rings | LP-24, LP-29 | 1 set per turbine |
| Micro-hydro: bearings, belts, runner, capacitors (induction generator), controller | LP-31, LP-33 | 2 sets |
| Genset: filters, belts, injectors, starter, alternator brushes, coolant hoses | LP-39 | Maker schedule × mission length |
| Fuel: biocide, water-absorbing filters, sample jars | LP-39 | Per tank |
| Biogas: mixer, main valve, gas pipe, H₂S scrubber media | LP-34 | 2 sets |
| Gas sensors (H₂, CO, HF, H₂S, CH₄) + calibration gas | LP-10, LP-36, LP-53 | Spare head per sensor; calibration gas for the mission |
| Motor rewinding: magnet wire (several gauges), slot insulation, varnish, bearings | LP-30 | For the 3 most critical motor sizes |
| Cable: each size used, plus lugs and heat-shrink | LP-44 | ≥10% of installed length |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L453 | applies: Prep 6; Prep 5 | skip: 0 -->
<a id="src-lp-6-3"></a>

##### 6.3 Tools and test equipment (no costs) [T]/[S]
- **[E]:**
  - non-contact voltage indicator (backup only);
  - torch;
  - insulated screwdrivers.
- **[T]:**
  - CAT III/IV true-RMS multimeter (×3);
  - DC clamp meter (×2);
  - voltage tester with proving unit, for test-before-touch;
  - insulation-resistance tester;
  - thermal imaging camera;
  - battery analyser / impedance tester;
  - hydrometer (lead-acid);
  - torque wrenches;
  - crimp tools with matched dies;
  - lockout kit (locks, hasps, tags) per person.
- **[S]:**
  - isolated oscilloscope;
  - PV I-V curve tracer;
  - power-quality logger;
  - earth/isolation tester;
  - coil-winding jig;
  - growler / surge tester for motors;
  - bearing pullers;
  - soldering/rework station;
  - spare laptop with inverter/BMS software and cables (inverter faults often sit in "the control software", LP-05).
- Gas: portable 4-gas meter plus HF tubes or sensor.
- Arc-flash PPE and insulating gloves (with glove tester), sized per maintainer.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L486 | applies: Prep 6; Prep 33 | skip: 0 -->
<a id="src-lp-6-4"></a>

##### 6.4 Documentation [T]
- Single-line diagram on paper, posted at each panel.
- Breaker/isolator schedule.
- Cable schedule.
- As-built photos.
- Maker manuals on paper plus offline copies.
- Firmware images and configuration backups for every inverter, BMS and controller.
- Commissioning baselines for fault-finding: IR values, string I-V curves, battery capacity, thermal images.
- Asset register with install date and expected life (existing 6.5-4).
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L500 | applies: Prep 6; Prep 22 | skip: 0 -->
<a id="src-lp-6-5"></a>

##### 6.5 Training and roles (skills matrix)
| Role | Depth | Must be able to | Evidence |
|---|---|---|---|
| Everyone | [E] | Read the alarm panel; shed loads by tier; isolate power to an area; never open panels; respond to battery-gas or smoke alarm (leave, close door) | Existing Prep 6 drills; LP-46 |
| Power watchkeeper (≥3 people) | [T] | Daily readings; output vs expected (C29-2); swap fuses, breakers and modules; LOTO; test-before-touch; thermal scan | LP-33 (trained operators), LP-50 |
| Electrical technician (≥2) | [T]/[S] | Inverter/controller board swap; battery string isolation; IR testing; crimp/termination; genset service | LP-05, LP-08 |
| Battery/controls specialist (≥1 + understudy) | [S] | BMS configuration; capacity tests; firmware restore; propagation-safe module replacement | LP-17, LP-19 |
| Rotating machines (≥1 + understudy) | [S] | Bearing replacement; rewinding to good practice; induction-generator capacitor sizing | LP-30, LP-31 |
| Fuel/biogas operator (≥2) | [T] | Fuel testing and water draining; digester cleaning; H₂S safety | LP-34, LP-36, LP-39 |
- Operator departure is a known failure shock (LP-33) → [T] **MUST** have ≥2 trained people per role, and an understudy for every specialist role — PARTIAL.
<!-- /src -->

---

## 7. Operate and fix when sealed (Crisis 29 expansion; Crisis 3 §3.3; Crisis 2)

<!-- src: life-support-power-2026-10-09.md L519 | applies: Crisis 29 | skip: 0 -->
<a id="src-lp-7-1"></a>

##### 7.1 Monitoring
- [E] **Daily:**
  - bus voltage;
  - state of charge per string;
  - generation by source;
  - battery-compartment temperature;
  - gas-alarm status (log on paper as well as electronically).
- [T] **Monthly:** actual vs expected output per source (existing C29-2, NX-12).
- [T] **Quarterly:**
  - thermal scan of all connections, breakers and inverter terminals under load;
  - sensor bump test;
  - generator full-load run.
- [S] **Annually:**
  - capacity test of each battery string (ISS tracked annual capacity, e.g., 113.1→111.0 Ah, LP-18);
  - IR test of feeders;
  - DC switch exercise (LP-08);
  - I-V curve of each PV string.
- **Intervals are MISSION TIEBREAKS** (no outcome study compares intervals) — SPECULATIVE.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L542 | applies: Crisis 29 | skip: 0 -->
<a id="src-lp-7-2"></a>

##### 7.2 Preventive-maintenance evidence summary
| Task | Evidence | Label |
|---|---|---|
| Exercise DC switches | LP-08: operating aged switches several times "reduced the resistance markedly" | PARTIAL |
| Clean and adjust lamps and reflectors | LP-01: "maintaining these high ratings over long time periods requires upkeep, such as periodic cleaning and adjustments to the lamp reflectors" | PARTIAL |
| Digester cleaning; mixer/valve upkeep | LP-34 (failure to clean was significant) | PARTIAL |
| Fuel water draining and testing | LP-39 | PARTIAL |
| Capacity tracking | LP-18 (annual capacity records) | PARTIAL |
| Cable condition monitoring | LP-44 | PARTIAL |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L556 | applies: Crisis 29; Crisis 3; Crisis 2 | skip: 0 -->
<a id="src-lp-7-3"></a>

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

# 8.1 Evidence
- **LP-45** Bulzacchelli et al. 2007 (interrupted time series): "There is no evidence that the lockout/tagout standard decreased fatality rates relative to other trends" → the **rule on paper** didn't move population fatality rates — PARTIAL.
- **LP-46** Bulzacchelli et al. 2008: "Lockout procedures were not even attempted in the majority (at least 58.8%) of fatal incidents reviewed." → actually doing lockout is the protective behaviour — PARTIAL (case review).
- **LP-47** Parker et al. 2016 (160 businesses): the intervention raised LOTO procedure and programme scores → training and audits improve practice — PARTIAL (process outcome, not injury outcome).
- **LP-48** McCann et al. 2003: "Arc flash or blast caused 31% of electrical injuries among construction workers, but less than 2% of electrical deaths." → arc flash maims, shock kills — STRONG (large dataset).
- **LP-49** Arnoldo et al. 2004 (700 burn-centre admissions): mortality 5.3% high-voltage, 2.8% low-voltage, 1.1% arc flash — PARTIAL.
- **LP-50** Campbell & Dini 2015 (FPRF):
  - "nearly 6,000 fatal electrical injuries to workers in the U.S. between 1992 and 2013";
  - "work inappropriately performed on energized equipment is associated with a substantial share of electrical injuries";
  - "Many workers who experience electrical injury have insufficient training".
  - → STRONG (national data synthesis).
- **LP-51** Taylor et al. 2002 (occupational electrocutions): training is needed, including for non-electrical workers → PARTIAL.
- **LP-52** Kowalski-Trakofler & Barrett 2007 (MSHA arc reports): behavioural and organisational factors contribute → PARTIAL.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L689 | applies: Prep 6; Prep 22 | skip: 0 -->
<a id="src-lp-8-2"></a>

##### 8.2 Defaults — maintainer safety
| # | Default | Evidence | Label |
|---|---|---|---|
| E-1 | [T] **MUST** isolate, lock, tag and **test before touch** (with a proved tester) before any work beyond plug-in devices | LP-46, LP-50 | PARTIAL |
| E-2 | [T] **MUST NOT** work on energised conductors; live work is limited to measurement with rated meters and PPE | LP-50, LP-48 | STRONG |
| E-3 | [T] **MUST** use two-person work for battery strings, panels above 50 V DC/AC, and any switching on the critical bus | No outcome study; **MISSION TIEBREAK** | SPECULATIVE |
| E-4 | [E] **MUST** train every resident in basic electrical hazard recognition (don't open panels; isolate; call for help; shock first aid) | LP-51, LP-50 | PARTIAL |
| E-5 | [T] **MUST** audit LOTO practice (not just the written rule) quarterly | LP-45, LP-47; interval **MISSION TIEBREAK** | PARTIAL / SPECULATIVE (interval) |
| E-6 | [T] **MUST** wear arc-rated PPE, face shield and insulating gloves when operating or testing battery and main-bus equipment | LP-48, LP-49 | PARTIAL |
| E-7 | [E] Existing age gate: 18+ for hazardous voltage (Prep 6) | (existing) | (existing) |
<!-- /src -->

---

## 9. Mission tiebreaks raised (for `04-decisions/tiebreaks.md`) — all SPECULATIVE
| ID | Tiebreak | Cautious choice |
|---|---|---|
| TB-LP-1 | N-1 vs N-2 firm capacity (existing Prep 6 open gap) | Keep-alive met with the 2 largest sources out (N-2); full load with 1 out (N-1) |
| TB-LP-2 | Burn-in before sealing | ≥24 months full-configuration operation (LP-19 window) |
| TB-LP-3 | Battery gas alarm set points | H₂ alarm ≤0.4% vol, isolate ≤1% vol (P0-31g; prior: H₂ ≤1% vol); HF/CO at or below short-term exposure limits |
| TB-LP-4 | PV spare fraction | ≥5% |
| TB-LP-5 | Fuel test interval | 6 months |
| TB-LP-6 | Thermal scan / switch exercise intervals | 3 months / 12 months |
| TB-LP-7 | AFCI on living circuits | Fit |
| TB-LP-8 | LSZH cable; isolation monitoring | Fit both |
| TB-LP-9 | Two-person rule on >50 V work | Yes |
| TB-LP-10 | Degrade-tier triggers | Down if the 72-h forecast is short; up only with storage >80% and a 7-d forecast |
| TB-LP-11 | Measured-load re-baseline | Every 12 months |
| TB-LP-12 | Dissimilar storage types | ≥2 types or ≥2 separated strings |

---

## 10. Remaining gaps
- Verified per-subsystem kW for ISS OGA, CDRA and WPA (only the ECLSS aggregate is verified).
- A **verified** diesel storage-life figure in months (only the degradation mechanism, LP-39).
- Geothermal electricity: no source fetched.
- DC arc physics; DC arc-fault detection field outcomes.
- Evidence comparing maintenance **intervals** (capacity tests, thermal scans) by outcome.
- Electrical-fire statistics in closed vessels (submarines, ships, stations); Navy/GAO sources blocked.
- Sodium-ion field data (lab gas data only, LP-11).
- Operating small reactors without specialists: none (correctly out of scope).
- Princess Elisabeth Station primary data (only via LP-24).
- Wire drawing and copper recovery from scrap.
- Chemical O₂ generator safety (air track).
- LSZH cable and grounding/isolation outcome data.

## 11. Blocked or unretrieved sources
| Source | Problem | Workaround |
|---|---|---|
| Preger et al. 2020, J Electrochem Soc, DOI 10.1149/1945-7111/abae37 | IOP captcha | Sandia 2026 poster (LP-12) |
| Jordan et al. 2017 (PV degradation/failure, OSTI purl) | 8 KB block page | Existing LG-08 covers degradation rates |
| Sandia NEPO cable report PDF (OSTI purl; OSTI biblio 404 on 2026-10-09) | Blocked / 500 / 404 | Sandia publication page abstract (LP-44); UNT record page 200 |
| USNI Proceedings, USS Bonefish fire article | Blocked | None |
| US Navy "Comprehensive Review of Major Fires" PDF | Corrupt download | None |
| GAO-23-105481 (Navy ship fires) | HTML block page | None |
| ICES OGA paper (TTU repository) | Returned HTML | NTRS OGA papers (LP-04) |
| Butchers et al. 2020 full PDF (UWE) | Returned HTML | Bristol abstract page (LP-33) |
| antarcticstation.org (Princess Elisabeth) | Downloads hung | LP-24 |
| PubMed article pages | HTTP 203 bot wall on recheck | Abstracts fetched via NCBI E-utilities (efetch 200) |
| NREL docs (fy16osti/60730) | Connection timeout on recheck | Copy cached earlier the same day |
| RSC Golubkov PDF | 403 on recheck | Copy cached earlier the same day |
| PubChem PUG-View JSON | 503 on recheck (compound page 200) | JSON cached earlier the same day |

---

# Proposed bibliography rows
- HTTP column = status on recheck, 2026-10-09 (America/Toronto). "md5 match" = the recheck download is byte-identical to the cached copy the quotes were checked against.

| ID | Citation | URL | HTTP | Strength | Notes |
|---|---|---|---|---|---|
| <a id="lp-01"></a>LP-01 | Ewert MK, Chen TT, Powell CD 2022, "Life Support Baseline Values and Assumptions Document" (BVAD), NASA/TP-2015-218570/REV2 (NTRS 20210024855) | https://ntrs.nasa.gov/citations/20210024855 | 200 (PDF md5 match) | PARTIAL | Keep-alive concept; ISS ECLSS 5.31 kW, TCS 8.72 kW; O₂ 0.895 kg/CM-d; metabolic heat 12.426 MJ/CM-d; 65.29 m²/CM; 1.6–10 g/kWh; lamp upkeep; same source as LW-01; authors corrected 2026-10-09 against the NTRS record (the track had listed the Rev1 authors, see LF-01) |
| <a id="lp-02"></a>LP-02 | Righini I, Graamans L, van Hoogdalem M, et al. Protein plant factories: production and resource use efficiency of soybean proteins in vertical farming. J Sci Food Agric 2024;104(10):6252–6261, PMID 38470072 | https://pubmed.ncbi.nlm.nih.gov/38470072/ | 203 page / 200 E-utilities | PARTIAL | 16 MWh/yr electricity for one adult's protein; same source as LF-08 |
| <a id="lp-03"></a>LP-03 | Kusuma P, Pattison PM, Bugbee B. From physics to fixtures to food: current and potential LED efficacy. Hortic Res 2020;7:56, PMID 32257242 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7105460/ | 200 | STRONG | Efficacy limits; L70 50,000 h; drivers fail first |
| <a id="lp-04"></a>LP-04 | Schaezler RN, Cook AJ. Report on ISS O2 Production, Gas Supply & Partial Pressure Management. ICES-2015-146 | https://ntrs.nasa.gov/citations/20150010425 | 200 (PDF md5 match) | STRONG | Electrolysis is the primary O₂ source; six crew |
| <a id="lp-05"></a>LP-05 | Golnas A, Voss S (SunEdison). PV System Reliability: An Operator's Perspective (slides, 2013). Related paper: Golnas A, IEEE J Photovolt 2013;3(1):416–421 | https://pdfs.semanticscholar.org/presentation/7535/1afe78f698d9c94ea6f0e48183712c19a7d5.pdf | 200 (md5 match) | PARTIAL | Inverters dominate tickets and energy loss; modules a small fraction. Journal paper not read |
| <a id="lp-06"></a>LP-06 | Köntges M et al. Review of Failures of Photovoltaic Modules. IEA-PVPS T13-01:2014 | https://iea-pvps.org/wp-content/uploads/2020/01/IEA-PVPS_T13-01_2014_Review_of_Failures_of_Photovoltaic_Modules_Final.pdf | 200 (md5 match) | STRONG | Transport damage 5%; 2% miss warranty at 11–12 yr |
| <a id="lp-07"></a>LP-07 | Köntges M et al. Assessment of Photovoltaic Module Failures in the Field. IEA-PVPS T13-09:2017 | https://iea-pvps.org/wp-content/uploads/2017/09/170515_IEA-PVPS-report_T13-09-2017_Internetversion_2.pdf | 200 | STRONG | Early-life failure clustering; PID; bypass diodes. Paraphrased only, not quoted |
| <a id="lp-08"></a>LP-08 | Laukamp H et al. PV Fire Hazard – Analysis and Assessment of Fire Incidents. 28th EU PVSEC, Paris, 2013 | https://www.ise.fraunhofer.de/content/dam/ise/de/documents/publications/conference-paper/28-eupvsec-2013/Laukamp_5BV771.pdf | 200 | PARTIAL | Installation faults ≈ product defects ≈ 35% each; aged DC switch resistance |
| <a id="lp-09"></a>LP-09 | Golubkov AW et al. Thermal-runaway experiments on consumer Li-ion batteries with metal-oxide and olivin-type cathodes. RSC Adv 2014;4:3633, DOI 10.1039/C3RA45748F | https://doi.org/10.1039/C3RA45748F | 403 on recheck (cached earlier) | STRONG | LFP onset 195 °C; 50 mmol gas; CO 4% |
| <a id="lp-10"></a>LP-10 | Larsson F, Andersson P, Blomqvist P, Mellander BE. Toxic fluoride gas emissions from lithium-ion battery fires. Sci Rep 2017;7:10018, PMID 28855553 | https://www.nature.com/articles/s41598-017-09784-z | 200 | STRONG | HF 20–200 mg/Wh; IDLH 0.025 g/m³; confined spaces. The source's AEGL units are internally inconsistent; not used |
| <a id="lp-11"></a>LP-11 | Ferdigg et al. Batteries 2025;11(9):323, DOI 10.3390/batteries11090323 (LFP / NVPF / NMC vent gas) | https://mdpi-res.com/d_attachment/batteries/batteries-11-00323/article_deploy/batteries-11-00323.pdf | 200 (md5 match) | STRONG | Vent gas mol/Ah, composition, temperature |
| <a id="lp-12"></a>LP-12 | Wittman R, Upadhya S, …, Chalamala B, Preger Y. Update on an Eight-Year Performance, Materials, and Safety Study of Commercial Li-ion Cells. DOE OE Energy Storage Peer Review poster, Sandia, 2026 | https://doepeerreview.sandia.gov/app/uploads/sites/82/2026/07/Preger_Yuliya_Safety.pdf | 200 (md5 match) | STRONG | Still >80% capacity: LFP 9/33, NMC 0/32, NCA 0/31 |
| <a id="lp-13"></a>LP-13 | Viswanathan V, Mongird K, Franks R, Li X, Sprenkle V, Baxter R. 2022 Grid Energy Storage Technology Cost and Performance Assessment. PNNL-33283, Aug 2022 | https://www.pnnl.gov/sites/default/files/media/file/ESGC%20Cost%20Performance%20Report%202022%20PNNL-33283.pdf | 200 (md5 match) | PARTIAL | Cycle and calendar life; lead-acid float 14 yr; PSH 60 yr; H₂ RTE 34%; flow-battery pump MTBF |
| <a id="lp-14"></a>LP-14 | Abarro et al. Batteries 2023;9(7):383 (nickel-iron battery review) | https://mdpi-res.com/d_attachment/batteries/batteries-09-00383/article_deploy/batteries-09-00383.pdf | 200 (md5 match) | PARTIAL | Up to 25 yr; H₂ evolution; Fe passivation |
| <a id="lp-15"></a>LP-15 | Amiryar ME, Pullen KR. A Review of Flywheel Energy Storage System Technologies and Their Applications. Appl Sci 2017;7(3):286 | https://mdpi-res.com/d_attachment/applsci/applsci-07-00286/article_deploy/applsci-07-00286.pdf | 200 | PARTIAL | >20 yr; high self-discharge; rotor hazard |
| <a id="lp-16"></a>LP-16 | Amiryar ME, Pullen KR. Energies 2020;13(17):4441 (flywheel losses / self-discharge) | https://mdpi-res.com/d_attachment/energies/energies-13-04441/article_deploy/energies-13-04441.pdf | 200 | PARTIAL | 25–55% discharge over 24 h depending on vacuum |
| <a id="lp-17"></a>LP-17 | Dalton P et al. (NASA). International Space Station Lithium-Ion Main Battery Thermal Runaway Propagation Test, 2017 (NTRS 20170003873) | https://ntrs.nasa.gov/citations/20170003873 ; cached PDF: https://pdfs.semanticscholar.org/ccea/f8d2e408025e0099c98f9733dad42dcaf3e9.pdf | 200 / 200 (md5 match) | STRONG | 30-cell ORU, 3.95 V/cell EOCV, 10 yr / 60,000-cycle design life; no propagation; barriers, spacing, flame trap |
| <a id="lp-18"></a>LP-18 | Dalton P et al. International Space Station Lithium-Ion Battery Status. NASA Aerospace Battery Workshop, Nov 2018 | https://ntrs.nasa.gov/api/citations/20190002835/downloads/20190002835.pdf | 200 (md5 match) | STRONG | 3.95 V/cell; 60,000-cycle design life; capacity trend |
| <a id="lp-19"></a>LP-19 | EPRI. Insights from EPRI's Battery Energy Storage Systems (BESS) Failure Incident Database: Analysis of Failure Root Cause. Product 3002030360, May 2024 | https://restservice.epri.com/publicdownload/000000003002030360/0/Product | 200 | STRONG | 72% early-life; 11% cells; BOS and controls dominate |
| <a id="lp-20"></a>LP-20 | Carrasco LM, Narvarte L, Martínez-Moreno F, Moretón R. In-field assessment of batteries and PV modules in a large photovoltaic rural electrification programme. Energy 2014;75:281–288, DOI 10.1016/j.energy.2014.07.074 | https://oa.upm.es/31101/1/INVE_MEM_2014_176148.pdf | 200 (md5 match) | STRONG | Battery MTTF 5.5 yr |
| <a id="lp-21"></a>LP-21 | Cooper TR. Pulse charging of lead-acid batteries (MS thesis), West Virginia University, 2002, DOI 10.33915/etd.1223 | https://researchrepository.wvu.edu/etd/1223 | 200 | PARTIAL | Pulse charging fails on sulfated batteries |
| <a id="lp-22"></a>LP-22 | Gibson MA, Poston DI, McClure P, et al. Kilopower Reactor Using Stirling TechnologY (KRUSTY) Nuclear Ground Test Results and Lessons Learned. NASA/TM-2018-219941 | https://ntrs.nasa.gov/citations/20180007389 | 200 (PDF md5 match) | PARTIAL | Load following; array redundancy; TRL 5. Conceptual use only |
| <a id="lp-23"></a>LP-23 | NASA. Multi-Mission Radioisotope Thermoelectric Generator (MMRTG) fact sheet (Mars 2020) | https://www.nasa.gov/wp-content/uploads/2015/08/4_mars_2020_mmrtg.pdf | 200 (md5 match) | PARTIAL | 110 We; ≥14 yr operating life |
| <a id="lp-24"></a>LP-24 | Lucci JM, Alegre R, Vigna L. Renewables in Antarctica: an assessment of progress to decarbonize the energy matrix of research facilities. Antarct Sci 2022;34(5):374–388, DOI 10.1017/S095410202200030X | https://www.cambridge.org/core/journals/antarctic-science/article/renewables-in-antarctica-an-assessment-of-progress-to-decarbonize-the-energy-matrix-of-research-facilities/11AF4776EBF9A902F437394B655B2E14 | 200 | STRONG | Turbine failures; diesel retained; direct drive |
| <a id="lp-25"></a>LP-25 | Australian Antarctic Program. Wind power (Mawson station) | https://www.antarctica.gov.au/antarctic-operations/stations-and-field-locations/amenities-and-operations/renewable-energy/wind-power/ | 200 | STRONG | 2017 critical turbine failure |
| <a id="lp-26"></a>LP-26 | Australian Antarctic Magazine, Issue 6 (Autumn 2004). Mawson: Antarctica's first wind-powered station | https://www.antarctica.gov.au/magazine/issue-6-autumn-2004/feature/mawson-antarcticas-first-wind-powered-station/ | 200 | STRONG | 60% typical, 80% peak wind penetration |
| <a id="lp-27"></a>LP-27 | Waterhouse D (Australian Antarctic Division). Remote Power Supply Case Study: Wind Turbines at Australia's Mawson Station, Antarctica | https://www.idc-online.com/pdf/WATERHOUSE.pdf | 200 (md5 match) | PARTIAL | Direct drive chosen; genset as spinning reserve |
| <a id="lp-28"></a>LP-28 | Sumanik-Leary J, Piggott H, Howell R, While A. Locally manufactured small wind turbines – how do they compare to commercial machines? 9th PhD Seminar on Wind Energy in Europe, Uppsala University Campus Gotland, 2013 | https://scoraigwind.co.uk/wp-content/uploads/2013/11/PhD_Seminar_2013_FullPaper_Sumanik-Leary-FINAL.pdf | 200 (md5 match) | PARTIAL | Built with basic hand tools; lower NPC where maintenance exists |
# Proposed bibliography rows (2)

| ID | Citation | URL | HTTP | Strength | Notes |
|---|---|---|---|---|---|
| <a id="lp-29"></a>LP-29 | Neves P, Gleditsch M, Bennet C, Craig M, Sumanik-Leary J. Assessment of locally manufactured small wind turbines as an appropriate technology for the electrification of the Caribbean Coast of Nicaragua. AIMS Energy 2015;3(1):41–74, DOI 10.3934/energy.2015.1.41 | https://doi.org/10.3934/energy.2015.1.41 | 302 → publisher | PARTIAL | Corrosion, guy wires, magnets, lightning |
| <a id="lp-30"></a>LP-30 | EASA / AEMT. The Effect of Repair/Rewinding on Premium Efficiency/IE3 Motors (2019 study; executive summary and full report) | https://easa.com/resources/resource-library/the-effect-of-repairrewinding-on-premium-efficiencyie3-motors ; full report: https://elr.se/wp-content/uploads/2025/09/EASA-AEMT_RewindStudy2019_FullReport_v0121.pdf | 200 / 200 (full report md5 match) | PARTIAL | Average efficiency change −0.1% (range −0.5 to +0.3%) |
| <a id="lp-31"></a>LP-31 | Smith N. Motors as Generators for Micro-hydro Power. Practical Action Publishing | https://practicalactionpublishing.com/book/1444/motors-as-generators-for-micro-hydro-power | 200 | STRONG (technique precedent) | Induction motor as generator |
| <a id="lp-32"></a>LP-32 | Pico Hydro Demonstration Scheme, Kathamba, Kenya — Community Pico Hydro Case Study 1 (part 2) | https://picohydro.org.uk/docs/KenyaCaseStudy1_2.pdf | 200 (md5 match) | PARTIAL | 1.5 kW IP55 induction motor used as generator |
| <a id="lp-33"></a>LP-33 | Butchers J, Williamson S, Booker J, Tran A, et al. Understanding sustainable operation of micro-hydropower: a field study in Nepal. Energy Sustain Dev 2020;57:12–21, DOI 10.1016/j.esd.2020.04.007 | https://research-information.bris.ac.uk/en/publications/understanding-sustainable-operation-of-micro-hydropower-a-field-s/ | 200 | PARTIAL | Trained operators; departure shock. Abstract only (full PDF blocked) |
| <a id="lp-34"></a>LP-34 | Lohani et al. Sci Rep 2025 (biogas plant functionality/abandonment, Nepal, 2,559 households), PMID 41298485 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12657903/ | 200 | PARTIAL | 54% abandoned; mixer, main valve, gas pipe |
| <a id="lp-35"></a>LP-35 | Ouko C, Sambuli D, Mutimba S. Biodigester functionality assessment – Kenya. African Biodigester Component (EnDev / SNV), 2022 | https://endev.info/wp-content/uploads/2022/12/ABC-Kenya_Functionality-assessment.pdf | 200 (md5 match) | PARTIAL | From 60 to 81%; 82% functional in survey of 300 |
| <a id="lp-36"></a>LP-36 | Vranová M, Štěpánková L, Kushkevych I, Vítěz T, Trávníček P. Occupational injuries caused by exposure to hydrogen sulfide generated by microbial activity. Environ Occup Health Pract 2026;8(1), PMID 42798716 | https://pubmed.ncbi.nlm.nih.gov/42798716/ | 203 page / 200 E-utilities | STRONG | Olfactory fatigue; rapid collapse |
| <a id="lp-37"></a>LP-37 | Kurtz J, Saur G, Sprik S. Hydrogen Fuel Cell Performance as Telecommunications Backup Power in the United States. NREL/TP-5400-60730 (OSTI 1260144) | https://www.nrel.gov/docs/fy16osti/60730.pdf | timeout on recheck (cached earlier) | PARTIAL | 99.5% start reliability; 65 h continuous run |
| <a id="lp-38"></a>LP-38 | Bradford J, Byrne T (Energy Saving Trust). The UK heat pump field trial: findings from phase 2. eceee Summer Study 2013, paper 7-100-13 | https://proceedings.eceee.org/papers/proceedings2013/7-100-13_Bradford.pdf | 200 (md5 match; corrected online version) | PARTIAL | Mean SPF 2.2 air / 2.3 ground source; measured ranges 1.2–3.2 air, 1.3–3.3 ground. **Re-checked 2026-10-09 against the corrected version**: the eceee paper page carries the erratum "Numbers have been corrected throughout the paper from the printed version", and its download link redirects to this PDF (md5 14b707bd…, created 22 Aug 2013). Quote and ranges match → verified |
| <a id="lp-39"></a>LP-39 | Coordinating Research Council. Diesel Fuel Storage and Handling Guide. CRC Report No. 667, 2014 | https://crcao.org/wp-content/uploads/2019/05/CRC-667.pdf | 200 (file differs from cached copy; same report title) | STRONG (mechanism) | Degradation mechanism; no storage-life months figure |
| <a id="lp-40"></a>LP-40 | Gerber DL, Vossos V, Feng W, Marnay C, Nordman B, Brown R. A simulation-based efficiency comparison of AC and DC power distribution networks in commercial buildings. Appl Energy 2018;210:1167–1187 | https://eta-publications.lbl.gov/sites/default/files/a_simulation-based_efficiency_compairsion_of_ac_and_dc_power_distnets_in_comm_bldgs.pdf | 200 | PARTIAL | 12% baseline savings, up to 18% |
| <a id="lp-41"></a>LP-41 | NFPA Research. Home Electrical Fires (2020–2024 data) | https://content.nfpa.org/-/media/Project/Storefront/Catalog/Files/Research/NFPA-Research/Electrical/osHomeElectricalFires.pdf | 200 (md5 match) | STRONG (data) | Arcing 64%; cable insulation first ignited 36%. Data only, not precedent |
| <a id="lp-42"></a>LP-42 | US CPSC. Economic Considerations – Arc Fault Circuit Interrupter Replacements (staff memo, 2003) | https://www.cpsc.gov/s3fs-public/ecafci.pdf | 200 (md5 match) | PARTIAL | "50% or more" is a modelled estimate |
| <a id="lp-43"></a>LP-43 | US CPSC. Economic Considerations – Ground Fault Circuit Interrupters (staff memo) | https://www.cpsc.gov/s3fs-public/ecgfci.pdf | 200 (md5 match) | PARTIAL | 81–95% effective (earlier UL study) |
| <a id="lp-44"></a>LP-44 | Assink RA, Gillen KT, Bernstein R. Nuclear Energy Plant Optimization (NEPO) Final Report on Aging and Condition Monitoring of Low-Voltage Cable Materials. SAND2005-7331 | https://digital.library.unt.edu/ark:/67531/metadc879359/ | 200 (OSTI biblio 404 on recheck) | STRONG (lab) | Arrhenius extrapolation overestimates life. Quote from Sandia publication-page abstract |
| <a id="lp-45"></a>LP-45 | Bulzacchelli MT, Vernick JS, Webster DW, Lees PS. Effects of the Occupational Safety and Health Administration's control of hazardous energy (lockout/tagout) standard on rates of machinery-related fatal occupational injury. Inj Prev 2007;13(5):334–338, PMID 17916891 | https://pubmed.ncbi.nlm.nih.gov/17916891/ | 203 page / 200 E-utilities | PARTIAL | No population-level effect of the standard |
| <a id="lp-46"></a>LP-46 | Bulzacchelli MT, Vernick JS, Sorock GS, Webster DW, Lees PS. Circumstances of fatal lockout/tagout-related injuries in manufacturing. Am J Ind Med 2008;51(10):728–734, PMID 18702095 | https://pubmed.ncbi.nlm.nih.gov/18702095/ | 203 page / 200 E-utilities | PARTIAL | ≥58.8% of fatal incidents: no lockout attempted |
| <a id="lp-47"></a>LP-47 | Parker DL, Yamin SC, Xi M, et al. Findings From the National Machine Guarding Program: A Small Business Intervention: Lockout/Tagout. J Occup Environ Med 2016;58(1):61–68, PMID 26716850 | https://pubmed.ncbi.nlm.nih.gov/26716850/ | 203 page / 200 E-utilities | PARTIAL | LOTO procedure score 8→33%; programme 55→76% |
| <a id="lp-48"></a>LP-48 | McCann M, Hunting KL, Murawski J, Chowdhury R, Welch L. Causes of electrical deaths and injuries among construction workers. Am J Ind Med 2003;43(4):398–406, PMID 12645095 | https://pubmed.ncbi.nlm.nih.gov/12645095/ | 203 page / 200 E-utilities | STRONG | Arc flash 31% of injuries, <2% of deaths |
| <a id="lp-49"></a>LP-49 | Arnoldo BD, Purdue GF, Kowalske K, et al. Electrical injuries: a 20-year review. J Burn Care Rehabil 2004;25(6):479–484, PMID 15534455 | https://pubmed.ncbi.nlm.nih.gov/15534455/ | 203 page / 200 E-utilities | PARTIAL | Mortality 5.3% HV / 2.8% LV / 1.1% arc |
| <a id="lp-50"></a>LP-50 | Campbell RB, Dini DA. Occupational Injuries From Electrical Shock and Arc Flash Events. Fire Protection Research Foundation, March 2015 | https://www.nfpa.org/education-and-research/research/fire-protection-research-foundation/projects-and-reports/occupational-injuries-from-electrical-shock-and-arc-flash-events | 200 (EFCOG-hosted PDF copy also 200) | STRONG | ~6,000 worker deaths 1992–2013; energised work; insufficient training |
| <a id="lp-51"></a>LP-51 | Taylor AJ, McGwin G, Valent F, Rue LW. Fatal occupational electrocutions in the United States. Inj Prev 2002;8(4):306–312, PMID 12460968 | https://pubmed.ncbi.nlm.nih.gov/12460968/ | 203 page / 200 E-utilities | PARTIAL | Training needs, incl. non-electrical workers |
| <a id="lp-52"></a>LP-52 | Kowalski-Trakofler K, Barrett E. Reducing non-contact electric arc injuries: an investigation of behavioral and organizational issues. J Safety Res 2007;38(5):597–608, PMID 18023645 | https://pubmed.ncbi.nlm.nih.gov/18023645/ | 203 page / 200 E-utilities | PARTIAL | 836 reports; behavioural factors |
| <a id="lp-53"></a>LP-53 | PubChem. Hydrogen (CID 783), Flammable Limits | https://pubchem.ncbi.nlm.nih.gov/compound/783 | 200 (PUG-View JSON 503 on recheck; cached earlier) | STRONG | LFL 4.0%, UFL 75% by volume |
| <a id="lp-54"></a>LP-54 | Mongird K, Viswanathan V, Alam J, Vartanian C, Sprenkle V, Baxter R. 2020 Grid Energy Storage Technology Cost and Performance Assessment. DOE/PA-0204, Dec 2020 (redox flow section) | https://www.pnnl.gov/sites/default/files/media/file/Final%20-%20ESGC%20Cost%20Performance%20Report%2012-11-2020.pdf | 200 (live file re-read 2026-10-09) | PARTIAL | Electrolyte essentially does not degrade; stacks/membranes ~10 yr. **Re-checked 2026-10-09 against the live PDF** (2,497,051 bytes; created 11 Dec 2020; authors Mongird, Viswanathan, Alam, Vartanian, Sprenkle, Baxter on the title page): "the electrolyte essentially does not degrade, while stack components such as membranes and electrodes may need replacement every 10 years" → verified |

---

# Proposed placement
| Finding / defaults | Volume → chapter → section |
|---|---|
| LB-1…LB-6, load worksheet §2.3, electrolysis and food-light arithmetic | Prep 6 → **new §6.6 Load budget per person** |
| Generation table §3.1, G-1…G-12 | Prep 6 → §6.1–6.2 (expand) + **new §6.7 Generation options compared** |
| G-1 (no combustion on habitat air) | Prep 6 §6.7 **and** Prep 7 (air) cross-reference **and** Crisis 2 (fire/atmosphere) |
| Storage table §4.1, compartment §4.3, S-1…S-12 | Prep 6 → **new §6.8 Storage and battery compartment** |
| Battery gas/fire response (FT-3 gas branch) | Crisis 2 → fire/toxic-atmosphere section; Crisis 29 → **new §29.6** |
| Distribution §5, D-1…D-10 | Prep 6 → **new §6.9 Distribution and protection** |
| Burn-in and design rules §6.1 | Prep 6 → **new §6.10 Build and commissioning** |
| Spares §6.2, tools §6.3 | Prep 6 → **new §6.11** + Prep 5 BOM (power section, materials only) |
| Documentation §6.4 | Prep 6 §6.11 + Prep 33 (records / ageing assets) |
| Roles and skills §6.5 | Prep 6 → **new §6.12** + Prep 22 (training) + Prep 3 (roles) |
| Monitoring and PM §7.1–7.2 | Crisis 29 → **new §29.5 Watch routine and PM**; Prep 6 §6.5 (extends 6.5-2) |
| Fault trees FT-1…FT-6 | Crisis 29 → **new §29.7 Fault trees**; Crisis 3 §3.3 (power casualty: FT-1 summary) |
| Swap vs repair §7.4 | Crisis 29 → **new §29.8** |
| Degraded-mode ladder §7.5 | Crisis 29 → §29.1 (extends C29-1) + Prep 6 degrade tiers |
| Rebuild from scrap §7.6 | Prep 31 (manufacturing/repair) + Crisis 29 → **new §29.9** |
| Maintainer safety §8, E-1…E-6 | Prep 6 §6.4 (extends age gate) + Prep 22 + Crisis 3 (electrical injury first-aid cross-reference) |
| Heat pumps (G-10) | Prep 11 (thermal) cross-reference |
| Crop-light load (LB-3), LED driver spares | Prep 9 (food production) cross-reference |
| Biogas (G-6), H₂S | Prep 10 (waste) cross-reference |
| Tiebreaks §9 | 04-decisions/tiebreaks.md (proposed rows) |
| Gaps §10 | Home.md gap list / phase backlog |
- Chapter numbers follow the current Home.md map; re-map if the book structure changes.

---

## Quote check
- Script: `/workspace/lp-src/qcheck.py` (outside the wiki). For every double-quoted string in §1–§11, it checks each `...`-separated segment against the cached text of the LP source(s) cited on that line or bullet. Normalisation: whitespace, line-break hyphenation, curly vs straight quotes, ligatures.
- Run 2026-10-09 (America/Toronto): **99 pass · 3 flagged**. All 3 were resolved by manual inspection:
  - LP-09 Golubkov: the text matches, but PDF extraction dropped the degree glyph ("195  C" in the extracted text). Verbatim in the article → **manual pass**.
  - LP-12 Sandia poster: the source breaks "long-" / "term" across a line, so the extracted text reads "longterm". Verbatim as printed → **manual pass**.
  - "Comprehensive Review of Major Fires" (§11): a document title in the blocked-sources table, not a source quote → **n/a**.
- Verbatim fixes made during the check:
  - ISS "3.95 V/cell End of Charge Voltage" and "10 year (60,000 cycles) life" were first attributed to LP-18; the check found them in LP-17. Moved, and LP-18 now quotes its own "Batteries being operated at EOCV of 3.95V".
  - The BVAD "keep alive" quote now uses the source's curly inner quotes.
- Paraphrased only, not quoted: LP-07 (IEA 2017), LP-13 numeric table values, LP-49 mortality figures, LP-47 score changes (verified in the abstract: procedure score "8% to 33%", programme score "55% to 76%").
