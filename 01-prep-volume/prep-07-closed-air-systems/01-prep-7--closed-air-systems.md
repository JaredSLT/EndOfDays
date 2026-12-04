# Prep 7 — Closed air systems

| Field | Value |
|---|---|
| Volume | [Volume I — Prep (before cut-off only)](../_index.md) |
| Chapter | Prep 7 |
| Readiness (latest audit, §12 2026-10-09) | **READY** — evidence items 136 (STRONG 12 / PARTIAL 105 / SPECULATIVE 19; spec 14%); key rules: outcome 8, uncited 4 |
| Matching chapter(s) | [Crisis 3](../../02-crisis-volume/crisis-03-life-support-casualty-procedures.md) |

## Purpose

**Purpose.** Design and certify closed air loops with buffers, monitoring, and dissimilar backup.

## Sections

- 7.1 Closed-air doctrine and external-intake caution **[E]**
- 7.2 O₂ / CO₂ / trace contaminants monitoring **[T/S]**
  - + CO₂ and O₂ numeric limits (see 7.7) (P0-31)
- 7.3 Scrubbing, generation, and buffer sizing **[S]**
- 7.4 Single-failure tolerance and abort criteria **[T/S]**
- 7.5 Fire / toxic atmosphere interface **[T]**
  - + No combustion on habitat air; battery-gas cross-ref (Prep 6 §6.7–6.8) (P0-31)
- 7.6 Gas build-up tracking over years (N₂O, ethylene, CO, VOCs) **[T/S]** *(added 2026-10-09, P0-28)*
- 7.7 O₂ and CO₂ rates and safe ranges (research §7.A) **[E/T]** (P0-31)
- 7.8 O₂ supply options; candle rules (§7.B) **[T/S]** (P0-31)
- 7.9 CO₂ removal options; lime fallback (§7.C) **[T/S]** (P0-31)
- 7.10 Closing the O₂ loop: Sabatier / Bosch (§7.D) **[S]** (P0-31)
- 7.11 Trace contaminants and off-gassing (§7.E) **[T/S]** (P0-31)
- 7.12 Fire and oxygen-generator hazards (§7.F) **[E/T]** (P0-31)
- 7.13 Pressure and leaks (§7.G) **[T]** (P0-31)
- 7.14 Build before sealing: air BUILD checklist (§7.H) **[T]** (P0-31)
- 7.15 Operate & fix when sealed → Crisis 3 §3.7 (CO₂-rising and O₂-falling fault trees, degraded modes, rebuild) **[E/T/S]** (P0-31)
- 7.F Detection, compartments, sprinklers, combustibles, night watch **[T/S]** (P0-32)
- Operate & fix — emergencies research (P0-32): Crisis 2 §2.F3 / Prep 7 §7.F — Suppression agents and their toxicity · Case studies (fire) · Crisis 2 §2.T2 — Ammonia (cooling / refrigeration loops, waste) · Crisis 2 §2.T3 — Refrigerants and agent gases, CO, H2, battery off-… · Crisis 3 §3.A — Atmosphere failures: how fast O2 low, O2 high and C… · B1.3 Containment: isolation rooms and negative pressure without a h… · B1.9 Defaults (proposed) — infectious outbreak (shared air) · B6.8 Defaults (proposed) — poisoning
- Prevention & drills — emergencies research (P0-32): Prep 4 / Prep 7 §7.G / Prep 33 — Leak and breach preparedness: buil… · Prep 4 / Crisis 3 §3.R — Radon and outside contamination in sealed … · B1.7 Prevention and preparedness — infectious outbreak (shared air) · B6.6 Prevention and preparedness — poisoning · 3.1 Compartmentalization and zoning · 3.2 Safe havens and refuges

## Current defaults (Key rules)

*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*

