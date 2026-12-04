# Research jot notes

*Consolidated verbatim from the phase files (struck text removed → [history](../../06-project-log/struck-text-history.md)). Each block keeps a source marker (old file + line) used by the readiness script.*

### From [`phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)

<!-- src: phase6-new-chapters-jots.md L304 | applies: Crisis 31 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l304"></a>

##### Crisis 31 — Medicine stock-out

**Purpose [E].** When a critical medicine runs out or fails, switch safely the same day.
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L308 | applies: Crisis 31 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l308"></a>

###### Evidence (restated)

- **NX-22** (US cohort): shortage periods had "an increased rate of in-hospital mortality" even though "phenylephrine was the most frequently used alternative" → a switch must be planned and trained, not improvised — STRONG.
- **NX-21** (Cochrane): insulin lost up to 18 % activity in "one week to 28 days at 37 °C" → if stored hot, expect weaker doses and watch blood sugar more often — PARTIAL.
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L313 | applies: Crisis 31 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l313"></a>

###### Response defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C31-1 | **MUST** switch to the pre-written substitute and tell all prescribers the same day (NX-22) | NX-22 | STRONG |
| C31-2 | Do not allocate by “most to gain.” That phrase cannot override the ban on quality-of-life allocation. Never abandon; expectant means comfort care and a re-check — **MISSION TIEBREAK** | tiebreak | SPECULATIVE |
| C31-3 | **MUST** check patients more often after a switch or after heat-exposed stock is used (NX-21) | NX-21 | PARTIAL |
| C31-4 | **SHOULD** log outcomes after every switch for after-action review — **MISSION TIEBREAK** | tiebreak | SPECULATIVE |

---
<!-- /src -->

### Operate & fix when sealed — life-support research (P0-31)

#### From [`life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md)

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L25 | applies: Prep 32; Crisis 31 | skip: 0 -->
<a id="src-lsfm-med-penicillin"></a>

##### Prep 32 §32.A — Penicillin feasibility verdict [T/S]

###### Evidence

- **LM-01** Moyer 1948 (US patent 2,442,141, wartime production data): "as much as one or two million "Oxford units" … of penicillin might be required to treat each a human infection, only two to eight "Oxford units" of penicillin could be produced per milliliter of fermentation medium by methods heretofore used" — PARTIAL
- **LM-01** Moyer 1948: improved medium "penicillin production amounts to as much as 200 Oxford units per milliliter." — PARTIAL
- **LM-01** Moyer 1948: "a very rapid destruction of penicillin durin the 24- to 48-hour period immediately following the time when the fermentation medium attained its maximum penicillin content" → harvest timing needs an assay — PARTIAL
- **LM-01** Moyer 1948: many cheap protein sources worked ("whey or whey concentrates, soybean meal, distillers grain slops") → habitat by-products could feed a culture — PARTIAL
- **LM-02** ACS landmark history (undated web page): Oxford team "needed to process up to 500 liters a week of mold filtrate. They began growing it in a strange array of culture vessels such as baths, bedpans, milk churns and food tins." — PARTIAL
- **LM-02** ACS: "as much as two-thirds of the penicillin present could be lost during purification because of its instability and heat sensitivity." — PARTIAL
- **LM-02** ACS: first patient "Penicillin was injected and within days he made a remarkable recovery. But supplies of the drug ran out and he died a few days later." — PARTIAL
- **LM-02** ACS (Merck quote): "The mold is as temperamental as an opera singer, the yields are low, the isolation is difficult, the extraction is murder, the purification invites disaster, and the assay is unsatisfactory." — PARTIAL
- **LM-02** ACS: industry moved "from one-liter flasks with less than 1% yield to 10,000-gallon tanks at 80-90% yield." — PARTIAL
- **LM-03** Gaynes 2017 (history, CDC journal): "In 1941 the United States did not have sufficient stock of penicillin to treat a single patient." — PARTIAL
- **LM-03** Gaynes 2017: Dutch wartime makers "NG&SF scientists used milk bottles for growing large quantities of Penicillium mold." → small-scale surface culture worked once, with a trained team — PARTIAL
- **LM-03** Gaynes 2017: "the French produced only enough penicillin to treat ≈30 patients before the war’s end." — PARTIAL
- **LM-03** Gaynes 2017: the cantaloupe strain "produced 6 times more penicillin than Fleming’s strain." → the strain decides the yield — PARTIAL
- **LM-02** ACS: "Florey's Penicillium culture, however, produced only traces of penicillin when grown in submerged culture." — PARTIAL
- **LM-04** Elander 2003 (industry review): modern "harvest titers of 40-50 g/l for penicillin"; "Recovery yields for penicillin G or penicillin V are now >90%." → today's yield needs decades of strain work and plant — PARTIAL
- **LM-05** Shenoy et al. 2019 (JAMA review): "Approximately 10% of the US population has reported allergies to the β-lactam agent penicillin"; true hypersensitivity "is uncommon (<5%)"; "Cross-reactivity between penicillin and cephalosporin drugs occurs in about 2% of cases" — STRONG
- Own arithmetic (SPECULATIVE): 1–2 million units ÷ 2–8 U/mL = 125–1,000 L of culture fluid per patient; at 200 U/mL = 5–10 L; up to ×3 for purification loss (LM-02)

