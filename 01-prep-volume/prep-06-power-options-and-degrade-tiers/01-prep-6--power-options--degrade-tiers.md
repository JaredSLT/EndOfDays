# Prep 6 — Power options & degrade tiers

| Field | Value |
|---|---|
| Volume | [Volume I — Prep (before cut-off only)](../_index.md) |
| Chapter | Prep 6 |
| Readiness (latest audit, §12 2026-10-09) | **READY** — evidence items 172 (STRONG 43 / PARTIAL 99 / SPECULATIVE 30; spec 17%); key rules: outcome 10, uncited 4 |
| Matching chapter(s) | [Crisis 3](../../02-crisis-volume/crisis-03-life-support-casualty-procedures.md) · [Crisis 29](../../02-crisis-volume/crisis-29-power-degradation-generation-loss.md) |

## Purpose

**Purpose.** Prevent single-point power failure and define graceful degrade from high-tech to manual.

## Sections

- 6.1 Power option menu (do not single-point the habitat) **[T/S]**
  - + Generation comparison and G-1..G-12 (see 6.7) (P0-31)
- 6.2 Degrade tiers: high → mid → manual **[E/T]**
  - + Degraded-mode ladder TIER H / M1 / M2 / L / 0 with triggers (Crisis 29 §29.1) (P0-31)
- 6.3 Independent routing for catastrophic loads **[S]**
- 6.4 Watchstanding and load-shed procedures (pre-cut-off training) **[T]**
  - + Maintainer safety E-1..E-7: lockout, test before touch, two-person work (see 6.12) (P0-31)
- 6.5 Power equipment lifespan: decline rates, output log, battery storage, replacement plan **[T]** *(added 2026-10-09, P0-28; Crisis counterpart: Crisis 29)*
  - + Monitoring and PM intervals (Crisis 29 §29.5) (P0-31)
- 6.6 Load budget per person (keep-alive / full; food light sized first) **[E/T]** (P0-31)
- 6.7 Generation options compared (no combustion on habitat air) **[T/S]** (P0-31)
- 6.8 Storage and battery compartment **[S]** (P0-31)
- 6.9 Distribution, protection and electrical fire **[S]** (P0-31)
- 6.10 Build before sealing: design rules, ≥24-month burn-in, commissioning **[T/S]** (P0-31)
- 6.11 Spares, tools, test equipment and documentation **[T]** (P0-31)
- 6.12 Roles, skills and maintainer safety **[T]** (P0-31)
- 6.13 Operate & fix when sealed → Crisis 29 §29.5–29.9 (watch routine, fault trees FT-1..FT-6, swap vs repair, degraded ladder, rebuild from scrap) **[T/S]** (P0-31)
- Operate & fix — emergencies research (P0-32): Crisis 2 §2.T2 — Ammonia (cooling / refrigeration loops, waste) · Crisis 2 §2.T3 — Refrigerants and agent gases, CO, H2, battery off-…
- Prevention & drills — emergencies research (P0-32): Prep 7 §7.F / Prep 4 — Detection, compartments, sprinklers, combust…

## Current defaults (Key rules)

*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*

