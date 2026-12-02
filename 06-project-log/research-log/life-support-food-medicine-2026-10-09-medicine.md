# Life support — basic medicine production: build and fix jot notes (2026-10-09)

*Jot notes. Task t20u, medicine track. Companion file: [`life-support-food-medicine-2026-10-09-food.md`](life-support-food-medicine-2026-10-09-food.md). Process and decision level only: no step-by-step synthesis or extraction of controlled or dangerous substances. Outcome evidence only for MUST/SHOULD/MAY; pharmacopoeia, FDA, USP and Ph. Eur. figures = precedent only. Labels per [how-to-read](../../00-front-matter/how-to-read.md). Standing decisions P0-29 apply (survival + health and wellbeing; cautious end; jot notes). Quote check: see footer. Section blocks copied verbatim into the chapters named in each src marker on 2026-10-09 (user decision [P0-31](../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a–k.*

*Existing rules linked, not repeated: Prep 12 (kits, pharmacy, sterile capacity); Prep 32 (substitute plans, potency checks, insulin clay-pot cooling, makeability ranking tiebreak, continuous-flow unit MAY — LG-13); Crisis 31 (switch to substitute same day); NR-01 (shelf-life extension), LG-11 (drug stability in space), NX-21 (insulin storage), NX-22 (shortage mortality).*

## Placement summary

- Prep 32 §32.A — Penicillin feasibility verdict [T/S] (new section)
- Prep 32 §32.B — Makeable-medicines list ranked against WHO EML 24th list [T/S] (new section; replaces tiebreak ranking with evidence where found)
- Prep 32 §32.C — Fluids: ORS, saline, sterile water, subcutaneous route [E/T] (new section)
- Prep 32 §32.D — Antiseptics: alcohol hand rub, honey [E/T] (new section)
- Prep 32 §32.E — Plant-derived medicines: willow, artemisia, foxglove, poppy (decision level) [T/S] (new section)
- Prep 32 §32.F — Insulin and vaccines: why not makeable [E/T/S] (new section; Prep 12 cross-ref)
- Prep 32 §32.G — Quality control without a lab [T] (new section)
- Prep 32 §32.H — Culture bank and backups [T] (new section)
- Prep 32 §32.I — Medicine BUILD checklist [T] (new section)
- Crisis 31 / Crisis 5 / Crisis 6 — OPERATE and FIX: batch failure, contamination, lost culture (lines added) [E/T]

## Section jot notes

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
| 4 | MUST NOT inject a home-made antibiotic unless sterility hold test, pyrogen control step and potency test all pass and the clinician judges death likely otherwise | LM-14, LM-15, LM-21 | MISSION TIEBREAK — SPECULATIVE |
| 5 | MUST keep allergy records; re-test reported penicillin "allergy" histories before sealing (most are not true allergy) | LM-05 | STRONG |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L67 | applies: Prep 32; Prep 12 | skip: 0 -->
<a id="src-lsfm-med-eml"></a>

##### Prep 32 §32.B — Makeable-medicines list vs WHO EML (24th list, 2025) [T/S]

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

###### Evidence

- **LM-16** Oltean et al. 2014 (Cochrane, herbal medicine for back pain): "Salix alba (white willow bark), standardized to 120 mg or 240 mg salicin, are probably better than placebo for short-term improvements in pain" — PARTIAL (needs standardised dose; home bark is not standardised)
- **LM-23** Mueller et al. 2004 (RCT): "cure rates were on average 74% for the Artemisia preparations compared with 91% for quinine"; "monotherapy with Artemisia annua L. cannot be recommended as alternative to modern antimalarials" — PARTIAL
- **LM-24** Usai et al. 2007 (HPLC of wild foxglove): digitoxigenin "ranged between 11.34 and 240.59 mg kg(-1)" → ~20-fold variation between plants — PARTIAL
- **LM-25** Iraci et al. 2023 (case series): foxglove mistaken for borage; "Digitoxin serum concentrations were elevated in both patients (40.9 and >50 ng/ml, respectively - reference therapeutic range 8-18 ng/ml)" — PARTIAL
- **LM-26** Digitalis Investigation Group 1997 (RCT, 6,800 patients): "Digoxin did not reduce overall mortality, but it reduced the rate of hospitalization" → even the pure drug only helps symptoms — STRONG
- **LM-22** Powers et al. 2018 (lab analysis of poppy seed products): "Morphine, codeine, and thebaine concentrations from seeds were <1-2788 mg/kg"; "lethal amounts of morphine can be rinsed from poppy seed coats by home-brewing methods" → plant opioid dose cannot be known without assay — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MAY use willow bark for mild pain in adults when stocked analgesics are gone; SHOULD dose by dried-bark weight agreed by the clinician and record the effect | LM-16 | PARTIAL |
| 2 | MUST NOT treat malaria with Artemisia tea; stockpile combination drugs if malaria exposure is possible | LM-23 | PARTIAL |
| 3 | MUST NOT grow foxglove near food crops; MUST NOT use home-prepared foxglove as a heart drug | LM-24, LM-25, LM-26 | PARTIAL |
| 4 | MUST stockpile opioid analgesia for surgery and end-of-life (Prep 12); any poppy cultivation is a governance decision under Prep 19 with no home dosing outside a clinician's control | LM-22 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L175 | applies: Prep 32; Prep 12 | skip: 0 -->
<a id="src-lsfm-med-insulin-vax"></a>

##### Prep 32 §32.F — Insulin and vaccines: why not makeable [E/T/S]

###### Evidence

- **LM-27** Rosenfeld 2002 (history): early pancreas extracts "were often successful in lowering blood sugar … However, they were unable to remove impurities, and toxic reactions prevented its use in humans with diabetes."; "Success with purification was largely the work of J.B. Collip. Yield and standardization were improved by cooperation with Eli Lilly and Company." → needs a chemist, an assay and a supply of pancreas — PARTIAL
- **NX-21** insulin thermal stability (re-cite) → storage is the lever, not production
- **LM-28** Berche 2022 (history): "variolation was used, a dangerous procedure"; Jenner's cowpox "proved to be very effective and relatively safe" — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST stockpile insulin for every insulin-dependent member for the horizon with cold-chain + clay-pot back-up (Prep 32); MUST tell candidates honestly before sealing that insulin cannot be made inside | LM-27, NX-21 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST complete all vaccinations (and boosters due within the horizon where possible) before sealing | LM-28 | MISSION TIEBREAK — SPECULATIVE |
| 3 | MUST NOT attempt variolation-type procedures | LM-28 | PARTIAL |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L195 | applies: Prep 32; Prep 12 | skip: 0 -->
<a id="src-lsfm-med-qc"></a>

##### Prep 32 §32.G — Quality control without a lab [T]

###### Evidence

- **LM-02** ACS: "the Oxford cup plate method of penicillin assay, which soon became a standard method industry-wide." — PARTIAL
- **LM-01** Moyer 1948: "the microbiological assay method used for the measurement of the penicillin content of liquors is slow (usually a 15- to 18-hour procedure)" — PARTIAL
- **LM-10** Suke et al. 2015 (validation study): one-level agar diffusion bioassay was "precise with relative standard deviation (RSD) of repeatability intra-assay below 1.5%" and "there was no significant difference between these two methods" (vs HPLC) → zone-of-inhibition plates can replace HPLC for potency — PARTIAL
- **LM-15** Maki & Martin 1975: contamination invisible above 10⁶/mL → sterility needs a culture hold test, not inspection — STRONG
- **LM-19** Hecker et al. 1994 (validation study): Ph. Eur. glassware options "250 degrees C/30 minutes or 200 degrees C/60 minutes which are not equivalent"; chosen method "results in a 4 log step reduction in ET" — PARTIAL (oven needs 200–250 °C)
- **LM-20** Miyamoto et al. 2009 (lab study): endotoxins need "dry-heat sterilization at 250 degrees C for 30 min"; but "endotoxins were completely inactivated by soft hydrothermal processing at 130 degrees C for 60 min or at 140 degrees C for 30 min in the presence of a high steam saturation ratio or with a flow system" — PARTIAL (special equipment; not an ordinary autoclave cycle)
- **LM-29** Balraj et al. 1990 (efficacy test): "The use of PC for a 15-min 'holding time' after steam starts to emanate from under the weight is quite satisfactory by standard efficacy testing methods for autoclaves." → pressure cooker works for instruments — PARTIAL
- **LM-21** Shehab et al. 2018 (US outbreaks 2001–2013): "19 outbreaks linked to P-CSPs, resulting in at least 1000 cases, including deaths"; "Breaches in aseptic processing and deficiencies in sterilization procedures or in sterility/endotoxin testing were consistent findings." — STRONG
- **LM-30** McCotter et al. 2015 (MMWR): multistate fungal infections from contaminated compounded methylprednisolone injections → one bad batch reaches many patients — STRONG

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST keep a batch record for every made medicine: inputs, lot, steps, sterilisation cycle + indicator result, tests, retained sample, who used it | LM-21, LM-30 | STRONG (as practice) |
| 2 | MUST run a sterility hold test (incubate samples of each batch in broth/agar for several days) before release of anything injected or put in eyes | LM-15, LM-21 | PARTIAL |
| 3 | MUST depyrogenate glass for injectables by dry heat (200 °C/60 min or 250 °C/30 min) and stock endotoxin (LAL) test kits within shelf life | LM-19, LM-20 | PARTIAL |
| 4 | MUST use chemical/biological indicators in every autoclave or pressure-cooker load | LM-29 | PARTIAL |
| 5 | SHOULD stock reference antibiotic standards + test organism for zone-of-inhibition potency assays; train ≥ 2 people | LM-10 | PARTIAL |
| 6 | SHOULD release a new batch first to one patient under watch, then widen | LM-30 | MISSION TIEBREAK — SPECULATIVE |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L224 | applies: Prep 32; Prep 9 | skip: 0 -->
<a id="src-lsfm-med-cultures"></a>

##### Prep 32 §32.H — Culture bank and backups (medicine + food cultures) [T]

###### Evidence

- **LM-31** Qiangqiang et al. 1998 (78 fungal isolates, 12 years): "survival rates associated with distilled water storage and lyophilization were 89.7% and 87.2% respectively"; water storage "is simple, inexpensive and reliable" — PARTIAL
- **LM-32** El Ghalid et al. 2024 (Institut Pasteur legacy collection): freeze-dried strains "stored for more than 20 years" showed "long-term stability" — PARTIAL
- **LM-33** Manni et al. 2026 (14 bacterial strains in sterile sand): "After 14 years, 13 strains (93%) were viable." — PARTIAL
- Implication: no single storage method keeps every strain; ~10% loss per method per decade

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST keep each critical culture (penicillin strain, test organism for assays, yeast, lactic starter, mushroom spawn, rhizobia, mycoprotein strain if used) in ≥ 3 methods (freeze-dried, sterile water, sand/silica or soil) × ≥ 2 locations | LM-31, LM-32, LM-33 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST revive-test one vial per culture per method yearly and re-bank from a checked survivor | LM-31, LM-33 | SPECULATIVE |
| 3 | SHOULD keep a working culture going in parallel for food starters (bread, ferments) | — | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L245 | applies: Prep 32 | skip: 0 -->
<a id="src-lsfm-med-build"></a>

##### Prep 32 §32.I — Medicine BUILD checklist (pre-crisis) [T]

###### Materials (no costs)

- Stockpile first: EML items by population need (Prep 12/23), IV fluids and sets, insulin, ORS sachets, antibiotics, analgesics (incl. opioids under Prep 19 control), vaccines given before sealing.
- Fluids: 0.1 g and kitchen scales; ORS salts + glucose in sealed bulk; still for distilled water; autoclave + pressure cooker (spare gaskets, gauges); chemical and biological indicators; glass bottles + closures; dry-heat oven reaching 250 °C; LAL kits (rotate).
- Microbiology: incubator; Petri dishes (glass, reusable) + agar + broth media; inoculating loops; spirit lamp; test organism + reference antibiotic standards; cork borers/cups for cup-plate assay; microscope + stains.
- Fermentation: penicillin strain (bank), shallow culture vessels, filters; pH meter.
- Antiseptics: fermenter, still with thermometer, alcoholmeter/hydrometer; glycerol and hydrogen peroxide stock for WHO formulation; dispensers.
- Culture bank: freeze-drier or vacuum desiccator; sterile water vials; sterile sand/silica tubes; labelled freezer space; second location.
- Records: batch record forms, culture register, retained-sample shelf.

###### Skills and training

- ≥ 2 people trained in aseptic technique, autoclave validation, sterility hold test and zone-of-inhibition assay (Prep 3 redundancy).
- Every adult: ORS mixing by weight; hand-rub use (≥ 60 s).
- Clinicians: subcutaneous fluid giving; allergy testing records; decision rules for using made products.
- Pre-seal drill: make one batch each of ORS, hand rub and sterile saline (not used), and pass all tests.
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
| Hand rub batch below strength | poor distillation or water uptake | re-distil or blend up; re-measure | LM-11 |
| Child with diarrhoea not improving on ORS | severe dehydration, ORS too salty | check weighing; subcutaneous or IV per clinician | LM-08, LM-10b |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST quarantine and trace every patient given a lot that caused a reaction | LM-30 | STRONG |
| 2 | MUST rebuild a lost culture only from a banked backup, never from an unknown isolate, and re-test potency | LM-03, LM-31 | PARTIAL |
| 3 | SHOULD rehearse batch-failure tabletop yearly (Crisis 22) | — | SPECULATIVE |
<!-- /src -->

## Gaps (medicine)

- No modern study found of small-scale penicillin production for patient use; verdict rests on 1940s history (PARTIAL) and arithmetic.
- Wainwright papers on crude penicillin use (Paine, PMIDs 3511336, 3543562): PMC PDFs blocked (Cloudflare); not quoted.
- Heatley 1944 and Moyer 1946 journal papers: no abstracts in PubMed; Moyer patent used instead.
- Methanol risk in home distillation: abstracts not read.
- Pyrogen proxies other than LAL (monocyte activation test, Gimenes 2024 PMID 39063086) not read.
- Vaccines: no source on small-scale production; only history (LM-28).
- WHO EML 24th list: landing page read; the full PDF item list was not parsed item-by-item — ranking above is by class.
- Honey for infants and willow for children: risks noted, not sourced this pass.

## Proposed bibliography rows (medicine)

| ID | Source | URL | Status | Strength | Notes |
|---|---|---|---|---|---|
| <a id="lm-01"></a>LM-01 | Moyer AJ 1948, "Method for production of penicillin", US Patent 2,442,141 (filed 1945-05-11, granted 1948-05-25) | https://patents.google.com/patent/US2442141A/en | 200 via WebFetch (curl 503 at recheck) | PARTIAL | wartime yield data |
| <a id="lm-02"></a>LM-02 | American Chemical Society (n.d.; page undated), "Discovery and Development of Penicillin", International Historic Chemical Landmark | https://www.acs.org/education/whatischemistry/landmarks/flemingpenicillin.html | 200 (full text via WebFetch; curl gets stub) | PARTIAL | |
| <a id="lm-03"></a>LM-03 | Gaynes R 2017, "The Discovery of Penicillin—New Insights After More Than 75 Years of Clinical Use", *Emerg Infect Dis* 23(5):849–53, DOI 10.3201/eid2305.161556 | https://wwwnc.cdc.gov/eid/article/23/5/16-1556_article | 200 | PARTIAL | |
| <a id="lm-04"></a>LM-04 | Elander RP 2003, "Industrial production of beta-lactam antibiotics", *Appl Microbiol Biotechnol* 61(5-6):385-92, DOI 10.1007/s00253-003-1274-y, PMID 12679848 | https://pubmed.ncbi.nlm.nih.gov/12679848/ | 200 | PARTIAL | |
| <a id="lm-05"></a>LM-05 | Shenoy ES, Macy E, Rowe T et al. 2019, "Evaluation and Management of Penicillin Allergy: A Review", *JAMA* 321(2):188-199, DOI 10.1001/jama.2018.19283, PMID 30644987 | https://pubmed.ncbi.nlm.nih.gov/30644987/ | 200 | STRONG | |
| <a id="lm-06"></a>LM-06 | World Health Organization 2025, "The selection and use of essential medicines, 2025: WHO Model List of Essential Medicines, 24th list" (5 Sep 2025) | https://www.who.int/publications/i/item/B09474 | 200 | STRONG | supersedes LG-12 list |
| <a id="lm-07"></a>LM-07 | Munos MK, Walker CL, Black RE 2010, "The effect of oral rehydration solution and recommended home fluids on diarrhoea mortality", *Int J Epidemiol* 39 Suppl 1(Suppl 1):i75-87, DOI 10.1093/ije/dyq025, PMID 20348131 | https://pubmed.ncbi.nlm.nih.gov/20348131/ | 200 | STRONG | |
| <a id="lm-08"></a>LM-08 | Hartling L, Bellemare S, Wiebe N et al. 2006, "Oral versus intravenous rehydration for treating dehydration due to gastroenteritis in children", *Cochrane Database Syst Rev* 2006(3):CD004390, DOI 10.1002/14651858.CD004390.pub2, PMID 16856044 | https://pubmed.ncbi.nlm.nih.gov/16856044/ | 200 | STRONG | |
| <a id="lm-09"></a>LM-09 | Hahn S, Kim S, Garner P 2002, "Reduced osmolarity oral rehydration solution for treating dehydration caused by acute diarrhoea in children", *Cochrane Database Syst Rev* (1):CD002847, DOI 10.1002/14651858.CD002847, PMID 11869639 | https://pubmed.ncbi.nlm.nih.gov/11869639/ | 200 | STRONG | |
| <a id="lm-10"></a>LM-10 | Suke SG, Chahande AD, Kasliwal RH et al. 2015, "Roxithromycin potency quantification in pharmaceutical preparation by applying a validated bioassay method and comparison with HPLC analysis", *Ann Pharm Fr* 73(5):340-50, DOI 10.1016/j.pharma.2015.04.007, PMID 26021576 | https://pubmed.ncbi.nlm.nih.gov/26021576/ | 200 | PARTIAL | |
| <a id="lm-10a"></a>LM-10a | Levine MM, Hughes TP, Black RE et al. 1980, "Variability of sodium and sucrose levels of simple sugar/salt oral rehydrations solutions prepared under optimal and field conditions", *J Pediatr* 97(2):324-7, DOI 10.1016/s0022-3476(80)80508-7, PMID 7400910 | https://pubmed.ncbi.nlm.nih.gov/7400910/ | 200 | PARTIAL | renumber at merge; ID kept as is (stable IDs; not renumbered) |
| <a id="lm-10b"></a>LM-10b | Nwoye LO, Uwagboe PE, Madubuko GU 1988, "Evaluation of home-made salt-sugar oral rehydration solution in a rural Nigerian population", *J Trop Med Hyg* 91(1):23-7, PMID 3346932 | https://pubmed.ncbi.nlm.nih.gov/3346932/ | 200 | PARTIAL | renumber at merge; ID kept as is (stable IDs; not renumbered) |
| <a id="lm-11"></a>LM-11 | Suchomel M, Kundi M, Pittet D et al. 2012, "Testing of the World Health Organization recommended formulations in their application as hygienic hand rubs and proposals for increased efficacy", *Am J Infect Control* 40(4):328-31, DOI 10.1016/j.ajic.2011.06.012, PMID 22134012 | https://pubmed.ncbi.nlm.nih.gov/22134012/ | 200 | PARTIAL | |
| <a id="lm-12"></a>LM-12 | Saito H, Tartari E, Garlasco J et al. 2026, "Global landscape of locally produced alcohol-based handrub in health care settings: a scoping review", *Antimicrob Resist Infect Control* 15(1), DOI 10.1186/s13756-026-01757-0, PMID 42106756 | https://pubmed.ncbi.nlm.nih.gov/42106756/ | 200 | PARTIAL | |
| <a id="lm-13"></a>LM-13 | Jull AB, Cullum N, Dumville JC et al. 2015, "Honey as a topical treatment for wounds", *Cochrane Database Syst Rev* 2015(3):CD005083, DOI 10.1002/14651858.CD005083.pub4, PMID 25742878 | https://pubmed.ncbi.nlm.nih.gov/25742878/ | 200 | STRONG | |
| <a id="lm-14"></a>LM-14 | Maki DG, Rhame FS, Mackel DC et al. 1976, "Nationwide epidemic of septicemia caused by contaminated intravenous products. I. Epidemiologic and clinical features", *Am J Med* 60(4):471-85, DOI 10.1016/0002-9343(76)90713-0, PMID 1274981 | https://pubmed.ncbi.nlm.nih.gov/1274981/ | 200 | STRONG | |
| <a id="lm-15"></a>LM-15 | Maki DG, Martin WT 1975, "Nationwide epidemic of septicemia caused by contaminated infusion products. IV. Growth of microbial pathogens in fluids for intravenous infusions", *J Infect Dis* 131(3):267-72, DOI 10.1093/infdis/131.3.267, PMID 236343 | https://pubmed.ncbi.nlm.nih.gov/236343/ | 200 | STRONG | |
| <a id="lm-16"></a>LM-16 | Oltean H, Robbins C, van Tulder MW et al. 2014, "Herbal medicine for low-back pain", *Cochrane Database Syst Rev* 2014(12):CD004504, DOI 10.1002/14651858.CD004504.pub4, PMID 25536022 | https://pubmed.ncbi.nlm.nih.gov/25536022/ | 200 | PARTIAL | |
| <a id="lm-18"></a>LM-18 | Danielsen MB, Andersen S, Worthington E et al. 2020, "Harms and Benefits of Subcutaneous Hydration in Older Patients: Systematic Review and Meta-Analysis", *J Am Geriatr Soc* 68(12):2937-2946, DOI 10.1111/jgs.16707, PMID 33411351 | https://pubmed.ncbi.nlm.nih.gov/33411351/ | 200 | PARTIAL | (LM-17 unused); LM-17 not assigned |
| <a id="lm-19"></a>LM-19 | Hecker W, Witthauer D, Staerk A 1994, "Validation of dry heat inactivation of bacterial endotoxins", *PDA J Pharm Sci Technol* 48(4):197-204, PMID 7804819 | https://pubmed.ncbi.nlm.nih.gov/7804819/ | 200 | PARTIAL | |
| <a id="lm-20"></a>LM-20 | Miyamoto T, Okano S, Kasai N 2009, "Inactivation of Escherichia coli endotoxin by soft hydrothermal processing", *Appl Environ Microbiol* 75(15):5058-63, DOI 10.1128/AEM.00122-09, PMID 19502435 | https://pubmed.ncbi.nlm.nih.gov/19502435/ | 200 | PARTIAL | |
| <a id="lm-21"></a>LM-21 | Shehab N, Brown MN, Kallen AJ et al. 2018, "U.S. Compounding Pharmacy-Related Outbreaks, 2001-2013: Public Health and Patient Safety Lessons Learned", *J Patient Saf* 14(3):164-173, DOI 10.1097/PTS.0000000000000188, PMID 26001553 | https://pubmed.ncbi.nlm.nih.gov/26001553/ | 200 | STRONG | |
| <a id="lm-22"></a>LM-22 | Powers D, Erickson S, Swortwood MJ 2018, "Quantification of Morphine, Codeine, and Thebaine in Home-Brewed Poppy Seed Tea by LC-MS/MS", *J Forensic Sci* 63(4):1229-1235, DOI 10.1111/1556-4029.13664, PMID 28973785 | https://pubmed.ncbi.nlm.nih.gov/28973785/ | 200 | PARTIAL | decision level only |
| <a id="lm-23"></a>LM-23 | Mueller MS, Runyambo N, Wagner I et al. 2004, "Randomized controlled trial of a traditional preparation of Artemisia annua L. (Annual Wormwood) in the treatment of malaria", *Trans R Soc Trop Med Hyg* 98(5):318-21, DOI 10.1016/j.trstmh.2003.09.001, PMID 15109558 | https://pubmed.ncbi.nlm.nih.gov/15109558/ | 200 | PARTIAL | |
| <a id="lm-24"></a>LM-24 | Usai M, Atzei AD, Marchetti M 2007, "Cardenolides content in wild Sardinian Digitalis purpurea L. populations", *Nat Prod Res* 21(9):798-804, DOI 10.1080/14786410701218291, PMID 17654283 | https://pubmed.ncbi.nlm.nih.gov/17654283/ | 200 | PARTIAL | |
| <a id="lm-25"></a>LM-25 | Iraci F, Herdeg C, Holzwarth M et al. 2023, "Of mixed vegetables and cardiac arrhythmias - Digitalis purpurea confused with Borago officinalis: A case series of accidental digitoxin intoxications", *J Cardiol Cases* 28(2):86-90, DOI 10.1016/j.jccase.2023.04.007, PMID 37521578 | https://pubmed.ncbi.nlm.nih.gov/37521578/ | 200 | PARTIAL | |
| <a id="lm-26"></a>LM-26 | Digitalis Investigation Group 1997, "The effect of digoxin on mortality and morbidity in patients with heart failure", *N Engl J Med* 336(8):525-33, DOI 10.1056/NEJM199702203360801, PMID 9036306 | https://pubmed.ncbi.nlm.nih.gov/9036306/ | 200 | STRONG | |
| <a id="lm-27"></a>LM-27 | Rosenfeld L 2002, "Insulin: discovery and controversy", *Clin Chem* 48(12):2270-88, PMID 12446492 | https://pubmed.ncbi.nlm.nih.gov/12446492/ | 200 | PARTIAL | |
| <a id="lm-28"></a>LM-28 | Berche P 2022, "Life and death of smallpox", *Presse Med* 51(3):104117, DOI 10.1016/j.lpm.2022.104117, PMID 35143880 | https://pubmed.ncbi.nlm.nih.gov/35143880/ | 200 | PARTIAL | |
| <a id="lm-29"></a>LM-29 | Balraj V, Sridharan G, John TJ 1990, "Sterilization of syringes and needles for immunization programmes using a pressure cooker", *J Trop Med Hyg* 93(2):119-20, PMID 2325192 | https://pubmed.ncbi.nlm.nih.gov/2325192/ | 200 | PARTIAL | |
| <a id="lm-30"></a>LM-30 | McCotter OZ, Smith RM, Westercamp M et al. 2015, "Update on Multistate Outbreak of Fungal Infections Associated with Contaminated Methylprednisolone Injections, 2012-2014", *MMWR Morb Mortal Wkly Rep* 64(42):1200-1, DOI 10.15585/mmwr.mm6442a4, PMID 26513534 | https://pubmed.ncbi.nlm.nih.gov/26513534/ | 200 | STRONG | |
| <a id="lm-31"></a>LM-31 | Qiangqiang Z, Jiajun W, Li L 1998, "Storage of fungi using sterile distilled water or lyophilization: comparison after 12 years", *Mycoses* 41(5-6):255-7, DOI 10.1111/j.1439-0507.1998.tb00334.x, PMID 9715643 | https://pubmed.ncbi.nlm.nih.gov/9715643/ | 200 | PARTIAL | |
| <a id="lm-32"></a>LM-32 | El Ghalid M, Chiarelli A, Brisse S et al. 2024, "Stability and Qualification of a Legacy Fungal Collection", *Biopreserv Biobank* 22(6):586-596, DOI 10.1089/bio.2023.0154, PMID 38686572 | https://pubmed.ncbi.nlm.nih.gov/38686572/ | 200 | PARTIAL | |
| <a id="lm-33"></a>LM-33 | Manni A, Ait-Ouakrim EH, Belkadi B et al. 2026, "Long-term preservation of bacteria in washed sterile sand: A 14-year study", *PLoS One* 21(1):e0340501, DOI 10.1371/journal.pone.0340501, PMID 41499478 | https://pubmed.ncbi.nlm.nih.gov/41499478/ | 200 | PARTIAL | |

*Also read, not given rows: Ligon 2004 (PMID 15175995), Quinn 2013 (PMID 22698031), Demain 1999 (PMID 10422578) — history overlaps LM-02/LM-03. Re-cited, not duplicated: NR-01, LG-11, LG-12, LG-13, NX-21, NX-22.*

## Proposed placement (medicine)

| Item | Chapter § | Tag |
|---|---|---|
| Penicillin verdict + defaults | Prep 32 new §32.A; Crisis 31 line "no home-made injectable unless §32.G passes" | [T/S] |
| Makeability table vs EML 24 | Prep 32 new §32.B (replaces tiebreak ranking) | [T/S] |
| ORS / fluids / SC route | Prep 32 new §32.C; Crisis 5 line (ORS first; SC fluids) | [E/T] |
| Hand rub, honey | Prep 32 new §32.D; Prep 10 hygiene cross-ref; Prep 18 bees | [E/T] |
| Plant medicines | Prep 32 new §32.E; Prep 19 (poppy governance); Prep 29 (no foxglove near food) | [T/S] |
| Insulin, vaccines | Prep 32 new §32.F; Prep 12 chronic-care + pre-seal vaccination line; Prep 13/selection honesty | [E/T/S] |
| QC without a lab | Prep 32 new §32.G; Prep 12 sterile capacity cross-ref | [T] |
| Culture bank | Prep 32 new §32.H; Prep 9 §9.G (food starters) | [T] |
| BUILD checklist | Prep 32 new §32.I; Prep 28 master checklist line | [T] |
| Monitoring + fault table | Crisis 31 new subsection; Crisis 5 and Crisis 6 lines (batch reaction trace) | [E/T] |

## Quote check

- Script check 2026-10-09: every quoted string in Evidence bullets (both files together: 124 quote segments, 0 unmatched) was found verbatim (whitespace/quote-mark normalised) in saved source text in the box scratch folder `/workspace/lsfm-src` (PubMed abstracts via E-utilities, BVAD and Wheeler PDF text, WebFetch captures of ACS, Moyer patent, LP365 mirror). Paraphrased numbers were spot-checked against the same files.
- Blocked: bioRxiv LP365 direct (429/timeout; read via exa.ai mirror + Europe PMC abstract); OUP BIOS-3 PDF (403 Cloudflare); PMC PDFs of Wainwright crude-penicillin papers (Cloudflare challenge); ACS page by curl (stub; WebFetch worked); CTAHR Kratky PDF (302; Acta Hortic abstract used); Google Patents by curl (503 at recheck; WebFetch worked); Kusuma 2020 LED abstract (absent in PubMed and Europe PMC).
