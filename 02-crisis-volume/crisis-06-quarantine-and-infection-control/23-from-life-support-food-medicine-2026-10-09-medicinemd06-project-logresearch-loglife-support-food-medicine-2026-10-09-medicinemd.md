# From [`life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md)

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

