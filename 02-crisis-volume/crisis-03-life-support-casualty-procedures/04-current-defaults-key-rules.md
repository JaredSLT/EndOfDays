# Current defaults (Key rules)

*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*

Operative order (numbers already in this book; no fault tree):

1. The watch acts. Anyone present starts the no-equipment steps and tells the watch.
2. Carbon dioxide: 7-day mean ≤0.2 kPa, hard ceiling ≤0.33 kPa, act at ≥0.53 kPa. Do not use 0.5% CO₂ as a living or re-entry limit.
3. Oxygen: nominal at least 19.5 kPa, alarm at 18.6 kPa or below, do not enrich above about 21–22%, upper alarm 23%. If total pressure is not about 101 kPa, do not use percent.
4. Clocks use about 1.31 kg CO₂ and 1.08 kg O₂ per person-day. Do not use the mean rates and do not halve the times.
5. Do not open outside air unless inside air is the worse hazard and the intake is filtered and measured.
6. No-equipment path: rest, boil, sealed water, bucket, lime, dated drum.
7. Stored oxygen is the 90-day bridge. No live candle burn inside the habitat. No kiln inside the breathing volume; otherwise the chemical reserve is finite.
8. Every number here is for about 1 g. Partial and near-zero g are unquantified. Publish no partial-g setpoint.

- MUST fail-operational on catastrophic paths.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST track consumable bridge burn-down against ≥90-day / ≥1-year floors.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- SHOULD prefer dissimilar backup strings.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MAY drop to manual tiers under competence gates.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- **MUST**, on any sign of unsafe water, switch drinking to boiled or reserve water at once and follow the "unsafe drinking water" fault tree; never ration below 5.3 L/person/day accessible for drink + food (EB-27 — PARTIAL; LW-01) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-fix)).
  - ↳ *register:* [P0-31a](../../04-decisions/register.md#p0-31a) · *strength:* PARTIAL
- **MUST** follow the CO₂-rising and O₂-falling fault trees, and under power shedding keep CO₂ removal first, O₂ second and trace-contaminant control third (LA-22, LA-23 — PARTIAL; order **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-fix)).
  - ↳ *register:* [P0-31d](../../04-decisions/register.md#p0-31d) · [P0-31e](../../04-decisions/register.md#p0-31e) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST** switch to dry alkaline storage (lime or ash after every use, sealed dated drums, no crop use until the storage time is met) when the waste processor or its heat fails (LX-01 — STRONG; LX-11) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-waste.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-waste.md#src-lsxw-fix)).
  - ↳ *register:* [P0-31i](../../04-decisions/register.md#p0-31i) · *strength:* STRONG
- **MUST**, with the critical bus dead, check for any live source at the main bus, lock out before fault-finding, reset a feeder breaker once only after the fault is cleared, and start the manual tier while shedding loads (FT-1; LP-46 — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-7-3)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* PARTIAL
- **MUST NOT** attempt rescue from a waste tank, pit or digester without supplied air (LX-08 rescuer deaths — PARTIAL; LX-09 — STRONG) (**P0-31 2026-10-09**, [`research/life-support-water-air-waste-2026-10-09-waste.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-waste.md#src-lsxw-gas)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* STRONG; PARTIAL
- **MUST** hold ≥72 h of CO₂-removal and O₂ reserve (chemical absorbent + battery fan) for all occupants inside each refuge, in two physically separate places; this is part of the P0-31f ≥90-day reserve, not extra (C3-A1, C30-B2; EA-51 — PARTIAL; 72 h = MISSION TIEBREAK — SPECULATIVE) (**P0-32 2026-10-09**, [`research/emergencies-A-physical-2026-10-09-toxic-atmos.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-toxic-atmos.md#src-ea-atmos-timing)).
  - ↳ *register:* [P0-32d](../../04-decisions/register.md#p0-32d) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST** make gas connectors gas-specific (non-interchangeable fittings) so inert-gas lines never share a fitting type with breathing air (C3-A2; EA-39 — STRONG) (**P0-32 2026-10-09**, [`research/emergencies-A-physical-2026-10-09-toxic-atmos.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-toxic-atmos.md#src-ea-atmos-timing)).
  - ↳ *register:* [P0-32](../../04-decisions/register.md#p0-32) · *strength:* STRONG
- **MUST** contain mould remediation and dust-raising repairs (sheeting, HEPA, negative pressure) and move at-risk people away first (B9-2; EB2-79 — STRONG) (**P0-32 2026-10-09**, [`research/emergencies-B-biomedical-2026-10-09-part4-mould-pest.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part4-mould-pest.md#src-eb-b9-8)).
  - ↳ *register:* [P0-32](../../04-decisions/register.md#p0-32) · *strength:* STRONG
- **MUST** treat loss of the named heat sink as a life-support casualty: temperature and humidity climb inside a sealed occupied volume even when the surround is cool (EV-05 — STRONG). Do not wait for the 35 °C precedent figure, and do not replace the ≥72 h refuge stock (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-heat)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* STRONG
- **MUST** treat rising water with no burst internal pipe, where outside water can reach the volume, as inundation that can close the exit: prior inflow can look ordinary (EV-12 — STRONG for one mine; PARTIAL transfer) (**P0-33 2026-10-29**, [`research/envelope-regimes-2026-10-29.md`](../../06-project-log/research-log/envelope-regimes-2026-10-29.md#src-ev-water)).
  - ↳ *register:* [P0-33](../../04-decisions/register.md#p0-33) · *strength:* STRONG; PARTIAL