- MUST default to closed air loops; external intake = extreme caution + quarantine posture.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST achieve single-failure tolerance for breathable atmosphere.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST maintain consumable bridge for repair time (≥1-year filters/reagents where applicable) *(binding aligned to P0-11 / Prep 23 2026-10-09, phase4 audit C4; 1-yr figure PARTIAL engineering judgment, Uncertainty #3)*.
  - ↳ *register:* [P0-11](../../04-decisions/register.md#p0-11) · *strength:* PARTIAL
  - ↻ *2026-10-09 ([P0-31f](../../04-decisions/register.md#p0-31f)):* stored O₂ is the ≥90-day bridge, and LiOH or lime is the ≥90-day CO₂ reserve, inside the ≥90-day total-loss layer. Candles are emergency-only, not that bridge. No live burn inside the habitat.
- MAY use approved technique menus for scrubber chemistry.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST trend trace gases (N₂O, ethylene, CO, VOCs) over years, not only alarm on peaks (LG-03 — PARTIAL) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* PARTIAL
- **MUST** hold the 7-day mean CO₂ ≤0.2 kPa (1.5 mmHg, ≈2,000 ppm) in living and sleeping areas, with ≤0.33 kPa (2.5 mmHg) as the hard 7-day ceiling, and act at any reading ≥0.53 kPa (4 mmHg) (LA-01, LA-10 — PARTIAL; limits **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-ranges)).
  - ↳ *register:* [P0-31d](../../04-decisions/register.md#p0-31d) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST** hold pO₂ ≥19.5 kPa nominal and alarm at ≤18.6 kPa; MUST NOT enrich above ≈21–22 % O₂ at about 101 kPa (upper alarm 23 %). If total pressure is not about 101 kPa, percent must not be used. Do not use 23.5 % as the band (LW-01, LA-08 — PARTIAL; LA-14; **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-ranges)).
  - ↳ *register:* [P0-31e](../../04-decisions/register.md#p0-31e) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST** have ≥3 dissimilar O₂ sources (electrolysis N+1; stored O₂ for ≥90 days at full crew as the bridge; crops as supplement). Candles are emergency-only, not the 90-day stock, and there is no live burn inside the habitat (LA-16, LA-20, LA-21, LA-23 — PARTIAL; 90 days **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-o2)).
  - ↳ *register:* [P0-31f](../../04-decisions/register.md#p0-31f) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST** have ≥2 regenerable CO₂ removers of different principle plus LiOH or lime for ≥90 days at full crew, sized from the 95th-percentile CO₂ rate (about 1.31 kg/person-day), not the mean. Arithmetic already printed in this file, and it is speculative stoichiometry, not a measured canister mass: 1.31 ÷ 0.92 ≈ 1.42 kg LiOH per person-day theoretical (more in practice); lime 1.68 × 1.31 ≈ 2.20 kg per person-day. The 1.2 kg and ~1.8 kg lines used the mean 1.085 kg and are not the reserve size. A kiln belongs outside the breathing volume; otherwise the chemical reserve is finite (LA-09, LA-25 — PARTIAL; 90 days **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-co2)).
  - ↳ *register:* [P0-31f](../../04-decisions/register.md#p0-31f) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST NOT** depend on Sabatier or Bosch CO₂ reduction for survival (LA-11, LA-25 — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-sabatier)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* PARTIAL
- **MUST** run two trace-contaminant paths (activated charcoal + catalytic oxidiser) and bake out and ventilate the space before sealing (LA-12, LA-13, LA-25 — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-tcc)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* PARTIAL
- **MUST** provide emergency breathing (smoke hood or mask with its own O₂) at every bunk and work area (LA-17 — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-fire)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* PARTIAL
- **MUST** install interconnected, hardwired smoke detection with battery back-up in every room including sleeping rooms, plus heat detection in galley and generator rooms (P7-F1; EA-10 — STRONG) (**P0-32 2026-10-09**, [`research/emergencies-A-physical-2026-10-09-fire.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-fire.md#src-ea-fire-detect)).
  - ↳ *register:* [P0-32](../../04-decisions/register.md#p0-32) · *strength:* STRONG
- **MUST** stage tested breathing masks for 125 % of the population at each refuge and in each compartment, check them monthly and practise donning them in drills (C-DP-35; EC-18, EC-17 — PARTIAL; 125 % = MISSION TIEBREAK — SPECULATIVE) (**P0-32 2026-10-09**, [`research/emergencies-C-framework-human-2026-10-09-human-cases.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09-human-cases.md#src-ec-6)).
  - ↳ *register:* [P0-32g](../../04-decisions/register.md#p0-32g) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST** keep closed recirculation as the default, and if any outside air is brought in, filter it and measure inside particulate (EV-11 — PARTIAL: indoor fine particulate tracked outdoor wildfire smoke, ρ = 0.91, and a portable cleaner cut it 73 % at work and 92 % off work) (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-smoke)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* PARTIAL
- **MUST** treat leak rate as following the pressure difference across the shell, so a persistent difference either lets inside air out or draws outside air in, and stay closed unless the inside air is the worse hazard (EA-33, EA-34 — PARTIAL). No new pascal threshold (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-not-found)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* PARTIAL
- **MUST NOT** drop a person to a lower pressure for outside work without a denitrogenation step already tested on that profile and a treatment path that includes a hyperbaric chamber (EV-10 — STRONG: symptoms in 17 % of 426 exposures; one-third of test aborts needed the chamber). No prebreathe duration is taken from that paper (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-dcs)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* STRONG
- **SHOULD** treat a rising carbon dioxide reading in occupied air as a headache and ventilation fault below the emergency level: each 1 mmHg rise doubled the odds of a reported headache in flight (EV-08 — PARTIAL). The 7-day hard ceiling stays P0-31d (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-co2)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* PARTIAL
- **MUST** size hardware and crisis clocks for about 1.31 kg CO₂ and 1.08 kg O₂ per person-day (95th percentile already in this file). The mean rates (about 1.085 kg CO₂ and 0.895 kg O₂) are not the procedure clock and are not the cautious end.
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* MISSION TIEBREAK
- A SMAC or other agency table is precedent, not a MUST. The one CO note that stays is the labelled tiebreak already in the jot.
  - ↳ *register:* none cited · *strength:* PRECEDENT
- Every number here is for about 1 g. Partial and near-zero g are unquantified. Publish no partial-g setpoint.
  - ↳ *register:* none cited · *strength:* not labelled in outline