###### Verdict (draft)

- Makeable as a **crude, low-dose product**: historically yes, in milk bottles and bedpans, by trained teams — PARTIAL.
- Makeable at a **dose that treats a serious infection by injection**: not reliably. Volumes are 15–3,000 L per patient depending on strain and medium; the product is unstable; injection adds sterility and fever-causing contaminant (pyrogen) risk (see §32.C, §32.G) — SPECULATIVE from PARTIAL inputs.
- Ranking: **MODERATE for topical/crude use; INFEASIBLE-to-HARD for injectable use** without the stockpiled strain, the cup-plate assay, sterile-process kit and a trained team.

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST make stockpiled antibiotics the primary plan (Prep 12/23 sizing); production is a fall-back only | LM-01, LM-02, LM-03 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | SHOULD bank a high-yield, documented penicillin-producing strain in ≥ 3 storage forms × ≥ 2 locations (§32.H) — not a wild isolate (only some strains produce; Fleming's strain is low) | LM-03 | PARTIAL |
| 3 | SHOULD train ≥ 2 people in the cup-plate potency assay before sealing; MUST NOT use a home-made batch without a potency result | LM-01, LM-02, LM-10 | PARTIAL |
| 4 | No homemade injectable on a crew card. The conditional permission to inject a home-made antibiotic is deleted | LM-14, LM-15, LM-21 | STRONG |
| 5 | MUST keep allergy records; re-test reported penicillin "allergy" histories before sealing (most are not true allergy) | LM-05 | STRONG |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L268 | applies: Crisis 31; Crisis 5; Crisis 6 | skip: 0 -->
<a id="src-lsfm-med-fix"></a>

##### Crisis 31 / Crisis 5 / Crisis 6 — OPERATE and FIX when sealed [E/T]

###### Monitoring

- Monthly stock burn-down vs forecast (Prep 23 Sheet D); Crisis 31 trigger when a line will run out within its lead time for a substitute.
- Each production batch: record, indicators, hold test, potency (antibiotics), alcohol strength (hand rub).
- Yearly: culture revive tests; scale and meter calibration.

###### Fault diagnosis (jot)

| Symptom | Likely cause | First action | Evidence |
|---|---|---|---|
| Fever/chills within hours of an infusion | pyrogen or bacterial contamination | stop infusion; quarantine batch; culture retained sample; check every patient given that lot | LM-14, LM-15, LM-21 |
| Growth in sterility hold test | aseptic or autoclave failure | destroy batch; check indicator records, gaskets, cycle time | LM-21, LM-29 |
| Small or absent zones in potency assay | weak strain, harvest too late, degraded product | re-bank strain from backup; harvest at peak | LM-01, LM-03 |
| Culture contaminated or dead | handling error, storage loss | revive from second method/location | LM-31, LM-33 |
| Hand rub batch below strength | weak batch | do not drink habitat ethanol; do not use the batch | LM-11 |
| Diarrhoea not improving on oral fluid | beyond what drinking can cover | [E] oral fluid for people who can drink; pre-weighed sachets only | LM-08 |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST quarantine and trace every patient given a lot that caused a reaction | LM-30 | STRONG |
| 2 | MUST rebuild a lost culture only from a banked backup, never from an unknown isolate, and re-test potency | LM-03, LM-31 | PARTIAL |
| 3 | SHOULD rehearse batch-failure tabletop yearly (Crisis 22) | — | SPECULATIVE |
<!-- /src -->

