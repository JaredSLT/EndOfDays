# Research jot notes

*Consolidated verbatim from the phase files (struck text removed → [history](../../06-project-log/struck-text-history.md)). Each block keeps a source marker (old file + line) used by the readiness script.*

### From [`phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)

<!-- src: phase6-new-chapters-jots.md L83 | applies: Crisis 27 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l83"></a>

##### Crisis 27 — Crop disease outbreak

**Purpose [E].** Stop a plant disease or pest outbreak from spreading, and protect food supply, within the first 72 hours.
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L87 | applies: Crisis 27 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l87"></a>

###### Evidence (restated so this chapter stands alone)

- **NX-03** (ISS): disease followed "reduced air flow leading to a significant buildup of water enveloping the leaves and stems" → first fix airflow and leaf wetness — PARTIAL.
- **NX-06** (closed-loop nursery): Fusarium "accumulated in the sand bed, indicating that physical entrapment was the main removal mechanism" → filter shared water; treat the filter bed as contaminated — PARTIAL.
- **NX-01** (Yunnan rice): a susceptible crop grown mixed with resistant varieties had "blast … 94% less severe" → replant with a different, mixed set of varieties — STRONG.
- **NX-05** (greenhouse roses): oil applied after mites were established "only stabilised populations" → act early; late treatment holds rather than clears — PARTIAL.
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L94 | applies: Crisis 27 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l94"></a>

###### Response defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C27-1 | **MUST**, in the first hour and in the one room that holds the plants, isolate those plants, stop shared irrigation, and not raise crew CO2. A second compartment is not a MUST | tiebreak | SPECULATIVE |
| C27-2 | **MUST** raise airflow and lower leaf wetness in the affected area at once (NX-03) | NX-03 | PARTIAL |
| C27-3 | **MUST** remove and bag symptomatic plants; keep a sample for identification; log date, crop, variety, symptoms | NX-03 (identification method) | PARTIAL |
| C27-4 | **MUST** start food-reserve rationing review if the affected crop is >20 % of planned calories (LG-02 loss data) | LG-02 | PARTIAL |
| C27-5 | **SHOULD** replant from treated seed using a different mix of varieties (NX-01 trial) | NX-01 | STRONG |
| C27-6 | **SHOULD** treat or replace sand-filter media of the affected loop before reconnecting it (NX-06) | NX-06 | PARTIAL |

**Tear-out card items:** in the one room, isolate the plants, stop shared irrigation, do not raise crew CO2 → remove and sample → identify before any replant → the existing calorie check stays as written → replant is later and does not need a second compartment.

---
<!-- /src -->

### Operate & fix when sealed — life-support research (P0-31)

#### From [`life-support-food-medicine-2026-10-09-food.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-food.md)

<!-- src: life-support-food-medicine-2026-10-09-food.md L298 | applies: Crisis 27; Crisis 7; Crisis 29 | skip: 0 -->
<a id="src-lsfm-food-fix"></a>

##### Crisis 27 / Crisis 7 / Crisis 29 — OPERATE and FIX when sealed [E/T]

###### Monitoring (daily / weekly)

- Daily: light on/off and PAR spot check; nutrient EC/pH/DO/temperature per loop; pump run; crop room CO₂ and RH; visual pest/disease scouting.
- Weekly: harvest weights per bed (actual vs plan); stored-food inventory; people's weights monthly (LF-04, LF-05).
- Seasonal: menu nutrient audit (Prep 30); seed germination tests (yearly).

###### Fault diagnosis (jot)

| Symptom | Likely cause | First action | Evidence |
|---|---|---|---|
| Wilting in NFT/aeroponic beds | pump stop or blocked channel | restore flow; move to back-up pump; shade | LF-21 (SPECULATIVE for action) |
| Brown, slimy roots | low dissolved O₂ → Pythium | aerate, cool solution, remove infected plants, slow sand filter | LF-21; NX-06 |
| Younger plants yellowing in shared loop | K/P drawn down by older plants | test and top up; split loops | LF-02 |
| Slow yield decline over months on recycled minerals | sodium/organics build-up | replace part of solution; test Na | LF-22 |
| Corky skin on tubers | salt crust | lower EC; check overflow | LF-20 |
| Mites, galls on roots | broad mite / root-knot nematode | Prep 29 / Crisis 27 isolation | LF-04 |
| Poor growth across all rooms | CO₂ too high or light loss | check CO₂ (> 3,000 ppm), lamp output | LF-03 |
| Crew weight falling | caloric shortfall | Crisis 7 rationing with variety; draw reserve | LF-04, LF-05 |

###### Total crop loss — recovery sequence (jot)

1. Switch to reserve rations the same day; announce honestly (Crisis 7).
2. In the one room that holds the plants, isolate those plants and identify the cause before any replant decision. A second compartment is not a MUST.
3. Replant is a later step. It does not require a second compartment.
4. Replant staples from the seed archive (never the last lot; keep ≥ 1 lot sealed).
5. Draw supplements (B12, D, DHA) — the reserve diet may lack them.
6. Count days: reserve days remaining vs days to first staple harvest (≈ 85–132 d + processing). If the gap is < 30 days, ration earlier (Crisis 7).

- Label: sequence is SPECULATIVE (built from cycle times LF-01 and Prep 29/Crisis 27 rules).

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST log harvest weights per bed and compare to plan weekly | LF-09 | PARTIAL |
| 2 | MUST weigh people monthly; > 10% weight loss triggers Crisis 7 review | LF-04, LF-05 | PARTIAL |
| 3 | MUST keep ≥ 1 seed lot of each crop sealed and never planted except after total loss | LF-38 | MISSION TIEBREAK — SPECULATIVE |
| 4 | Crop lights are restored only after breath (fans and scrubber), heat rejection, and water. The 12–24 h recovery after a 2–4 h outage is not a reason to power lights first | LF-03 | PARTIAL |
<!-- /src -->

