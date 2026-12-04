# Emergencies track B — biological and medical emergencies (research log, 2026-10-09)

*Jot notes only. Research log, not chapter text; no existing wiki file was edited. Scope (user's words): "what happens when things go wrong and how best to fix the problem and keep people safe / the problem contained", for biological and medical emergencies in a sealed habitat of ~50–150 people with no outside help, no evacuation and no telemedicine. Medicine and hazards are kept at decision and process level: no step-by-step surgery, no synthesis.*

## 0. Conventions

- Tags: [E] everyone, [T] trained responder, [S] specialist/medic — as in [how to read](../../../00-front-matter/how-to-read.md). Times: minutes / first hour / first day.
- Defaults: **MUST / SHOULD / MAY**, each with evidence ID and label **STRONG / PARTIAL / SPECULATIVE**; evidence gaps decided as **MISSION TIEBREAK** for survival plus health and wellbeing, taking the cautious end of ranges (P0-29, P0-29a).
- Sources: new family **EB2-** (§6). Every quote is verbatim from the PubMed abstract (EB2-59 from PMC full text) and was machine-checked: 217 quote fragments across the four part files, 0 mismatches (script `/workspace/ebsrc/verify.py` on the box; abstracts in `/workspace/ebsrc/abs/`).
- 'Existing' = already in the wiki and not repeated (each section lists what it builds on).

## 1. Files

| File | Covers |
|---|---|
| [Part 1](../emergencies-B-biomedical-2026-10-09-part1-infection.md) | B1 airborne outbreak (Wells–Riley, cohorting, isolation without a hospital, PPE supply and reuse, outbreak investigation; Diamond Princess, ships, Biosphere 2, 1918 remote influenza) · B2 water contamination · B3 foodborne outbreak |
| [Part 2](../emergencies-B-biomedical-2026-10-09-part2-mci-medical.md) | B4 mass casualty (START/SALT accuracy, surge, overtriage) · B5 no-doctor emergencies: background rates, airway, cardiac arrest/heart attack, bleeding, burns, fractures, anaphylaxis, sepsis, stroke, appendicitis, dental abscess |
| [Part 3](../emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md) | B6 poisoning (CO, cleaner gases, methanol, swallowed poisons) · B7 psychiatric emergencies (suicide, psychosis/agitation, mass panic) · B8 loss of the medic |
| [Part 4](../emergencies-B-biomedical-2026-10-09-part4-mould-pest.md) | B9 mould/allergen bloom · B10 pests in food stores |

Each emergency has the same 8 parts: what happens · immediate actions (minutes/hour/day, [E]/[T]/[S]) · containment · safety · fix/recovery/"over" criteria · prevention + Prep counterpart, drills, supplies · case studies · defaults table.

## 2. Hazard ranking

### 2.1 Rule used (MISSION TIEBREAK — method, SPECULATIVE)

- **Score = Likelihood × Severity × Speed × Reach, each 1–3, × 1.5 if the event can disable the medic team or life-support crews at the same time.**
  - Likelihood, over 10 years for 50–150 people: 3 = expected at least once; 2 = plausible; 1 = rare (<10 %).
  - Severity, worst realistic outcome for those affected: 3 = death or permanent disability likely without action; 2 = serious illness, recoverable; 1 = minor.
  - Speed (time to harm): 3 = minutes; 2 = hours; 1 = days or more.
  - Reach: 3 = whole habitat or a whole air/water loop; 2 = a group or zone; 1 = one person.
- **Ties:** higher severity first, then whichever is harder to contain.
- The scores are judgement anchored in the evidence cited; they rank attention and drill time, not exact risk.

### 2.2 Table

| Rank | Hazard | L | S | Sp | R | ×1.5 | Score | Key anchor |
|---|---|---|---|---|---|---|---|---|
| 1 | Airborne respiratory outbreak (B1) | 3 | 2 | 2 | 3 | yes | 54 | Attack rates 26.6–72 % (EB2-11, EB2-12, EB2-03); one loop reaches everyone |
| 2 | Water contamination (B2) | 3 | 2 | 3 | 3 | — | 54 | Walkerton, Milwaukee (EB2-20, EB2-21) |
| 3 | Foodborne outbreak (B3) | 3 | 2 | 3 | 3 | — | 54 | Norovirus 48 % of single-cause outbreaks (EB2-24) |
| 4 | CO / toxic gas in shared air (B6) | 1 | 3 | 3 | 3 | yes | 40.5 | 36 % asleep (EB2-62); 72 hurt by mixed cleaners (EB2-67) |
| 5 | Mass casualty event (B4) | 1 | 3 | 3 | 3 | yes | 40.5 | Overtriage ↔ deaths (EB2-31) |
| 6 | Severe bleeding (B5.3) | 3 | 3 | 3 | 1 | — | 27 | 90.9 % of survivable deaths (EB2-34); injuries 45 % of Antarctic cases (EB2-55) |
| 7 | Loss of the medic (B8) | 2 | 3 | 1 | 3 | yes | 27 | Rogozov (EB2-54); single doctor (EB2-57) |
| 8 | Sepsis (B5.7) | 3 | 3 | 2 | 1 | — | 18 | OR 1.04 per hour delay (EB2-45) |
| 9 | Cardiac arrest / heart attack (B5.2) | 2 | 3 | 3 | 1 | — | 18 | PAD trial (EB2-32); rises with age |
| 10 | Anaphylaxis (B5.6) | 2 | 3 | 3 | 1 | — | 18 | Arrest in 5–30 min (EB2-44) |
| 11 | Airway / choking (B5.1) | 2 | 3 | 3 | 1 | — | 18 | Bystander removal OR 6.0 (EB2-38) |
| 12 | Suicide (B7) | 2 | 3 | 3 | 1 | — | 18 | 5.2 % psychiatric incidence (EB2-75) |
| 13 | Methanol cluster (B6) | 1 | 3 | 2 | 3 | — | 18 | Mass outbreak (EB2-64) |
| 14 | Burns (B5.4) | 3 | 2 | 3 | 1 | — | 18 | Grafting OR 0.6 with cooling (EB2-40) |
| 15 | Mould/allergen bloom (B9) | 3 | 2 | 1 | 3 | — | 18 | +30–50 % respiratory outcomes (EB2-76) |
| 16 | Pests in food stores (B10) | 3 | 2 | 1 | 3 | — | 18 | 10.3 % loss unsealed (EB2-80) |
| 17 | Mass panic (B7) | 1 | 2 | 3 | 3 | — | 18 | Rare; solidarity usual (EB2-74) |
| 18 | Cleaner-gas mixing, minor (B6) | 2 | 1 | 3 | 3 | — | 18 | 200/216 resolve in 6 h (EB2-68) |
| 19 | Appendicitis (B5.9) | 2 | 3 | 2 | 1 | — | 12 | Lifetime risk 6.7–8.6 % (EB2-52) |
| 20 | Stroke (B5.8) | 2 | 3 | 2 | 1 | — | 12 | Organised care (EB2-46) |
| 21 | Open fracture (B5.5) | 2 | 2 | 3 | 1 | — | 12 | Antibiotics RR 0.41 (EB2-42) |
| 22 | Acute psychosis/agitation (B7) | 2 | 2 | 2 | 1 | — | 8 | Rapid tranquillisation evidence (EB2-72) |
| 23 | Dental abscess (B5.10) | 3 | 1 | 2 | 1 | — | 6 | 13 % of Antarctic cases (EB2-55); escalates if spreading |
| 24 | Closed fracture (B5.5) | 3 | 1 | 2 | 1 | — | 6 | Injuries most common (EB2-55) |

- Notes: the top three are 'one failure, everyone sick' events in shared air, water and food → drill priority. CO and MCI score lower on likelihood only; their speed and reach justify standing equipment (alarms, MCI cache). Single-person emergencies rank lower individually, but together they are the bulk of the workload (≈3.9 recorded conditions per person-year in Antarctic wintering, EB2-55, derived) → the 'train everyone' defaults matter more than any one row.
- Age shift (Prep 34): as the population ages, cardiac arrest and stroke move up (Likelihood 2 → 3 → score 27); re-score every 5 years (MISSION TIEBREAK).

