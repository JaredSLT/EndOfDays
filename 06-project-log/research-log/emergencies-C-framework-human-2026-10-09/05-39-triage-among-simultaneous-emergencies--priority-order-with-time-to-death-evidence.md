# 3.9 Triage among simultaneous emergencies — priority order with time-to-death evidence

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

<!-- src: emergencies-C-framework-human-2026-10-09.md L319 | applies: Crisis 1 | skip: 0 -->
<a id="src-ec-3-10"></a>

##### 3.10 Decision-making when everything is failing
**What happens.** Attention tunnels (EC-29), working memory shrinks, people freeze (EC-33), and the written procedure may not fit (EC-30, EC-29). Experts fall back on recognition (EC-36).

**Process (jot; MISSION TIEBREAK unless labelled):**
1. **Protect the shortest clock** (C-CF-1). Ask aloud: *What kills us first, and how long have we got?*
2. **Buy time before fixing**: move to refuge, isolate, power down to lifeboat mode (EC-12; EC-24).
3. **One lead, one log, one board**: one incident lead (Crisis 0 rule 0), one person keeping the time-stamped decision log, one status board with reserve times.
4. **Split thinking from doing**: lead names a small "plans" pair to work the next-but-one problem while the team works the current one (Apollo 13 ground teams worked consumables and procedures while crew executed, EC-12) — PARTIAL.
5. **Fixed re-assessment beat**: every 15 min in breath-fast tier, every hour in slower tiers (MISSION TIEBREAK).
6. **When no card fits**: say so aloud; use first principles (breath > heat > water > food); prefer reversible actions; record the reason.
7. **Speak-up rule**: anyone may call *STOP — unsafe* and must be heard (CRM, EC-34/EC-35 PARTIAL; just-culture channel already in Crisis 22).

| # | Default | Evidence | Label |
|---|---|---|---|
| C-CF-7 | **MUST** keep a time-stamped decision log and status board from the first minute of any multi-hazard event | EC-14 (lost telemetry made later timing "impossible"); Crisis 26 | PARTIAL |
| C-CF-8 | **SHOULD** assign a two-person planning cell once the immediate threat is contained | EC-12 | PARTIAL |
| C-CF-9 | **SHOULD** re-assess on a fixed beat (15 min breath-fast; 60 min otherwise) | — | MISSION TIEBREAK |
| C-CF-10 | **MUST** drill compound emergencies (two top events at once, plus loss of the lead) ≥2×/year (*P0-32e 2026-10-09: upgrades the Crisis 22 *semiannual full integrated emergency* SHOULD*) | EC-11, EC-12, EC-15 | MISSION TIEBREAK (cadence) |
<!-- /src -->

---

<!-- src: emergencies-C-framework-human-2026-10-09.md L344 | applies: Crisis 0; Crisis 25 | skip: 0 -->
<a id="src-ec-4"></a>

