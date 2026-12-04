# Operate & fix when sealed — life-support research (P0-31)

#### From [`life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md)

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L102 | applies: Prep 32; Crisis 5 | skip: 0 -->
<a id="src-lsfm-med-fluids"></a>

##### Prep 32 §32.C — Fluids: ORS, saline, sterile water, subcutaneous route [E/T]

###### Evidence

- **LM-07** Munos et al. 2010 (systematic review): "We estimated that ORS may prevent 93% of diarrhoea deaths." — STRONG
- **LM-08** Hartling et al. 2006 (Cochrane, 17 trials): oral vs IV in children — "There were more treatment failures with ORT (RD 4%, 95% confidence interval (CI) 1 to 7 … NNT = 25)" → oral works for ~24 of 25; IV still needed for some — STRONG
- **LM-09** Hahn et al. 2002 (Cochrane): reduced-osmolarity ORS cut unscheduled IV infusions (odds ratio 0.59) → use the low-osmolarity recipe — STRONG
- **LM-10a** Levine et al. 1980 (field test): spoon/pinch methods gave "statistically significant … nurse-to-nurse sodium level variations"; Honduran mothers' "sodium levels were generally beyond acceptable levels" → weigh, don't scoop — PARTIAL
- **LM-10b** Nwoye et al. 1988 (rural Nigeria): "60% of them made accurately composed solutions. All the rest made hypertonic solutions." — PARTIAL
- **LM-14** Maki et al. 1976 (US outbreak): septicaemia from contaminated intravenous products, 378 patients in 25 hospitals → factory-made IV fluid failed too — STRONG
- **LM-15** Maki & Martin 1975 (lab growth study): "Even with concentrations exceeding 10-6 organisms/ml, microbial presence was never visibly detectable" → clear fluid ≠ sterile fluid — STRONG
- **LM-18** Danielsen et al. 2020 (meta-analysis, older patients): subcutaneous hydration "90 adverse effects per 1,000 infusions versus 130 adverse effects per 1,000 infusions" with IV; "SC hydration delivered a lower volume of fluid" — PARTIAL
- **NX-22** shortage mortality (re-cite) → running out of IV fluid kills; stockpile first

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST stock pre-weighed ORS sachets for the horizon. [E] oral rehydration is pre-weighed sachets only | LM-07, LM-09, LM-10a | STRONG |
| 2 | MUST teach every adult to give pre-weighed ORS sachets; oral fluid first for people who can drink | LM-07, LM-08 | STRONG |
| 3 | MUST stockpile commercial IV fluids and giving sets as the primary IV source | LM-14, NX-22 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 4 | SHOULD use subcutaneous fluid for mild–moderate dehydration in adults who cannot drink, when IV stock is short | LM-18 | PARTIAL |
| 5 | No homemade injectable on a crew card. MUST NOT judge sterility by looking | LM-15 | STRONG |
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

