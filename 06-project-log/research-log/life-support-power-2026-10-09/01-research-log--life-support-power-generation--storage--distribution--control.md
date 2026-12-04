# Research log — Life support: POWER (generation · storage · distribution · control)

| Field | Value |
|---|---|
| **Date** | 2026-10-09 (America/Toronto) |
| **Track** | Life-support bare essentials → POWER |
| **Status** | Jot notes · merged into chapters 2026-10-09 (user decision [P0-31](../../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a..P0-31j |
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

