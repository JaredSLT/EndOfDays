# Research jot notes (4)
### Build before sealing — life-support research (P0-31)

#### From [`life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md)

<!-- src: life-support-food-medicine-2026-10-09-medicine.md L67 | applies: Prep 32; Prep 12 | skip: 0 -->
<a id="src-lsfm-med-eml"></a>

##### Prep 32 §32.B — Makeable-medicines list vs WHO EML (24th list, 2025) [T/S]

- **LM-06** WHO 2025, "The selection and use of essential medicines, 2025: WHO Model List of Essential Medicines, 24th list" (5 September 2025) — the reference list to rank against; supersedes the 23rd list cited at LG-12 — STRONG (as list)

| Rank | Item (EML class) | Habitat route | Main risk | Evidence | Label |
|---|---|---|---|---|---|
| EASY | Oral rehydration salts (ORS) | pre-weighed sachets only for [E]; people who can drink | wrong salt amount if someone mixes a batch | LM-07, LM-08, LM-09, LM-10a | STRONG |
| — | Alcohol hand rub | not an EASY or [E] distillation task; do not drink habitat ethanol; measure strength of alcohol already held | weak alcohol fails | LM-11, LM-12 | PARTIAL |
| EASY | Honey dressing (burns, wounds) | habitat bees (Prep 18) | infant botulism if eaten < 1 y (not checked here); allergy | LM-13 | STRONG (burns) |
| EASY | Boiled/filtered water for wound washing, non-sterile saline for irrigation | Prep 8 water + salt | not for injection | — | SPECULATIVE |
| MODERATE | Willow bark (salicin) for pain | grow Salix; dried bark | dose varies; bleeding, Reye risk in children (not checked here) | LM-16 | PARTIAL |
| MODERATE | Crude penicillin (topical) | surface culture | low potency; contamination | §32.A | PARTIAL |
| MODERATE | Ethanol 70% antiseptic for skin/surfaces | as hand rub | flammability | LM-11 | PARTIAL |
| HARD | Sterile water / saline for injection or subcutaneous fluid | no homemade injectable on a crew card | invisible contamination; pyrogens; septicaemia | LM-14, LM-15, LM-18, LM-19, LM-20, LM-21 | PARTIAL |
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
| 2 | MUST stock pre-weighed ORS sachets and be able to measure the strength of alcohol already held before sealing (trained, tested, recorded). Crude distillation is not an EASY or [E] task. Do not drink habitat ethanol | LM-07, LM-11 | PARTIAL |
| 3 | MUST NOT make or use AVOID rows as substitutes; stockpile the drug instead (artemisinin combination therapy if malaria risk exists; digoxin/diuretics) | LM-23, LM-24, LM-25 | PARTIAL |
| 4 | SHOULD extend stock with NR-01 shelf-life evidence and Prep 32 potency checks rather than production | NR-01 | PARTIAL |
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
| 3 | No homemade injectable on a crew card. Do not put an instrument temperature or time cycle on the crew card | LM-19, LM-20 | PARTIAL |
| 4 | MUST use chemical/biological indicators in every autoclave or pressure-cooker load | LM-29 | PARTIAL |
| 5 | SHOULD stock reference antibiotic standards + test organism for zone-of-inhibition potency assays; train ≥ 2 people | LM-10 | PARTIAL |
<!-- /src -->

