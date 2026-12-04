# Research log — Emergencies track A: physical and environmental emergencies (2026-10-09)

| Field | Value |
|---|---|
| **Date** | 2026-10-09 (America/Toronto) |
| **Track** | Emergency analysis → A (fire, pressure/leak/breach, flood/water, toxic release, thermal, blackout, atmosphere, radon/contamination, structure) |
| **User ask** | "Provide exhaustive analysis for emergency situations. Ask, what happens when things go wrong and how best to fix the problem and keep people safe / the problem contained." |
| **Status** | Jot notes · research record · **merged into chapters 2026-10-09** (user decision [P0-32](../../../04-decisions/register.md#p0-32)); hazard table re-based in [`04-decisions/hazard-register.md`](../../../04-decisions/hazard-register.md) |
| **Files** | This file: index, reading key, headline findings, hazard-priority table, cross-cutting doctrine, placement, bibliography rows (EA-), quote check, gaps, notes for parent · [Breach / leak / structure (Crisis 30 priority)](../emergencies-A-physical-2026-10-09-breach.md) · [Fire](../emergencies-A-physical-2026-10-09-fire.md) · [Toxic release, atmosphere, radon](../emergencies-A-physical-2026-10-09-toxic-atmos.md) · [Water, thermal, blackout](../emergencies-A-physical-2026-10-09-water-thermal-power.md) |
| **Reuses existing IDs** | LA-01, LA-08, LA-13, LA-14, LA-16, LA-17, LA-18, LA-20, LA-24 · LP-10 · LW-01 · LG-09 (new quotes added) · LX-08, LX-09 · CE-07 / LG-03 |
| **New IDs** | EA-01 … EA-64 (below) |
| **Quote check** | Every double-quoted string in the four section files checked by script against cached source text in `/workspace/ea-src/` (outside the wiki). Result below |
| **Not duplicated** | Crisis 2 (galley oil fire, battery gas FT-3, breathing apparatus at bunks, O2-candle rules, dissimilar suppression, hotwash) · Crisis 3 fault trees (power FT-1..6, CO2-rising, O2-falling, unsafe water, waste hazards) · Crisis 29 load-shed · Crisis 30 C30-1..4 · Prep 7 §7.F / §7.G · Track C cross-hazard priority order and universal card · Track B CO medical treatment (EB2-62/63) |

## 0. Reading key

- Bindingness: **MUST / SHOULD / MAY** (how-to-read §1.2).
- Labels:
  - **STRONG**: repeated operational practice in closed/ICE systems, controlled test data, meta-analysis or plain physics.
  - **PARTIAL**: real analog that differs materially (single event, press reconstruction, building or industrial setting, review).
  - **SPECULATIVE**: inference, arithmetic on assumptions, no direct evidence.
  - **PRECEDENT**: law, code, agency limit (SMAC, AEGL, OSHA band) = "what was tried", not outcome evidence.
- **MISSION TIEBREAK** = evidence cannot decide → survival plus health and wellbeing, cautious end of the range (P0-29). Always SPECULATIVE. Candidates for `04-decisions/tiebreaks.md`.
- Depth tags: [E] everyone · [T] trained watch / responder · [S] specialist.
- Each emergency follows: what happens → first 60 s / 10 min / 1 h → containment → people safety → fix and re-entry → prevention, drill, equipment → cases → MUST/SHOULD/MAY.
- Two habitat cases kept apart: **Case P** = pressure-differential habitat (space, altitude, underwater); **Case G** = ground habitat near ambient pressure (bunker, dome, building).
- Hazardous topics: process level only.
- Units: metric first; imperial in ( ).
- `→` = inference drawn from the quote.

## 1. Headline findings (jot)

- **Time-to-hazard is computable, and it decides fight vs retreat.** A choked-flow formula reproduces the real 2018 ISS leak (2 mm hole, ~1,005 m³ → ~1 mmHg/h measured, 1.02 mmHg/h computed) (EA-20, EA-32) → STRONG. ISS crews compute reserve time (TRes) by hand and stop leak-hunting at ≤ 10 min (EA-06). Small volume + big hole = seconds; big volume + small hole = days.
- **Never close a door between people and their refuge** (EA-06); never route cables through hatchways (Mir Spektr: cables had to be cut with a kitchen knife, EA-28/29); vent valves must close faster than the time-to-hazard (Soyuz 11: air gone in < 1 min, manual valve took minutes, EA-30/31).
- **Find leaks by closing doors one by one, then ultrasound**: repeated ISS practice 2018, 2019–2021 (EA-20, EA-22, EA-23); patch temporary (tape, epoxy + gauze, foam), then crack-stop drill + sealant + patch + pressure check (EA-26, EA-27); repaired leaks recur (LG-09).
- **Ground habitats leak by pressure difference.** Biosphere 2 would have seen ~5,000 Pa swings in a rigid shell — more than it could take — and used expansion "lungs" to cut the differential by 2–3 orders of magnitude (EA-33, EA-34).
- **Fire kills by gas, fast.** Apollo 1 (EA-01), Losharik (EA-17), Saffire VI (CO and CO2 matter more than heat or pressure, EA-08); modern rooms flash over in 3.5–5 min (EA-07); closed doors keep rooms survivable (EA-12).
- **Fight only the incipient fire; then close the door and leave.** Losharik crew fought instead of evacuating and 14 died (EA-18). ISS: unpower → extinguish → zone powerdown as last resort; fans, gas feed and O2 generation stop automatically (EA-06).
- **Suppression agents kill in sealed rooms.** CO2 at design concentration is lethal; 72 deaths since 1975 (EA-03); Nerpa: Freon discharge killed 20 (EA-04). One 2.7 kg CO2 extinguisher gives ~15% CO2 in a 10 m³ room (arithmetic). Water mist is the default (EA-05, EA-06).
- **Generator / power rooms are where isolated stations burn** (Vostok 1982, Ferraz 2012; EA-15, EA-16), and the fire turns into a freeze and blackout emergency. At Vostok the man who de-energised the wiring died in the dark (EA-15) → independent emergency lighting.
- **Unexplained toxic alarm = worst gas** (EA-06); ISS 2015 false NH3 alarm handled exactly as drilled, at the cost of half the cooling for a day (EA-35..37).
- **Rescuers die**: ~10% of nitrogen-asphyxiation deaths were would-be rescuers (EA-39); no warning, collapse in one or two breaths.
- **CO is the overnight killer** where anything burns (EA-42); delayed brain effects 2–28 days later (EA-41).
- **Do not open a gassy battery room**: McMicken exploded when the door was opened ~3 h after runaway; the clean agent could not stop runaway (EA-43).
- **In a sealed refuge with no scrubbing, CO2 is the binding clock**, not O2: 10 m³/person reaches 1% CO2 in ~4 h, 3% in ~12 h (arithmetic on LW-01).
- **Heat**: humid uncompensable heat begins near wet-bulb 31 °C (88 °F) even in the young (EA-47); fast cooling (> 0.15 °C/min) gave 0 deaths in 521 heat-stroke cases (EA-48); the bed-bound and isolated die (EA-49).
- **Flood**: put distribution and fuel pumps above flood level (NYU, EA-54); never normalise unexplained water (EVA 23, EA-55); a burst 15 mm line can lose ~155 L/min (arithmetic).
- **Radon**: sealing a soil-contact habitat without blocking soil gas can raise radon ~67-fold vs a ventilated home (arithmetic); risk +16% per 100 Bq/m³, no threshold (EA-59).
- **Structure**: Sampoong gave hours of visible warning; management closed a floor but did not evacuate; 502 died (EA-62, EA-63).

