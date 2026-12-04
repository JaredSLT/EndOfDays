# Research jot notes

*Consolidated verbatim from the phase files (struck text removed → [history](../../06-project-log/struck-text-history.md)). Each block keeps a source marker (old file + line) used by the readiness script.*

### From [`phase2-life-support-jot-notes.md`](../../06-project-log/research-log/phase2-life-support-jot-notes.md)

<!-- src: phase2-life-support-jot-notes.md L330 | applies: Prep 11 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l330"></a>

#### Prep 11 — Thermal, humidity, noise, lighting, circadian design

**Purpose one-liner.** Lock habitability setpoints and circadian enforcement before cut-off.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L334 | applies: Prep 11 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l334"></a>

###### Bullet jot notes — SHORT; point to Phase 1 quiet-hours file

- **Do not rewrite** Quiet Hours + lighting schedule detail here.
- **Primary pointer:** [`phase1-quiet-hours-lighting-schedule.md`](../../05-tools-templates/quiet-hours-lighting-schedule.md) — locked Quiet Hours **23:00–07:00**; wake bright/blue-enriched; pre-sleep dim/warm; Earth **24 h** clock; NC-50 work; sleep ≤30 dB(A); night events >45 dB(A) limited; Mermaid day-wheel already drafted.
- **Temp / RH (P0-23):** Crew nominal **18–27 °C (64–81 °F)** is a checklist pending the quoted table, not STRONG. Crew RH MUST is **30–60 %** (P0-31k). The older 25–75 % MUST is deleted. ASHRAE 55 comfort banding illustrative (~20–23.5 °C winter / ~22.5–26 °C summer at typical clo/met). Sleep = cooler end; shield drafts/noise.
- **Crop zones separate** from crew — cross Prep 9.
- **Noise (P0-24):** Work → NC-50-class where voice matters (NASA acoustics); sleep ≤30 dB(A); Quiet Hours MUST with loud-and-clear emergency exceptions.
- **Circadian (P0-18):** Enforce Earth 24 h + circadian-aligned watchbills; lighting schedule as in Phase 1 file.
- **Gravity branch (11.6):** Exercise space = thermal + noise load — use [`phase1-gravity-branch-callouts.md`](../../05-tools-templates/gravity-branch-callouts.md) §4.2 Exercise/daily life; resistive gear placement away from sleep bulkheads; schedule high-load sessions outside Quiet Hours.
- **Degraded ops pointer:** Crisis 16 (circadian/quiet-hours when power/lighting degrade) — expand in later Crisis jot batch; Prep only designs the setpoints + trains the rules.
- **Machinery continuous noise:** May force engineering fixes, not only rules — **PARTIAL**.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L346 | applies: Prep 11 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l346"></a>

###### MUST / SHOULD / MAY stubs (stubs only — detail in Phase 1 file)

- Crew 18–27 °C is a checklist pending the quoted table, not STRONG. The older RH 25–75 % MUST is deleted; crew RH is 30–60 %.
- **MUST** enforce Earth 24 h clock and circadian-aligned watchbills.
- **MUST** define Quiet Hours 23:00–07:00 with emergency exceptions.
- **SHOULD** apply ASHRAE 55 comfort banding.
- **SHOULD** use bright/blue-enriched wake + dim/warm pre-sleep lighting.
- **SHOULD** design work zones toward NC-50; protect sleep ≤30 dB(A); limit night events >45 dB(A).
- **MAY** personalize lighting zones if engineering allows (tradeoff vs shared zones — **PARTIAL**).
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L356 | applies: Prep 11 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l356"></a>

###### Analog strength + durable sources

- NASA-STD-3001 temperature band is a checklist pending the quoted table, not STRONG. USN/NPS circadian stays as filed; WHO night noise **PARTIAL–STRONG**.
- Sources: NASA-STD-3001 Vol 2; ASHRAE 55; WHO Night Noise Guidelines; USNI Sub Force lighting; NPS Crew Endurance Handbook; PMC11543615 (submarine circadian lighting).
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L361 | applies: Prep 11 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l361"></a>

###### Diagram TODOs

- [ ] Temp/RH zone map (crew vs crop vs sleep) — still TODO for chapter art.
- [ ] Quiet Hours poster / lighting day wheel — **prefer reuse** Phase 1 Mermaid + ASCII posters; don’t duplicate conflicting schedules.
- [ ] NC-50 vs sleep target comparison card.
- [ ] Exercise-space thermal/noise load sketch (gravity branch).
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L368 | applies: Prep 11 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l368"></a>

###### Research Appendix hooks

- Acoustics tech briefs (NASA OCHMO).
- Lighting intervention studies (submarine / NPS).
- Shared vs personalized lighting engineering tradeoff.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L374 | applies: Prep 11 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l374"></a>

###### Uncertainty / flags

- Machinery continuous noise may need engineering, not only rules — **PARTIAL**.
- Shared vs personalized lighting zones — **PARTIAL**.
- Minimum “dose” of recreation/exercise as MH infrastructure — **PARTIAL** (cross Prep 13 / Crisis 15).
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L380 | applies: Prep 11 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l380"></a>

###### Phase 1 cross-links

- **Canonical schedule file:** [`phase1-quiet-hours-lighting-schedule.md`](../../05-tools-templates/quiet-hours-lighting-schedule.md) (**do not rewrite**).
- Gravity exercise load: [`phase1-gravity-branch-callouts.md`](../../05-tools-templates/gravity-branch-callouts.md) §4.2.
- Power for lighting tiers: Prep 6 jots + BOM §3.

---
<!-- /src -->

### From [`phase5-gap-outcomes.md`](../../06-project-log/research-log/phase5-gap-outcomes.md)

<!-- src: phase5-gap-outcomes.md L79 | applies: Prep 11; Crisis 12 | skip: 0 -->
<a id="src-phase5-gap-outcomes-l79"></a>

###### 1.7 Staffing (Crisis 12) and thermal comfort (Prep 11)

- **GO-41** Aiken 2002 (168 hospitals, 232,342 patients): "each additional patient per nurse was associated with a 7% (odds ratio [OR], 1.07 …) increase in the likelihood of dying within 30 days"; burnout "OR, 1.23". → carer-to-dependent load matters (Crisis 12) — PARTIAL (cross-sectional).
- **GO-42** Needleman 2011 (197,961 admissions): mortality rose with each shift "8 hours or more below the target level (hazard ratio per shift … 1.02 …)" and with high turnover "(hazard ratio … 1.04 …)". → log under-target shifts as safety events (Crisis 12) — STRONG (patient-level cohort).
- **GO-44** Cheung 2019 (ASHRAE Global Thermal Comfort Database II; abstract quoted in IEA EBC Annex 69 Deliverable 1, read): "The accuracy of PMV in predicting OTS was only 34%, meaning that the thermal sensation is incorrectly predicted two out of three times"; "a simple thermal prediction model just based on air temperature … was higher than PMV". → set comfort by occupant votes inside the NASA envelope; ASHRAE / PMV bands only as a start point (Prep 11) — STRONG (largest database).

---
<!-- /src -->

