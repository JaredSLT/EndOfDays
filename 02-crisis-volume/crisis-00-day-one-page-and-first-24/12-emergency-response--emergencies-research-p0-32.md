# Emergency response — emergencies research (P0-32)

#### From [`emergencies-C-framework-human-2026-10-09.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md)

<!-- src: emergencies-C-framework-human-2026-10-09.md L275 | applies: Crisis 0 | skip: 0 -->
<a id="src-ec-3-9"></a>

##### 3.9 Triage among simultaneous emergencies — priority order with time-to-death evidence

**Verified time scales**

| Threat | Time to incapacitation / death (quoted) | ID | Label |
|---|---|---|---|
| Rapid decompression | Time of useful consciousness at 12,192 m (40,000 ft) "15–20 s"; at 7,620 m (25,000 ft) "3–5 min", after rapid decompression "1.5–2.5 min"; "slow decompression is as dangerous as or more dangerous than a rapid decompression" because it "may go unnoticed" | EC-56 | STRONG (chamber data; FAA AC = data source, its rules precedent) |
| Total loss of oxygen to the brain | "Cessation of cerebral circulation leads to depletion of oxygen stores within 20 seconds and manifests as loss of consciousness"; "At five minutes, glucose and oxygen are lost" | EC-58 | STRONG (physiology review) |
| Soyuz 11 depressurisation | air "escaped in less than one minute"; crew "died with two minutes" [sic]; "They were not wearing pressure suits" | EC-21, EC-22 | STRONG (case) |
| Smoke / CO in fire | CO "10,000" ppm "Fatal within 1-3 minutes"; "6,000" ppm "Fatal within 10-15 minutes" | EC-37 | STRONG (test data + toxicology table) |
| Fire deaths are mostly smoke | Piper: principal cause in 109 of 135 recovered "was inhalation of smoke and fire"; "Few died of burns" · Apollo 1: "Death of the crew was from asphyxia due to inhalation of toxic gases due to fire" | EC-11, EC-14 | STRONG (cases) |
| CO₂ build-up (scrubbers lost) | Hours–days, volume-dependent (§3.8 arithmetic); IDLH "40,000 ppm" | EC-63; LW-01 | SPECULATIVE (arithmetic) on STRONG inputs |
| Heat stroke (one person) | goal: core temperature below 38.9 °C (102.5 °F) "within 30 minutes of collapse"; protocol "backed by research exhibiting a 100 percent survival rate when initiated quickly and properly" | EC-62 | PARTIAL (position-statement press summary) |
| Habitat-wide heat-rejection loss | hours–days, set by thermal mass and load (no source found) | — | SPECULATIVE |
| Water | "Without water, humans can survive only for days." | EC-59 | PARTIAL (review sentence; no exact number) |
| Food | 1981 hunger strikers died after 46–73 days without food (e.g. "66 days without food", "59 days without food"); early fasting weight loss "averaging 0.9 kg per day during the first week" | EC-60, EC-61 | PARTIAL (documented deaths; small n; record list) |

**Proposed priority order (replaces the draft *air > pressure > fire > heat > water > food*)**

1. **BREATH, by reserve time** — anything that can take away breathable air in seconds–minutes: **pressure loss · fire/smoke · toxic release** (incl. battery HF, Crisis 2 FT-3). Within this tier work the **shortest reserve time first** (ISS TRes logic, EC-24).
   - Fire sits inside "breath" because it kills by smoke (EC-11, EC-14, EC-37), and it grows, so it usually outranks a steady leak of the same reserve time.
   - Violence in progress and massive bleeding are also minute-scale killers: they stay in Crisis 0 step 1 (*stop the killing hazard*) and Crisis 5 triage — unchanged.
2. **BREATH, slow** — loss of O₂ supply / CO₂ removal with the atmosphere still good: hours–days in a large volume (§3.8). Start dissimilar backup, power-down to lifeboat mode, then fix.
3. **HEAT / COLD** — individual heat stroke: tens of minutes once collapsed (EC-62); habitat-wide: hours–days (SPECULATIVE). Protect the heat-rejection path of the air and power loops first.
4. **WATER** — days (EC-59).
5. **FOOD** — weeks (EC-60, EC-61).
- **Power is not a tier — it is a carrier.** Rank a power failure by what it will stop first (usually breath-slow via fans/scrubbers, then heat, then water). Load-shed in that order (consistent with Crisis 29).
- **Label:** order = **STRONG** physiology for the ranking of tiers (seconds/minutes vs hours vs days vs weeks); **PARTIAL** for applying ISS reserve-time logic to a habitat; tier boundaries in a given habitat = local arithmetic (SPECULATIVE until measured).
- **Verdict on the draft order:** *air > pressure > fire* **is not supported as written**. Evidence puts *fast* pressure loss and fire/smoke ahead of *slow* loss of air revitalisation. Merge them as one *breath* tier ordered by measured reserve time.

**Defaults (triage among simultaneous emergencies)**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-CF-1 | **MUST** triage simultaneous emergencies by reserve time: breath-fast → breath-slow → heat → water → food; power ranked by what it feeds | EC-56, EC-58, EC-37, EC-11, EC-14, EC-62, EC-59, EC-60, EC-24 | STRONG (tier ranking) / PARTIAL (transfer) |
| C-CF-2 | **MUST** state a reserve time (minutes or hours left before the posted limit) for every failing resource, write it on the status board, and re-calculate at every report | EC-24 | PARTIAL |
| C-CF-3 | **MUST** stop fault-finding and move everyone to a refuge when breath reserve time falls to ≤2× the measured time to get the whole population into a refuge (ISS uses a 10-min floor) | EC-24 | PARTIAL ; 2× = MISSION TIEBREAK (cautious end) |
| C-CF-4 | **MUST** post, per habitat, the measured air-clock table (§3.8) using real free volume and population, updated when either changes | LW-01, EC-63 | SPECULATIVE (local arithmetic) |
| C-CF-5 | **MUST** keep a pre-written "lifeboat" minimum-load list (breath > heat > water > food) and practise powering down to it | EC-12 | PARTIAL |
| C-CF-6 | **MUST** trend slow variables (O₂, CO₂, pressure, water inventory, food stock, body weight) and review trends weekly, so slow cascades are seen | CE-07 | PARTIAL |
<!-- /src -->

