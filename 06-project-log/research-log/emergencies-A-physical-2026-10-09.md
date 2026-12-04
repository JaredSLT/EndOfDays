# Research log — Emergencies track A: physical and environmental emergencies (2026-10-09)

| Field | Value |
|---|---|
| **Date** | 2026-10-09 (America/Toronto) |
| **Track** | Emergency analysis → A (fire, pressure/leak/breach, flood/water, toxic release, thermal, blackout, atmosphere, radon/contamination, structure) |
| **User ask** | "Provide exhaustive analysis for emergency situations. Ask, what happens when things go wrong and how best to fix the problem and keep people safe / the problem contained." |
| **Status** | Jot notes · research record · **merged into chapters 2026-10-09** (user decision [P0-32](../../04-decisions/register.md#p0-32)); hazard table re-based in [`04-decisions/hazard-register.md`](../../04-decisions/hazard-register.md) |
| **Files** | This file: index, reading key, headline findings, hazard-priority table, cross-cutting doctrine, placement, bibliography rows (EA-), quote check, gaps, notes for parent · [Breach / leak / structure (Crisis 30 priority)](emergencies-A-physical-2026-10-09-breach.md) · [Fire](emergencies-A-physical-2026-10-09-fire.md) · [Toxic release, atmosphere, radon](emergencies-A-physical-2026-10-09-toxic-atmos.md) · [Water, thermal, blackout](emergencies-A-physical-2026-10-09-water-thermal-power.md) |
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

# 2. Hazard-priority table (MISSION TIEBREAK on scores; SPECULATIVE)

**Rule.** Score = **L × C × T**, each scored 1–5.
- **L** (likelihood over 10 years, 50–150 people): 5 = yearly or more · 4 = expected once in 10 years · 3 = plausible · 2 = unlikely · 1 = rare.
- **C** (worst credible consequence): 5 = several deaths or loss of the habitat · 4 = one death or loss of a life-support system · 3 = serious injury or major outage · 2 = minor injury or short outage · 1 = nuisance.
- **T** (time from first sign to harm): 5 = < 10 min · 4 = 10–60 min · 3 = 1–24 h · 2 = days · 1 = weeks+.
- **Tier 1** (score ≥ 50 **or** T = 5): first actions memorised by every [E]; equipment at point of use; all-hands drill quarterly.
- **Tier 2** (25–49): [T] team drill every 6 months; [E] know the alarm and muster.
- **Tier 3** (< 25): annual tabletop.
- Chronic, invisible hazards (radon, slow O2 decline, slow leak) are handled by **monitoring and trend review**, not drills.
- Re-score yearly and after any incident (Crisis 22). Track B uses a different 1–3 scale (L × S × Speed × Reach); the parent should pick one method for the book.

| Hazard | L | C | T | Score | Tier | Basis | File |
|---|---|---|---|---|---|---|---|
| Fire / smoke (any zone) | 5 | 5 | 5 | 125 | 1 | EA-13, EA-07, EA-01, EA-17 | fire |
| Battery runaway / off-gas (H2, CO, HF) | 3 | 5 | 5 | 75 | 1 | EA-43, LP-10 | fire, toxic |
| H2S / waste gas in tanks, pits | 3 | 5 | 5 | 75 | 1 | EA-39 (confined space), Crisis 3 waste tree | toxic |
| CO (combustion, smoulder) | 4 | 5 | 3 | 60 | 1 | EA-42, EA-41 | toxic |
| Rapid depressurisation (Case P only) | 2 | 5 | 5 | 50 | 1 | EA-30, EA-31, EA-06 | breach |
| Inert-gas / CO2 asphyxiation (purge, wrong gas, dry ice, agent) | 2 | 5 | 5 | 50 | 1 | EA-39, EA-03 | toxic |
| Slow leak, outside air toxic (Case G) | 2 | 5 | 4 | 40 | 2 | EA-33, arithmetic | breach |
| Internal flood / burst line | 4 | 3 | 3 | 36 | 2 | EA-54, arithmetic | water |
| NH3 / refrigerant release | 2 | 4 | 4 | 32 | 2 | EA-06, EA-38, EA-04 | toxic |
| Chemical mixing / spill | 4 | 2 | 4 | 32 | 2 | EA-45, EA-46 | toxic |
| CO2 build-up from scrubber failure | 4 | 4 | 2 | 32 | 2 | LA-24, arithmetic, EA-51 | toxic |
| Total blackout | 5 | 3 | 2 | 30 | 2 | LA-24, EA-15, EA-54 | water-thermal-power |
| Suppression discharge into occupied space | 1 | 5 | 5 | 25 | 1 (T = 5) | EA-03, EA-04 | fire |
| Overheat / cooling loss | 3 | 4 | 2 | 24 | 3 | EA-47, EA-49, EA-37 | water-thermal-power |
| O2 enrichment (> 23.5%) | 2 | 4 | 3 | 24 | 3 | EA-01, LA-16/18 | toxic |
| Freeze / heating loss | 2 | 4 | 2 | 16 | 3 | EA-15, EA-52 | water-thermal-power |
| Outside contamination ingress (smoke, ash, fallout) | 2 | 4 | 2 | 16 | 3 | Crisis 2 §2.3 (existing) | breach, toxic |
| Structural collapse / distress | 1 | 5 | 3 | 15 | 3 + any-person evacuation rule | EA-62, EA-63 | breach |
| Slow O2 decline | 3 | 4 | 1 | 12 | monitor | CE-07 | toxic |
| Radon (soil-contact habitats) | 3 | 4 | 1 | 12 | monitor | EA-59, EA-60, arithmetic | toxic |
| Slow leak, outside benign (Case P small hole / Case G) | 5 | 2 | 1 | 10 | monitor | EA-20, EA-22, LW-01 | breach |

- Reading: fire tops the list on every axis; the three gas hazards that need no flame (battery gas, waste gas, CO) come next; fast depressurisation is tier 1 only where a pressure difference exists. This agrees with Track C's "breath tier ordered by reserve time" — SPECULATIVE (scoring) / PARTIAL (inputs).

## 3. Cross-cutting doctrine (applies to every card in this track)

- **Warn → Gather → Count → Work** (EA-06) — STRONG. Shout the hazard and place; muster on the safe side of a closed door; head-count (Crisis 4); then the [T] response.
- **Compute the clock before you fight** (TRes for leaks; CO2 hours for scrubber loss; flashover minutes for fire) — STRONG (EA-06 + physics).
- **Isolate first** (doors, valves, power, fans) — STRONG (EA-06 fire, toxic, leak responses all start with isolation).
- **Never close a door between people and their refuge; refuges equipped and tested** (EA-06) — STRONG.
- **No unprotected rescue** (EA-39, LX-08) — STRONG.
- **Measure before you unmask or re-enter** (EA-35, EA-06) — STRONG.
- **The response causes the next casualty**: isolating Spektr cut power (EA-29); isolating an NH3 loop halved cooling (EA-37); de-energising at Vostok left a man in the dark (EA-15); protective trips cut fuel at NYU (EA-54) → every card lists what its isolation step will break — PARTIAL.
- **Never normalise an anomaly** (EVA 23, EA-55; Sampoong, EA-62; Miami "Complacency had set in", EA-14) — PARTIAL.
- **Memorise first actions; drill again and again** (EA-06; EA-37 "the importance of training for emergencies over and over again") — STRONG.

## 4. Proposed placement

| Item (anchor) | Target chapter / section | Action |
|---|---|---|
| `src-ea-breach-what` | Crisis 30 §30.A (new) | Add; replaces SPECULATIVE time-to-hazard lines |
| `src-ea-breach-actions` | Crisis 30 §30.1 | Add action cards + C30-A1..A10; C30-1 (move out and close) now evidenced by EA-06 |
| `src-ea-breach-contain` | Crisis 30 §30.B (new); Crisis 4 cross-ref | Add refuge checklist + C30-B1..B4 |
| `src-ea-breach-fix` | Crisis 30 §30.2–30.4 | Add; C30-2 (find and patch), C30-3 (log leak rate), C30-4 (inspect siblings) now evidenced (EA-20/22/23/26/27, LG-09) |
| `src-ea-breach-structure` | Crisis 30 §30.D (new); Prep 4; Prep 33 | Add |
| `src-ea-breach-prep` | Prep 7 §7.G (defaults 2–3 now evidenced); Prep 4; Prep 33; Crisis 22 (drills) | Add |
| `src-ea-fire-what` | Crisis 2 §2.F1 (new) | Add |
| `src-ea-fire-actions` | Crisis 2 §2.F2 (new); Crisis 25 tear-out card | Add |
| `src-ea-fire-agents` | Crisis 2 §2.F3; Prep 7 §7.F | Add; links existing "dissimilar suppression" |
| `src-ea-fire-detect` | Prep 7 §7.F; Prep 4; Prep 6 (battery/generator rooms) | Add |
| `src-ea-fire-cleanup` | Crisis 2 §2.F4; Crisis 3 | Add |
| `src-ea-fire-cases` | Crisis 2 case box; Crisis 22 | Add |
| `src-ea-toxic-generic` | Crisis 2 §2.T1 (new); Crisis 25 card | Add |
| `src-ea-toxic-nh3` | Crisis 2 §2.T2; Prep 7 / Prep 11 (cooling loops) | Add |
| `src-ea-toxic-gases` | Crisis 2 §2.T3; Prep 6 (battery rooms); Prep 7 (sensors) | Add |
| `src-ea-toxic-chem` | Crisis 2 §2.T4; Crisis 5 (decon); Prep 35 (cleaning chemicals) | Add |
| `src-ea-atmos-timing` | Crisis 3 §3.A (new, beside CO2/O2 trees); Prep 7 | Add |
| `src-ea-radon` | Prep 4 (site/structure); Crisis 3 §3.R; Prep 7 sensors | Add |
| `src-ea-toxic-cases` | Crisis 2 case box; Crisis 22 | Add |
| `src-ea-flood` | Crisis 3 §3.W (new); Crisis 29; Prep 8; Prep 4; Prep 11 | Add |
| `src-ea-heat` | Crisis 3 §3.H; Crisis 5 (heat stroke); Crisis 12 (welfare checks); Prep 11 | Add |
| `src-ea-cold` | Crisis 3 §3.C; Crisis 5; Prep 11 | Add |
| `src-ea-blackout` | Crisis 29 §29.X (new); Crisis 3; Prep 6 | Add |
| `src-ea-wtp-cases` | Crisis 22; case boxes | Add |
| Hazard-priority table (§2) | Prep 2 (threat classes) + Crisis 22 (drill cadence) | Add; reconcile with Track B/C scales |
| Cross-cutting doctrine (§3) | Crisis 0 margin / Crisis 25 universal card (merge with Track C §4) | Merge |
| Tiebreaks (C30-B2, C30-C5/C6, C30-D4, C2-F10, C2-T15, C3-A1, C3-A3, C3-H1, C3-C2, C29-X2, P4-R3, drill frequencies) | `04-decisions/tiebreaks.md` | Parent to log |

# 5. Proposed bibliography rows (EA-)

| ID | Source | URL | Status | Strength | Notes |
|---|---|---|---|---|---|
| <a id="ea-01"></a>EA-01 | Apollo 204 Review Board 1967, "Report of Apollo 204 Review Board" (NASA) | https://www.nasa.gov/missions/apollo/apollo-1/report-of-the-apollo-204-review-board/ | 200 | PARTIAL | Cause of death, consciousness times, hatch, glycol residue, combustibles; same source as Track C EC-14 → merge IDs |
| <a id="ea-02"></a>EA-02 | NASA OSMA, "Apollo 1" (Accident case study page) | https://sma.nasa.gov/sma-disciplines/accllp/apollo-1 | 200 | PARTIAL | "Their burns were likely survivable." |
| <a id="ea-03"></a>EA-03 | US EPA 2000, "Carbon Dioxide as a Fire Suppressant: Examining the Risks", EPA430-R-00-002 | https://www.epa.gov/sites/default/files/2015-06/documents/co2report.pdf | 200 | STRONG | Effects by concentration; 72 deaths since 1975 |
| <a id="ea-04"></a>EA-04 | NBC News / AP 2008-11-08, Nerpa submarine accident (20 dead) | https://www.nbcnews.com/id/wbna27609821 | 200 | PARTIAL | Reuters 401 and CBS 406 to curl |
| <a id="ea-05"></a>EA-05 | Graf J (NASA JSC) 2011, "Developing Standards to Qualify a Fine Water Mist Fire Extinguisher for Human Spaceflight", NTRS 20110012896 (abstract) | https://ntrs.nasa.gov/citations/20110012896 | 200 | PARTIAL | PBA ≤ 15 min; respirator 90 min; water mist |
| <a id="ea-06"></a>EA-06 | Tobias B, McMillan C 2020, "Evolution of Hardware and Philosophy of Emergency Response Actions on the International Space Station and Future Spacecrafts", SpaceOps-2020 (NTRS 20200011599) | https://ntrs.nasa.gov/api/citations/20200011599/downloads/20200011599.pdf | 200 | STRONG | Core doctrine source. Likely same as Track C EC-24 → merge. 2023 SpaceOps version also cached (https://publications.spaceops.org/2023/download_by_id.php?id=0187, 200) |
| <a id="ea-07"></a>EA-07 | Kerber S 2012, "Analysis of Changing Residential Fire Dynamics and Its Implications on Firefighter Operational Timeframes", *Fire Technology* 48:865–891, DOI 10.1007/s10694-011-0249-2 | https://fsri.org/sites/default/files/2021-07/Analysis_of_Changing_Residential_Fire_Dynamics_and_Its_Implications_on_Firefighter_Operational_Timeframes.pdf | 200 | STRONG | Flashover modern 3:30–4:45 vs legacy 29:30–34:15 |
| <a id="ea-08"></a>EA-08 | Urban DL, Ruff GA, Ferkul P et al. 2024, "Preliminary Results from the Saffire VI Experiment", ICES-2024-365 (NTRS 20240002981) | https://ntrs.nasa.gov/api/citations/20240002981/downloads/Saffire-ICES-2024-ICES-365-accepted%20final.pdf | 200 | PARTIAL | CO/CO2 > heat/pressure; CO SMAC 425/100 ppm (precedent) |
| <a id="ea-09"></a>EA-09 | Alptekin GÖ, Hagen AJ, Jonska-Muteba E et al. 2018, "Testing a Next-Generation Smoke-Eater for Post-Fire Cabin Atmosphere Cleanup", ICES-2018-237 | https://ttu-ir.tdl.org/server/api/core/bitstreams/0e7500e1-b2a0-42ac-8c7d-d80f8aac1664/content | 200 | PARTIAL | Lab prototype |
| <a id="ea-10"></a>EA-10 | McGree T (NFPA) 2024, "Smoke Alarms in U.S. Home Fires" | https://www.nfpa.org/education-and-research/research/nfpa-research/fire-statistical-reports/smoke-alarms-in-us-home-fires | 200 via WebFetch; curl got script shell | STRONG | Extract saved with provenance header |
| <a id="ea-11"></a>EA-11 | Ahrens M (NFPA) 2021, "U.S. Experience with Sprinklers" | https://plumis.co.uk/sites/default/files/2022-10/US%20Experience%20with%20Sprinklers.pdf (mirror of NFPA PDF) | 200 | STRONG | NFPA page script-only to curl; WebFetch timed out |
| <a id="ea-12"></a>EA-12 | UL FSRI, "Close Before You Doze" (program update + Close Your Door technical panel) | https://fsri.org/program-update/close-you-doze-series-after ; https://technicalpanels.fsri.org/research-projects/close-your-door.html | 200 / 200 | STRONG | Same programme as Track C EC-37/EC-38 → merge |
| <a id="ea-13"></a>EA-13 | US Navy 2021, "Major Fires Review" (released 19 Oct 2021) | https://www.secnav.navy.mil/foia/readingroom/HotTopics/BHR%20and%20MFR%20Investigations/For%20Release%20Major%20Fires%20Review%20(19%20Oct%2021).pdf | 200 | STRONG | 15 events; stowage 60%; off-hours 11/15 |
| <a id="ea-14"></a>EA-14 | Portland Press Herald 2014-11-13, "Navy cites complacency in fire that crippled nuclear submarine at Maine shipyard" (USS Miami) | https://www.pressherald.com/2014/11/13/navy-cites-complacency-in-fire-that-crippled-nuclear-submarine-at-maine-shipyard/ | 200 | PARTIAL | NAVSEA report PDF 403 to curl |
| <a id="ea-15"></a>EA-15 | Peskov VM (reprinted by Russian Geographical Society 2020-01-30), "Как полярники зимовали на станции Восток после пожара в 1982 году" | https://rgo.ru/activity/redaction/articles/kak-polyarniki-zimovali-na-stantsii-vostok-posle-pozhara-v-1982-godu/ | 200 | PARTIAL | Russian; translations ours; diary quotes |
| <a id="ea-16"></a>EA-16 | BBC News February 2012, Brazil Antarctic base (Comandante Ferraz) fire | https://www.bbc.com/news/world-latin-america-17168526 | 200 | PARTIAL | CBC copy https://www.cbc.ca/news/world/antarctic-research-station-fire-kills-2-1.1132665 (200) |
| <a id="ea-17"></a>EA-17 | BBC News 2019-07-04, Losharik submarine fire | https://www.bbc.co.uk/news/world-europe-48865332 | 200 | PARTIAL | |
| <a id="ea-18"></a>EA-18 | Radio Canada International / Eye on the Arctic 2019-07-25 (citing Kommersant), Losharik | https://www.rcinet.ca/eye-on-the-arctic/2019/07/25/russia-secret-submarine-fire-losharik-sailors-killed-arctic/ | 200 | PARTIAL | Press reconstruction of classified event |
| <a id="ea-19"></a>EA-19 | NASA 2018-08-30, "International Space Station Status" (2) | https://www.nasa.gov/blogs/spacestation/2018/08/30/international-space-station-status-2/ | 200 | PARTIAL | 2 mm hole; Kapton tape |
| <a id="ea-20"></a>EA-20 | NASA ISS Daily Summary Report 8/30/2018 | https://www.nasa.gov/blogs/stationreport/2018/08/30/iss-daily-summary-report-8-30-2018/ | 200 | STRONG (with EA-22..24) | 1 mmHg/h; hatch isolation; ULD |
| <a id="ea-21"></a>EA-21 | NASA 2018-08-30, "International Space Station Status" (3) | https://www.nasa.gov/blogs/spacestation/2018/08/30/international-space-station-status-3/ | 200 | PARTIAL | Epoxy on gauze; partial repress |
| <a id="ea-22"></a>EA-22 | NASA 2020-08-20, "Crew Spending Weekend in Station's Russian Segment" | https://www.nasa.gov/blogs/spacestation/2020/08/20/crew-spending-weekend-in-stations-russian-segment/ | 200 | STRONG (repeat) | Hatch-closure leak test |
| <a id="ea-23"></a>EA-23 | NASA 2020-09-29, "Crew Continues Troubleshooting as Tests Isolate Small Leak" | https://www.nasa.gov/blogs/spacestation/2020/09/29/crew-continues-troubleshooting-as-tests-isolate-small-leak/ | 200 | STRONG (repeat) | Temperature artefact |
| <a id="ea-24"></a>EA-24 | NASA ISS Daily Summary Report 9/29/2020 | https://blogs.nasa.gov/stationreport/2020/09/29/iss-daily-summary-report-9-29-2020/ | 200 | PARTIAL | |
| <a id="ea-25"></a>EA-25 | TASS 2020-10-15 (tea bag; foam + tape) | https://tass.com/science/1212623 | 200 | PARTIAL | |
| <a id="ea-26"></a>EA-26 | CNET 2021, "Cosmonauts drill into ISS to repair air leak cracks" (quoting Roscosmos) | https://www.cnet.com/science/cosmonauts-drill-into-iss-to-repair-air-leak-cracks/ | 200 | PARTIAL | Crack-stop 3 mm drill |
| <a id="ea-27"></a>EA-27 | NASA 2021-03-10, "Spacesuit Checks During Space Research and Russian Maintenance" | https://www.nasa.gov/blogs/spacestation/2021/03/10/spacesuit-checks-during-space-research-and-russian-maintenance/ | 200 | PARTIAL | Second paste layer; pressure checks |
| <a id="ea-28"></a>EA-28 | PBS NOVA, "Terror in Space" transcript (Mir 1997) | https://www.pbs.org/wgbh/nova/transcripts/2513mir.html | 200 | PARTIAL | Foale first-hand |
| <a id="ea-29"></a>EA-29 | PBS NOVA, "Mir: Spektr" page | https://www.pbs.org/wgbh/nova/mir/spektr.html | 200 | PARTIAL | |
| <a id="ea-30"></a>EA-30 | NASA History 2021-06-30, "50 Years Ago: Remembering the Crew of Soyuz 11" | https://www.nasa.gov/history/50-years-ago-remembering-the-crew-of-soyuz-11/ | 200 | PARTIAL | |
| <a id="ea-31"></a>EA-31 | NASA OCHMO, "Decompression Mishaps — Launch, Entry & Abort (LEA) Suits", OCHMO-TB-038 Rev B (NASA-STD-3001 technical brief) | https://www.nasa.gov/wp-content/uploads/2023/12/ochmo-tb-038-decompression-mishaps.pdf | 200 | PARTIAL | Vent valve fail-safe lesson |
| <a id="ea-32"></a>EA-32 | NASA, "Space Station Facts and Figures" | https://www.nasa.gov/international-space-station/space-station-facts-and-figures/ | 200 | PARTIAL | 1,005 m³ |
| <a id="ea-33"></a>EA-33 | Dempster WF 1999, "Biosphere 2 engineering design", *Ecological Engineering* 13:31–42 | https://ecotechnics.edu/wp-content/uploads/2011/08/Ecol-Eng-1999-Bio-2-Engineering-Design-Dempster.pdf | 200 | PARTIAL | Lungs, leak rate, liner |
| <a id="ea-34"></a>EA-34 | Dempster WF 1994, "Methods for measurement and control of leakage in CELSS and their application and performance in the Biosphere 2 facility", *Adv Space Res* 14(11):331-5, DOI 10.1016/0273-1177(94)90318-2, PMID 11540202 | https://pubmed.ncbi.nlm.nih.gov/11540202/ | eutils | PARTIAL | ADS 2008 Bio2 record 405 |
| <a id="ea-35"></a>EA-35 | NASA 2015-01-14, "Station Managers Allow Crew Back in U.S. Segment" | https://www.nasa.gov/blogs/spacestation/2015/01/14/station-managers-allow-crew-back-in-u-s-segment/ | 200 | PARTIAL | Single event; response matched EA-06 doctrine |
| <a id="ea-36"></a>EA-36 | NASA ISS Daily Summary Report 01/14/15 | https://www.nasa.gov/blogs/stationreport/2015/01/14/iss-daily-summary-report-01-14-15/ | 200 | PARTIAL | MDM erroneous indication |
| <a id="ea-37"></a>EA-37 | ESA Outpost 42 blog 2015-01-15, "Yesterday's motto: don't panic" | https://outpost42.esa.int/blog/yesterdays-motto-dont-panic/index.html | 200 | PARTIAL | Loop B; training |
| <a id="ea-38"></a>EA-38 | US EPA, "Ammonia Results — AEGL Program" | https://www.epa.gov/aegl/ammonia-results-aegl-program | 200 | PRECEDENT | Values table |
| <a id="ea-39"></a>EA-39 | US Chemical Safety Board 2003, "Hazards of Nitrogen Asphyxiation", Safety Bulletin No. 2003-10-B (June 2003) | https://www.csb.gov/assets/1/6/nitrogen_asphyxiation_safety_bulletin_%286-11-03%29.pdf | 200 | STRONG | 85 incidents; rescuers |
| <a id="ea-40"></a>EA-40 | Permentier K, Vercammen S, Soetaert S, Schellemans C 2017, "Carbon dioxide poisoning: a literature review of an often forgotten cause of intoxication in the emergency department", *Int J Emerg Med* 10:14, DOI 10.1186/s12245-017-0142-y, PMID 28378268 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5380556/ | 200 | PARTIAL | |
# 5. Proposed bibliography rows (EA-) (2)

| ID | Source | URL | Status | Strength | Notes |
|---|---|---|---|---|---|
| <a id="ea-41"></a>EA-41 | Raub JA, Mathieu-Nolf M, Hampson NB, Thom SR 2000, "Carbon monoxide poisoning — a public health perspective", *Toxicology* 145(1):1-14, DOI 10.1016/s0300-483x(99)00217-6, PMID 10771127 | https://pubmed.ncbi.nlm.nih.gov/10771127/ | eutils | STRONG | |
| <a id="ea-42"></a>EA-42 | CDC 2005, "Carbon Monoxide Poisoning from Hurricane-Associated Use of Portable Generators — Florida, 2004", *MMWR* 54(28):697-700 | https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5428a2.htm | 403 to curl; 200 via WebFetch | STRONG | Extract with provenance header |
| <a id="ea-43"></a>EA-43 | DNV GL (Hill D) 2020, "McMicken Battery Energy Storage System Event Technical Analysis and Recommendations", Doc 10209302-HOU-R-01, for Arizona Public Service | https://www.aps.com/-/media/APS/APSCOM-PDFs/About/Our-Company/Newsroom/McMickenFinalTechnicalReport.pdf | 200 | PARTIAL | |
| <a id="ea-44"></a>EA-44 | NASA 1997, "Safety Standard for Hydrogen and Hydrogen Systems", NSS 1740.16 (NTRS 19970033338) | https://ntrs.nasa.gov/api/citations/19970033338/downloads/19970033338.pdf | 200 | STRONG | Flammability 4.1–74.8%; 0.017 mJ |
| <a id="ea-45"></a>EA-45 | Mrvos R, Dean BS, Krenzelok EP 1993, "Home exposures to chlorine/chloramine gas: review of 216 cases", *South Med J* 86(6):654-7, PMID 8506487 | https://pubmed.ncbi.nlm.nih.gov/8506487/ | eutils | PARTIAL | **Same as Track B EB2-68 → use EB2-68** |
| <a id="ea-46"></a>EA-46 | Chilcott RP, Larner J, Durrant A et al. 2019, "Evaluation of US Federal Guidelines (PRISM) for Mass Decontamination of Casualties During the Initial Operational Response to a Chemical Incident", *Ann Emerg Med* 73(6):671-684 | https://uhra.herts.ac.uk/id/eprint/7342/1/Evaluation_of_US_Federal_Guidelines.pdf | 200 | STRONG | |
| <a id="ea-47"></a>EA-47 | Vecellio DJ, Wolf ST, Cottle RM, Kenney WL 2022, "Evaluating the 35°C wet-bulb temperature adaptability threshold for young, healthy subjects (PSU HEAT Project)", *J Appl Physiol* 132(2):340-345, DOI 10.1152/japplphysiol.00738.2021, PMID 34913738 | https://pubmed.ncbi.nlm.nih.gov/34913738/ | eutils (full PDF https://ermsta.com/r/Vecellio_2022.pdf 200) | STRONG | Young adults only |
| <a id="ea-48"></a>EA-48 | Filep EM, Murata Y, Endres BD, Kim G, Stearns RL, Casa DJ 2020, "Exertional Heat Stroke, Modality Cooling Rate, and Survival Outcomes: A Systematic Review", *Medicina* 56(11):589, DOI 10.3390/medicina56110589, PMID 33167534 | https://pubmed.ncbi.nlm.nih.gov/33167534/ | eutils | STRONG | |
| <a id="ea-49"></a>EA-49 | Semenza JC, Rubin CH, Falter KH et al. 1996, "Heat-related deaths during the July 1995 heat wave in Chicago", *N Engl J Med* 335(2):84-90, DOI 10.1056/NEJM199607113350203, PMID 8649494 | https://pubmed.ncbi.nlm.nih.gov/8649494/ | eutils | STRONG | |
| <a id="ea-50"></a>EA-50 | Brown DJ, Brugger H, Boyd J, Paal P 2012, "Accidental hypothermia", *N Engl J Med* 367(20):1930-8, DOI 10.1056/NEJMra1114208, PMID 23150960 | https://umem.org/files/uploads/1402111256_nejm_hypothermia2012.pdf | 200 | STRONG | emcrit copy no response |
| <a id="ea-51"></a>EA-51 | Apollo 13 Review Board 1970, "Report of Apollo 13 Review Board" (NSSDC text) | https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_13_review_board.txt | 200 | PARTIAL | LiOH 100 h; adapter. Likely same as Track C EC-12 / existing LA-27 → merge |
| <a id="ea-52"></a>EA-52 | NASA, "Apollo 13 Mission Details" | https://www.nasa.gov/missions/apollo/apollo-13-mission-details/ | 200 | PARTIAL | 38 °F |
| <a id="ea-53"></a>EA-53 | NASA OSMA, "Apollo 13" (case study page) | https://sma.nasa.gov/sma-disciplines/accllp/apollo-13 | 200 | PARTIAL | Condensation / power-up |
| <a id="ea-54"></a>EA-54 | Fink S 2012-11-01, "NYU Hospital's Backup System Undone by Key Part in Flooded Basement", ProPublica | https://www.propublica.org/article/nyus-backup-system-undone-by-key-part-in-flooded-basement | 200 | PARTIAL | |
| <a id="ea-55"></a>EA-55 | NASA Mishap Investigation Board 2013-12-20, "International Space Station (ISS) EVA Suit Water Intrusion — High Visibility Close Call", IRIS S-2013-199-00005 | https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf | 200 | PARTIAL | Also "ISS EVA 23 Lessons Learned" https://ntrs.nasa.gov/citations/20230002544 (200) |
| <a id="ea-56"></a>EA-56 | Izraeli S, Avgar D, Glikson M et al. 1988, "Determination of the time of useful consciousness (TUC) in repeated exposures to simulated altitude of 25,000 ft (7,620 m)", *Aviat Space Environ Med* 59(11):1103-5, PMID 3202796 | https://pubmed.ncbi.nlm.nih.gov/3202796/ | eutils | PARTIAL | n = 17 |
| <a id="ea-57"></a>EA-57 | Busby DE, Higgins EA, Funkhouser GE 1976, "Effect of physical activity of airline flight attendants on their time of useful consciousness in a rapid decompression", *Aviat Space Environ Med* 47(2):117-20, PMID 1252200 | https://pubmed.ncbi.nlm.nih.gov/1252200/ | eutils | PARTIAL | n = 20 |
| <a id="ea-58"></a>EA-58 | Erzurum SC, Danel C, Gillissen A et al. 1993, "In vivo antioxidant gene expression in human airway epithelium of normal individuals exposed to 100% O2", *J Appl Physiol* 75(3):1256-62, PMID 8226538 | https://pubmed.ncbi.nlm.nih.gov/8226538/ | eutils | PARTIAL | n = 33 |
| <a id="ea-59"></a>EA-59 | Darby S, Hill D, Auvinen A et al. 2005, "Radon in homes and risk of lung cancer: collaborative analysis of individual data from 13 European case-control studies", *BMJ* 330(7485):223, DOI 10.1136/bmj.38308.477650.63, PMID 15613366 | https://pubmed.ncbi.nlm.nih.gov/15613366/ | eutils (BMJ PDF 403) | STRONG | |
| <a id="ea-60"></a>EA-60 | WHO, "Radon and health" fact sheet | https://www.who.int/news-room/fact-sheets/detail/radon-and-health/ | 200 | STRONG | WHO handbook on NCBI Bookshelf blocked |
| <a id="ea-61"></a>EA-61 | US EPA, "Radionuclide Basics: Radon" | https://www.epa.gov/radiation/radionuclide-basics-radon | 200 | STRONG | Half-life 3.8 d |
| <a id="ea-62"></a>EA-62 | Korea Herald 2023-08-09 (updated 2025-04-16), Sampoong Department Store collapse retrospective | https://www.koreaherald.com/article/3188019 | 200 | PARTIAL | Journalism citing records |
| <a id="ea-63"></a>EA-63 | Park TW 2012, "Inspection of collapse cause of Sampoong Department Store", *Forensic Sci Int* 217(1-3):119-26, DOI 10.1016/j.forsciint.2011.10.039, PMID 22079499 | https://pubmed.ncbi.nlm.nih.gov/22079499/ | eutils | PARTIAL | |
| <a id="ea-64"></a>EA-64 | Chawla A, Lavania AK 2001, "Oxygen toxicity", *Med J Armed Forces India* 57(2):131-133, DOI 10.1016/S0377-1237(01)80133-7 (PMC4925834) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4925834/ | 200 | PARTIAL | Review |

- Status "eutils" = abstract fetched via NCBI E-utilities efetch for the PubMed ID (the PubMed web page itself was not fetched).
- Cached but not assigned an ID: Saffire platform paper (NTRS 20210017343), Apollo 13 history page, CDC MMWR Katrina/Sandy (403), NFPA sprinkler page (script shell), ice-rink NIOSH HHE (403), CFC-113 CDC stacks (403), NCBI HFC-134a (blocked/empty), Falmouth cold-water immersion (LWW page, not used).

# 6. Quote check

- Method: `qcheck.py` (outside the wiki, `/workspace/ea-draft/`) pulls every double-quoted string of ≥ 12 characters from the four section files, maps each EA-ID (and LG-09) on the same line to its cached source file(s), and checks the quote after normalising Unicode, curly quotes, dashes, ligatures, hyphenated line breaks, whitespace and case; strings split by "..." are checked segment by segment; the SpaceOps page footer is stripped from EA-06.
- Result (final run, 2026-10-09): **221 of 221 quoted source strings found in their cited source; 0 failures** (breach 74, fire 51, toxic-atmos 70, water-thermal-power 26). Quoted strings in this index file are source titles, the user ask, or phrases from other wiki tracks, not source quotes. Fixes made during checking: two EA-06 paraphrases that had been put in quotation marks were replaced by the verbatim text (unpower → extinguish → module powerdown; post-fire canisters are LiOH + ATCO, not charcoal); EA-43 and EA-05 quotes extended to the exact wording; quotes spanning page footers (EA-06, EA-46) verified with the footer stripped or marked "...".
- Russian quotes (EA-15) checked verbatim in Russian; English renderings are marked "our translation" and are not quotes.
- Line numbers in `<!-- src: ... Lnn -->` markers set by script after the final edit.
- Not checked by script: numbers stated without quotation marks (e.g., NFPA percentages, FSRI temperatures) — these were read from the cached sources during research; the parent may spot-check EA-10, EA-11, EA-12, EA-13.

## 7. Gaps and blocked sources

- **Gaps (no outcome evidence obtained):**
  - Refrigerant leaks (HFC/HFO) — exposure outcomes and leak data; CDC/NIOSH and NCBI Bookshelf HFC-134a pages blocked → refrigerant card is SPECULATIVE.
  - H2S / CH4 exposure timelines from waste systems — no new source this track (Crisis 3 waste tree stands).
  - Electric shock in wet conditions / residual-current device outcomes — precedent only.
  - Leak-response outcome trials (any trial comparing leak-hunt methods) — none found; ISS practice is repeated but uncontrolled.
  - Seal / gasket / sealant ageing rates for long sealed missions (links Prep 33 gap).
  - Fallout-shelter thermal/CO2 occupancy tests (1960s US shelter trials) — not retrieved; would strengthen refuge sizing (C30-B2).
  - Structural early-warning outcomes beyond Sampoong.
  - Drill-frequency evidence specific to sealed habitats (frequencies here are tiebreaks).
- **Blocked to the fetch tools (report; not routed around):** CDC MMWR pages by curl (two used via WebFetch), CDC NIOSH HHE ice-rink CO PDF, CDC stacks CFC-113, NAVSEA USS Miami report PDF, BMJ Darby PDF (abstract used), NCBI Bookshelf (HFC-134a; WHO radon handbook), Europe PMC (Sandy ICU evacuation), Reuters (401), CBS (406), NFPA sprinkler page (script shell / timeout; PDF mirror used), ADS (405), OSTI hydrogen report (429), memoryofantarctica.com (no response), emcrit.org hypothermia PDF (no response; umem copy used).

## 8. Notes for the parent

- **Crisis 30 out of GAP** (readiness.py run on a temp copy of the wiki, not on the wiki): today GAP (E 11, S/P/X 0/5/6, 55% speculative). With these five files added: **THIN** (E 101, S/P/X 23/59/19, 19% speculative); still capped because 3 of 5 key rules are tiebreaks. With EA added to OUTID/OUTRX **and** key rules C30-1 and C30-2 rewritten to cite EA-06 / EA-20, EA-23, EA-26: **READY TO DRAFT** (simulated). Other chapters in this track stay READY; Prep 4 moves THIN → READY; Prep 33 stays THIN (no STRONG item). The breach file's STRONG items: (choked-flow physics validated on EA-20; EA-06 TRes / safe-haven / never-close-a-hatch doctrine; repeated ISS hatch-closure leak hunts EA-20/22/23). Rules C30-1..4 gain evidence (EA-06, EA-20, EA-22/23, EA-26/27, LG-09) and can lose their tiebreak status. New tiebreak rules are kept few (C30-B2, C30-C5 duration, C30-C6, C30-D4, drill frequency).
- **readiness.py**: its outcome-ID regex does not include **EA-**; add EA to OUTID/OUTRX as was done for LP/LW/LA/LX, or EA-cited items will not count.
- **research-log/_index.md**: add rows for the five EA files (not edited by this track).
- **ID merges with other tracks**: EA-01 ↔ EC-14; EA-06 ↔ EC-24; EA-12 ↔ EC-37/38; EA-51 ↔ EC-12 / LA-27; EA-45 = EB2-68. Choose one ID each before merging into the bibliography.
- **Scoring scale**: Track A uses L × C × T (1–5); Track B uses 1–3 × 1.5 multiplier; Track C uses a reserve-time order. Results agree on the top tier; pick one presentation.
- **Tiebreaks to log**: listed in §4 last row.
