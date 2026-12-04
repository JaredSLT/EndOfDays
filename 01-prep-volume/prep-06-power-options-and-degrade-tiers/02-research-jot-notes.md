# Research jot notes

*Consolidated verbatim from the phase files (struck text removed → [history](../../06-project-log/struck-text-history.md)). Each block keeps a source marker (old file + line) used by the readiness script.*

### From [`phase2-life-support-jot-notes.md`](../../06-project-log/research-log/phase2-life-support-jot-notes.md)

<!-- src: phase2-life-support-jot-notes.md L26 | applies: Prep 6 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l26"></a>

#### Prep 6 — Power options & degrade tiers

**Purpose one-liner.** Prevent single-point power failure; lock graceful high → mid → manual degrade before cut-off.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L30 | applies: Prep 6 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l30"></a>

###### Bullet jot notes

- **Doctrine (P0-19 / L7):** Dissimilar redundancy; independent routing for catastrophic loads; single-failure tolerance on paths whose loss kills fast (AIR fans, fire detection, emergency lighting, med cold-chain).
- **Option menu (do not single-point):** PV + storage; wind; fuel generator; other local approved source — select **≥2 dissimilar** generation/storage paths for catastrophic bus. Menu ≠ mandate every tech — local energy availability decides (**MAY**).
- **Degrade tiers (train before cut-off):**
  - **High:** dual-string distribution; labeled breakers; segregated catastrophic-load bus; circadian lighting powered.
  - **Mid:** DC critical bus / limited inverter; fuel hours rationed; drop non-critical loads per board.
  - **Manual:** hand pumps; gravity feeds; mechanical timers; chemical-light discipline; non-electric tools staged **before** cut-off (not improvised after).
- **Load-shed:** Printed priority board; clamp meters; LOTO kits. One order only: breath (fans and scrubber), then heat rejection (not comfort HVAC), then water, then everything else. Crop lights come after those three.
- **Watchstanding:** Monthly load-shed drill with fire/LS suite (P0-20). [E] read board / report outage; [T] execute staged shed + swap labeled modules under LOTO; [S] parallel sources / bus reconfig / generator service.
- **Age gate:** Hazardous voltage / fuel systems **18+** only (ILO C138 floor) — cross Prep 16/22, Crisis 13.
- **Cross-link BOM:** [`phase1-bom-starters.md`](../../05-tools-templates/bom-starters.md) §3 POWER — E90 fuel/stored energy; C12 lamps/fuses/brushes/filters/lubricants.
- **Cross-link day-one:** Tear sheet step 3 “secure air/water/power” → Crisis 3.3 load-shed cards.
- **No habitat-class branches:** Principles work for unnamed envelopes; local annex names equipment IDs only.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L45 | applies: Prep 6 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l45"></a>

###### MUST / SHOULD / MAY stubs

- **MUST** prefer dissimilar redundancy + independent routing for catastrophic loads.
- **MUST** define graceful degrade tiers (high → mid → manual) before cut-off.
- **MUST** train written load-shed order; keep board posted.
- **SHOULD** train load-shed monthly with fire/LS suite.
- **SHOULD** stage manual-tier materials before cut-off.
- **MAY** select among approved option menu by local energy availability.
- **MAY** keep crop lighting on mid-tier plan (not high-tech-only).
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L55 | applies: Prep 6 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l55"></a>

###### Analog strength + durable sources

- **STRONG** — NASA human-rating / ECLSS backup practice.
- Source families: **NASA-STD-8719.29** concepts; **ISS ECLSS** cross-segment backup; **NASA-STD-3001** Vol 2; Phase 0 §18 / §28 spaceflight family.
- Do **not** invent N+2 as universal — mass/energy budget local.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L61 | applies: Prep 6 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l61"></a>

###### Diagram TODOs

- [ ] Degrade-tier ladder poster (High / Mid / Manual + example loads).
- [ ] Dual-string power schematic (generic, unnamed habitat).
- [ ] Load-shed priority board (tear-out; fillable).
- [ ] Catastrophic-load bus vs comfort-bus segregation sketch.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L68 | applies: Prep 6 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l68"></a>

###### Research Appendix hooks

- III.1 ECLSS / redundancy evidence table (NASA-STD-3001; 8719.29 concepts; ISS).
- III.2 BOM × MTBF spare models; power architecture worksheets.
- Human-rating notes: N+1 vs N+2 trade study blanks.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L74 | applies: Prep 6 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l74"></a>

