# Prep 11 — Thermal, humidity, noise, lighting, circadian design

| Field | Value |
|---|---|
| Volume | [Volume I — Prep (before cut-off only)](../_index.md) |
| Chapter | Prep 11 |
| Readiness (latest audit, §12 2026-10-09) | **READY** — evidence items 34 (STRONG 13 / PARTIAL 20 / SPECULATIVE 1; spec 3%); key rules: outcome 6, uncited 4 |
| Matching chapter(s) | [Crisis 16](../../02-crisis-volume/crisis-16-circadian-and-quiet-hours-enforcement-when.md) |

## Purpose

**Purpose.** Lock habitability setpoints and circadian enforcement before cut-off.

## Sections

- 11.1 Temperature / RH targets (crew vs crop) **[E/T]**
  - + Crew RH 30–60 % (P0-31k); heat pumps over resistance heat (Prep 6 §6.7 G-10) (P0-31)
- 11.2 ASHRAE 55 comfort banding **[T]**
- 11.3 Noise: NC-50 work; sleep ≤30 dB(A) **[E/T]**
- 11.4 Quiet Hours 23:00–07:00 **[E]**
- 11.5 Lighting and circadian enforcement (Earth 24 h) **[E/T]**
- 11.6 Gravity branch: exercise space as thermal/noise load **[T]**
- 11.7 Personal sleep space, bedding and sleep duration (incl. infant safe sleep) **[E/T]** (P0-30)
- Operate & fix — emergencies research (P0-32): Crisis 3 §3.W — Flooding, internal water leaks and electricity in w… · Crisis 3 §3.H — Overheat (cooling failure) — physiology and time li… · Crisis 29 §29.X — Total blackout: how it cascades through life support

## Current defaults (Key rules)

*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*

- Crew nominal 18–27 °C (64–81 °F) is a checklist pending the quoted table, not STRONG. *Basis 2026-10-09:* engineering/physiology standard (a-pending); underlying data to quote (phase5 §7). The older RH 25–75 % MUST is deleted.
  - ↳ *register:* none cited · *strength:* checklist pending the quoted table, not STRONG
  - ↻ *revised 2026-10-09 ([P0-31k](../../04-decisions/register.md#p0-31k)):* crew-area RH is the 30–60 % MUST below; NASA-STD-3001 kept as checklist only
- SHOULD set temperature by occupant comfort votes inside the NASA envelope; ASHRAE 55 bands (~20–23.5 °C winter / ~22.5–26 °C summer) = start point only — PMV right 34 % of the time (P0-23a; GO-44) (**gap-outcome ER 2026-10-09**, [`research/phase5-gap-outcomes.md`](../../06-project-log/research-log/phase5-gap-outcomes.md)).
  - ↳ *register:* [P0-23a](../../04-decisions/register.md#p0-23a) · *strength:* not labelled in outline
- MUST enforce Earth 24 h clock and circadian-aligned watchbills.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- SHOULD use bright/blue-enriched wake lighting and dim/warm pre-sleep lighting.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST define Quiet Hours 23:00–07:00 with emergency exceptions.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- SHOULD design work zones toward NC-50; protect sleep ≤30 dB(A); limit night events >45 dB(A).
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST protect an age-banded sleep opportunity (adults 7–9 h; teens 8–10 h; school-age 9–11 h) (DL-22 panel — PARTIAL; DL-09 meta-analysis — STRONG; P0-30) (**P0-30 2026-10-09**, [`research/daily-living-sections-2026-10-09.md`](../../06-project-log/research-log/daily-living-sections-2026-10-09.md#src-daily-living-sections-2026-10-09-l357)). The AASM 2016 consensus states 9–12 h for ages 6–12, so the protected window has to cover 9–12 h for that band. An 8-hour quiet period does not cover the teen band or the school-age band.
  - ↳ *register:* [P0-30](../../04-decisions/register.md#p0-30) · *strength:* STRONG; PARTIAL
- MUST give each person their own sleep place with bedding, light and noise blocking (DL-23, DL-27 — PARTIAL; P0-30) (**P0-30 2026-10-09**, [`research/daily-living-sections-2026-10-09.md`](../../06-project-log/research-log/daily-living-sections-2026-10-09.md#src-daily-living-sections-2026-10-09-l357)).
  - ↳ *register:* [P0-30](../../04-decisions/register.md#p0-30) · *strength:* PARTIAL
- MUST put infants to sleep on their back, firm flat separate surface, room sharing without bed sharing (DL-25 — STRONG; DL-28, DL-26; P0-30) (**P0-30 2026-10-09**, [`research/daily-living-sections-2026-10-09.md`](../../06-project-log/research-log/daily-living-sections-2026-10-09.md#src-daily-living-sections-2026-10-09-l357)).
  - ↳ *register:* [P0-30](../../04-decisions/register.md#p0-30) · *strength:* STRONG
- **MUST** keep crew areas at 30–60 % RH, the cautious end inside the 25–75 % band: mould at the high end (TH-21 — STRONG), dry air at the low end (LW-01 — PARTIAL; band **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-humidity)).
  - ↳ *register:* [P0-31k](../../04-decisions/register.md#p0-31k) · *strength:* MISSION TIEBREAK; STRONG; PARTIAL; SPECULATIVE
- **MUST NOT** treat a temperature or humidity setpoint as met while the heat sink is unnamed or unproved: sealed occupied volumes in cool mine air still gained several degrees and high humidity over 96 h (EV-05 — STRONG) (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-heat)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* STRONG

## Outline notes

**Analog strength:** the NASA temperature band is a checklist pending the quoted table, not STRONG. Circadian and night-noise analogs stay as filed (USN/NPS; WHO night noise PARTIAL–STRONG). Crew RH MUST is 30–60 %.
**Source families:** NASA-STD-3001 Vol 2; ASHRAE 55; WHO Night Noise Guidelines; USNI Sub Force lighting; NPS Crew Endurance Handbook; PMC11543615.
**Diagrams planned:** Temp/RH zone map; Quiet Hours poster; lighting schedule day wheel (metric/imperial); NC-50 vs sleep targets.
**Research Appendix hooks:** Acoustics tech briefs; lighting intervention studies.
**Uncertainty:** Machinery continuous noise may force engineering fixes, not only rules (**PARTIAL**).

