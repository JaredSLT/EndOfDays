# Prep 8 — Closed water systems

| Field | Value |
|---|---|
| Volume | [Volume I — Prep (before cut-off only)](../_index.md) |
| Chapter | Prep 8 |
| Readiness (latest audit, §12 2026-10-09) | **READY** — evidence items 78 (STRONG 3 / PARTIAL 62 / SPECULATIVE 13; spec 17%); key rules: outcome 7, uncited 4 |
| Matching chapter(s) | [Crisis 3](../../02-crisis-volume/crisis-03-life-support-casualty-procedures.md) |

## Purpose

**Purpose.** Design potable and process water loops with recycle, hygiene, and catastrophic-path tolerance.

## Sections

- 8.1 Closed-water doctrine **[E]**
- 8.2 Potable / grey / process segregation **[T]**
- 8.3 Purification, storage, and spares **[T/S]**
  - + Treatment chains (8.7); sealed potable reserve ≥90 days of 20 L/person/day (P0-31a)
- 8.4 External water = extreme caution **[E/T]**
- 8.5 Mapping graves / waste away from water (pre-plan) **[T]**
- 8.6 Water budget per person: ≥5.3 L/person/day drink + food (research §8.A) **[E/T]** (P0-31)
- 8.7 Treatment chains compared (§8.B) **[T/S]** (P0-31)
- 8.8 Potability targets and field tests (§8.C) **[E/T]** (P0-31)
- 8.9 Closing the loop: achievable recovery and losses (§8.D) **[T/S]** (P0-31)
- 8.10 Humidity, condensate and crop water load (§8.E) **[T]** (P0-31)
- 8.11 Build before sealing: water BUILD checklist (§8.F) **[T]** (P0-31)
- 8.12 Operate & fix when sealed → Crisis 3 §3.8 and Crisis 6 §6.6 ("unsafe drinking water" fault tree, decision levels, degraded modes, rebuild) **[E/T/S]** (P0-31)
- Operate & fix — emergencies research (P0-32): Crisis 3 §3.W — Flooding, internal water leaks and electricity in w… · B2.8 Defaults (proposed) — water-supply contamination
- Prevention & drills — emergencies research (P0-32): B2.6 Prevention and preparedness — water-supply contamination

## Current defaults (Key rules)

*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*

- MUST default to closed water; external intake extreme caution.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST keep potable path single-failure tolerant within survival time.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- SHOULD pre-map burial and waste sites away from water sources.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MAY select among approved purification technique menus.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- **MUST** budget ≥5.3 L/person/day accessible potable water for drinking + food, more in heat or hard work; the BVAD ≈3.5 L figure sizes average loop throughput only, never a ration or floor (EB-27 — PARTIAL; LW-01) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-budget)).
  - ↳ *register:* [P0-31a](../../04-decisions/register.md#p0-31a) · *strength:* PARTIAL
- **MUST** hold a sealed potable reserve ≥90 days of the 20 L/person/day floor plus make-up for loop losses, and never draw the 5.3 L drinking share for other uses (LW-02, LW-03, EB-27; 90 days **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-closure)).
  - ↳ *register:* [P0-31a](../../04-decisions/register.md#p0-31a) · *strength:* MISSION TIEBREAK; SPECULATIVE
- **MUST** plan ≤93–94 % water recovery without brine processing and ≈98 % with it; never 100 % (LW-03, LA-25 — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-closure)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* PARTIAL
- **MUST** make string 1 buildable and repairable (settle / sand + chlorine, or a still) and string 2 high-LRV and spares-based (UF/RO + UV); remove turbidity before disinfecting; never rely on chlorine alone for protozoa (LW-07; LW-10 point-of-use filtration RR 0.50 — STRONG; pairing **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-chains)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* MISSION TIEBREAK; STRONG; SPECULATIVE
- **MUST NOT** use iodine as the long-term drinking disinfectant; tablets ≤1 week (LW-07; LW-08: TSH +122 % in 7 days — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-chains)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* PARTIAL
- **MUST** test E. coli weekly per string and after any repair, using a no-lab compartment bag test (LW-13 field = lab — PARTIAL; interval **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-potability)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST** size crop-zone condensers from transpiration × canopy area with N+1 units (LW-01, LW-25 — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-humidity)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* PARTIAL

## Outline notes

**Analog strength:** STRONG for spacecraft water recovery practice; PARTIAL for multi-gen terrestrial closed systems.
**Source families:** NASA ECLSS; CDC emergency water (open-world baseline only); WHO dead-body water guidance.
**Diagrams planned:** Water-loop schematic; segregation poster; external-intake caution card.
**Research Appendix hooks:** Recovery-rate worksheets; contamination case studies.
**Uncertainty:** Unknown chemistry/radiation longevity of stores (**PARTIAL**).