###### Uncertainty / flags

- Exact **N+1 vs N+2** depends on mass/energy budget — **PARTIAL**.
- Fuel chemistry / battery longevity under unknown radiation/humidity — **PARTIAL**.
- “12-month” consumable bridge for power spares = planning floor judgment — **Uncertainty #3**.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L80 | applies: Prep 6 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l80"></a>

###### Phase 1 cross-links

- BOM: [`phase1-bom-starters.md`](../../05-tools-templates/bom-starters.md) §3.
- Day-one: [`phase1-day-one-tear-sheet.md`](../../05-tools-templates/day-one-tear-sheet.md) step 3.
- Skill matrix: air/water/power as critical functions — [`phase1-skill-redundancy-matrices.md`](../../05-tools-templates/skill-redundancy-matrices.md).
- Quiet-hours lighting power draw: [`phase1-quiet-hours-lighting-schedule.md`](../../05-tools-templates/quiet-hours-lighting-schedule.md) (do not rewrite here).

---
<!-- /src -->

### From [`phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)

<!-- src: phase6-new-chapters-jots.md L165 | applies: Prep 6 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l165"></a>

##### Prep 6.5 — Power equipment lifespan

**Purpose [T].** Plan for the fact that every generator, panel and battery produces less each year and eventually fails.
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L169 | applies: Prep 6 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l169"></a>

###### Evidence

- **LG-08** Jordan & Kurtz 2013 (≈2,000 field rates): solar panel output falls "a mean of 0.8%/year and a median of 0.5%/year" — STRONG.
- **NX-12** Staffell & Green 2014 (282 UK wind farms, 1,686 farm-years of data): "Wind turbines are found to lose 1.6 ± 0.2% of their output per year, with average load factors declining from 28.5% when new to 21% at age 19"; "This level of degradation reduces a wind farm's output by 12% over a twenty year lifetime". → rotating generators lose output steadily — STRONG.
- **NX-13** Hamilton 2020 (917 US wind plants, generation records): decline "0.53%/year for older vintages of plants and 0.17%/year for newer vintages … for the first 10 years"; "the performance decline rate can be partially managed". → decline rate varies with design and upkeep — STRONG.
- **NX-14** Keil 2016 (lab study, 3 cell types, 16 states of charge): "calendar aging does not increase steadily with the SoC"; "To maximize battery life, high storage SoCs corresponding to low anode potential should be avoided." → store lithium-ion batteries part-charged — PARTIAL (lab).
- **NX-15** Mao 2017 (lab study, commercial pouch cells): "Virtually no degradation is observed for cells stored at 0% SOC …, whereas those aged for 9 months in a fully charged state at 35°C and 60°C lose ∼10% and ∼43% of their capacity, respectively." → heat plus full charge destroys stored batteries — PARTIAL (lab).
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L177 | applies: Prep 6 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l177"></a>

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 6.5-1 | **MUST** size generation so that life-support load is still covered at the planned end of equipment life, using measured decline rates: solar 0.5–0.8 %/yr, wind 0.2–1.6 %/yr (LG-08, NX-12, NX-13 field data) | LG-08, NX-12, NX-13 | STRONG |
| 6.5-2 | **MUST** log output of every generator monthly and compare it with expected output for the conditions, so decline is seen early (NX-12 method) | NX-12 | STRONG |
| 6.5-3 | **MUST** store spare lithium-ion batteries part-charged (not full) and cool, well below 35 °C (95 °F) (NX-14, NX-15 lab data) | NX-14, NX-15 | PARTIAL |
| 6.5-4 | **SHOULD** keep a replacement plan per asset: spares on hand, and the year output drops below need (NX-13: decline can be managed). The expected-life field stays blank until a cited source exists | NX-13 | STRONG |
| 6.5-5 | **SHOULD** hold ≥20 % generation margin over life-support load at year 20 — **MISSION TIEBREAK** (arithmetic from 0.8 %/yr solar ≈ 15 % and wind ≈ 12 % over 20 years; no outcome study of margin) | tiebreak | SPECULATIVE |
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L187 | applies: Prep 6 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l187"></a>

###### Materials

- Logging sheets or data logger per generator; irradiance sensor and anemometer for expected-output checks.
- Spare inverters/charge controllers; spare panels; spare turbine bearings and blades as listed by maker.
- Climate-controlled battery store (target ≤25 °C / 77 °F); state-of-charge meter.
<!-- /src -->

