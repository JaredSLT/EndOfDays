# Prep 32 §32.B — Makeable-medicines list vs WHO EML (24th list, 2025) [T/S]

- **LM-06** WHO 2025, "The selection and use of essential medicines, 2025: WHO Model List of Essential Medicines, 24th list" (5 September 2025) — the reference list to rank against; supersedes the 23rd list cited at LG-12 — STRONG (as list)

| Rank | Item (EML class) | Habitat route | Main risk | Evidence | Label |
|---|---|---|---|---|---|
| EASY | Oral rehydration salts (ORS) | weigh salts + glucose/sugar into clean water | wrong salt amount (hypernatraemia) | LM-07, LM-08, LM-09, LM-10a | STRONG |
| EASY | Alcohol hand rub (WHO formulation) | ethanol from fermented crop sugar + distillation; measure strength | weak alcohol fails; methanol in crude distillate | LM-11, LM-12 | PARTIAL |
| EASY | Honey dressing (burns, wounds) | habitat bees (Prep 18) | infant botulism if eaten < 1 y (not checked here); allergy | LM-13 | STRONG (burns) |
| EASY | Boiled/filtered water for wound washing, non-sterile saline for irrigation | Prep 8 water + salt | not for injection | — | SPECULATIVE |
| MODERATE | Willow bark (salicin) for pain | grow Salix; dried bark | dose varies; bleeding, Reye risk in children (not checked here) | LM-16 | PARTIAL |
| MODERATE | Crude penicillin (topical) | surface culture | low potency; contamination | §32.A | PARTIAL |
| MODERATE | Ethanol 70% antiseptic for skin/surfaces | as hand rub | flammability | LM-11 | PARTIAL |
| HARD | Sterile water / saline for injection or subcutaneous fluid | distil, fill, autoclave, depyrogenate glass | invisible contamination; pyrogens; septicaemia | LM-14, LM-15, LM-18, LM-19, LM-20, LM-21 | PARTIAL |
| HARD | Injectable penicillin | §32.A | as above + low dose | §32.A | SPECULATIVE |
| HARD | Opioid analgesia from poppy (decision level) | cultivation only under Prep 19 governance | alkaloid content varies hugely → overdose deaths | LM-22 | PARTIAL |
| AVOID | Artemisia tea for malaria | — | fails vs drug; relapse | LM-23 | PARTIAL |
| AVOID | Foxglove leaf for heart failure | — | 20-fold content variation; narrow margin; no survival gain from digoxin | LM-24, LM-25, LM-26 | PARTIAL |
| INFEASIBLE | Insulin | animal-pancreas extraction needs herds + chemistry + assay | toxic impure extracts | LM-27; NX-21 | PARTIAL |
| INFEASIBLE | Vaccines | — (variolation is dangerous) | infection, death | LM-28 | PARTIAL |
| INFEASIBLE (unless continuous-flow unit + reagent stock) | Most synthetic small-molecule EML drugs | LG-13 unit MAY (Prep 32) | reagent supply; QC | LG-13 | SPECULATIVE |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST stockpile every EML item the population needs (Prep 12/23); production covers only EASY/MODERATE rows | table | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST be able to make ORS and alcohol hand rub from habitat inputs before sealing (trained, tested, recorded) | LM-07, LM-11 | PARTIAL |
| 3 | MUST NOT make or use AVOID rows as substitutes; stockpile the drug instead (artemisinin combination therapy if malaria risk exists; digoxin/diuretics) | LM-23, LM-24, LM-25 | PARTIAL |
| 4 | SHOULD extend stock with NR-01 shelf-life evidence and Prep 32 potency checks rather than production | NR-01 | PARTIAL |
<!-- /src -->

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
| 1 | MUST stock pre-weighed ORS sachets for the horizon AND the salts + a 0.1 g scale to mix low-osmolarity ORS by weight | LM-07, LM-09, LM-10a | STRONG |
| 2 | MUST teach every adult to give ORS; oral first for all dehydration that can drink | LM-07, LM-08 | STRONG |
| 3 | MUST stockpile commercial IV fluids and giving sets as the primary IV source | LM-14, NX-22 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 4 | SHOULD use subcutaneous fluid for mild–moderate dehydration in adults who cannot drink, when IV stock is short | LM-18 | PARTIAL |
| 5 | MAY make sterile saline/water in habitat only with §32.G controls; MUST NOT judge sterility by looking | LM-15 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L130 | applies: Prep 32; Prep 10 | skip: 0 -->
<a id="src-lsfm-med-antiseptic"></a>

##### Prep 32 §32.D — Antiseptics: alcohol hand rub, honey [E/T]

###### Evidence

- **LM-11** Suchomel et al. 2012 (EN 1500 crossover study): WHO formulations "WHO I, based on ethanol 80% (vol/vol), and WHO II, based on isopropanol 75% (vol/vol)" — tested; the short 30-second use failed the reference; longer use or weight-percent alcohol needed — PARTIAL
- **LM-12** Saito et al. 2026 (scoping review, 31 studies, LMIC local hand rub): WHO formulations "produced locally at low cost, were well accepted by healthcare workers"; barriers included "ensuring adequate quality control" — PARTIAL
- **LM-13** Jull et al. 2015 (Cochrane, 26 trials, 3011 participants): honey heals partial-thickness burns faster than conventional dressings (high-quality evidence for burns) — STRONG
- Methanol in crude distillate: PubMed search found outbreak papers (e.g. PMIDs 42098664, 31328583) — abstracts not read this pass → hand rub only from a tested ethanol fraction; never drink habitat ethanol (Prep 19) — SPECULATIVE

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST measure alcohol strength (alcoholmeter/hydrometer + thermometer) for every hand rub batch; target the WHO formulation; rub ≥ 60 s | LM-11, LM-12 | PARTIAL |
| 2 | MUST label production ethanol as not for drinking; keep in Prep 19 control | Prep 19 | SPECULATIVE |
| 3 | SHOULD keep beehives partly for wound honey (Prep 18 gates) and stockpile medical-grade honey | LM-13 | STRONG |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L151 | applies: Prep 32; Prep 19 | skip: 0 -->
<a id="src-lsfm-med-plants"></a>

##### Prep 32 §32.E — Plant-derived medicines (decision level) [T/S]