- MUST prefer dissimilar redundancy and independent routing for catastrophic loads.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST define graceful degrade tiers before cut-off.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- SHOULD train load-shed drills monthly with fire/LS suite.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MAY select among approved option menus by local energy availability.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST size generation to cover life-support load at planned end of equipment life using measured decline (solar 0.5–0.8 %/yr; wind 0.2–1.6 %/yr), and log each generator's output monthly against expected (LG-08, NX-12, NX-13 — STRONG) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* STRONG
- MUST store spare lithium-ion batteries part-charged and cool, well below 35 °C (95 °F) (NX-14, NX-15 lab data — PARTIAL) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* PARTIAL
  - ↻ *2026-10-09 ([P0-31g](../../04-decisions/register.md#p0-31g)):* consistent with LFP-only banks and the isolatable battery compartment; applies to LFP spares too
- **MUST NOT** run any combustion engine, burner or biogas engine on habitat air or exhaust into it; intake and exhaust go fully outside the envelope, else no combustion generation (stoichiometry: a 10 kWe diesel uses the O₂ of ≈257 people; DL-15 — STRONG) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-3-3)).
  - ↳ *register:* [P0-31h](../../04-decisions/register.md#p0-31h) · *strength:* STRONG
- **MUST** write keep-alive and full per-person load budgets from measured draw, with food lighting as its own line. The jot range ≈2–26 kW per person (≈50–625 kWh/person/day), including about 25 kW, stays speculative and is not a planning MUST (LP-01, LP-02, LP-03 — PARTIAL; planning value **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-2-4)).
  - ↳ *register:* [P0-31c](../../04-decisions/register.md#p0-31c) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST** meet keep-alive with the single largest source offline (N-1), which is what this file’s later load-budget row (LB-5) says. N-2 for keep-alive is a labelled tiebreak, not also a MUST. N-1 and N-2 still disagree, so this does not close that gap (LB-5 — **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-2-4)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* MISSION TIEBREAK; SPECULATIVE
- **MUST** use LFP (or a demonstrably less flammable chemistry) for Li-ion banks and MUST NOT keep NMC/NCA bulk storage in habitat air; house every bank in an isolatable compartment vented outside and prove no cell-to-cell spread by a single-cell trigger test before sealing (LP-09, LP-11, LP-12, LP-17 — STRONG, lab / ISS) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-4-4)).
  - ↳ *register:* [P0-31g](../../04-decisions/register.md#p0-31g) · *strength:* STRONG
- **MUST** monitor battery-compartment H₂, CO and HF, with a habitat repeater alarm, then isolate and ventilate outside. Do not open the room. The 0.4 % vol and 1 % vol figures are a labelled tiebreak, not an unlabelled MUST (LP-10, LP-53, LA-13; set points **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-4-4)).
  - ↳ *register:* [P0-31g](../../04-decisions/register.md#p0-31g) · *strength:* MISSION TIEBREAK; SPECULATIVE
- **MUST** run the complete plant in final configuration at realistic load for ≥24 months before sealing (LP-19: 72 % of battery-system failures in build, commissioning or the first 2 years — STRONG; duration **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-6-1)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* MISSION TIEBREAK; STRONG; SPECULATIVE
- **MUST** isolate, lock, tag and test before touch, and MUST NOT work on energised conductors (LP-46 — PARTIAL; LP-50 — STRONG); two-person work on battery strings and above 50 V (**MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-8-2)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* MISSION TIEBREAK; STRONG; PARTIAL; SPECULATIVE
- **SHOULD** keep spares first for inverter boards, controllers, fans, contactors and LED drivers — the parts that fail, not the expensive core (LP-05, LP-03 — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-6-2)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* PARTIAL
- **MUST** name a heat sink outside the occupied air (ground, outside air, or a radiator or exchanger outside the pressure shell) and prove it with an occupancy test that includes occupant heat and scrubber heat (EV-05 — STRONG: from 13–16 °C mine air, with ventilation blocked, mid-height air still rose 7.7–12.6 °C over 96 h and wet-test humidity approached 88–95 % at 117 W per simulated occupant). The 35 °C / 96 h mine figures are precedent, not a book limit, and the ≥72 h refuge stock (P0-32d) is unchanged (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-heat)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* STRONG
- **SHOULD** keep a way to restore orientation that does not depend on the people inside noticing it first (EV-01 — PARTIAL: unplanned thrusters moved a station out of orientation; ground teams regained attitude; the crew was not in danger). That page does not report a power loss or a thermal loss (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-attitude)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* PARTIAL
- **MUST** treat a docked craft’s external cooling loop as its own heat-rejection system: it can leak while the habitat crew stays inside and does not go out to it (EV-04 — PARTIAL) (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-soyuz)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* PARTIAL
- **MUST** put measured electrical oxygen on the keep-alive line when oxygen is made electrically. The ≈310 W figure is a speculative worked example (60 % efficiency is an assumption, and it uses the mean oxygen rate) and is not a MUST.
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* SPECULATIVE
- The manual tier was not designed: no manual air mover is specified in this file, a bag of absorbent does not scrub a room unless air moves, and heat rejection is not comfort HVAC. The crisis card goes to refuge. Gravity feed is about 1 g only.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- Hydrogen and heavy-gas high/low detector placement is about 1 g only. In partial or near-zero g, sample the volume.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- No water sprinkler for a lithium-ion battery room. Isolation, outside vent, do not open.
  - ↳ *register:* [P0-31g](../../04-decisions/register.md#p0-31g) · *strength:* PARTIAL
- Small fission and RTG are not a crew option unless a specialist programme supplies and maintains them.
  - ↳ *register:* none cited · *strength:* not labelled in outline

## Outline notes

**Analog strength:** STRONG (NASA human-rating / ECLSS backup practice).
**Source families:** NASA-STD-8719.29 concepts; ISS ECLSS cross-segment backup; NASA-STD-3001 Vol 2.
**Diagrams planned:** Degrade-tier ladder; dual-string power schematic (generic); load-shed priority board.
**Research Appendix hooks:** Human-rating notes; power architecture worksheets.
**Uncertainty:** Exact N+1 vs N+2 depends on mass/energy budget (**PARTIAL**).

