# Life support — basic medicine production: build and fix jot notes (2026-10-09)

*Jot notes. Task t20u, medicine track. Companion file: [`life-support-food-medicine-2026-10-09-food.md`](../life-support-food-medicine-2026-10-09-food.md). Process and decision level only: no step-by-step synthesis or extraction of controlled or dangerous substances. Outcome evidence only for MUST/SHOULD/MAY; pharmacopoeia, FDA, USP and Ph. Eur. figures = precedent only. Labels per [how-to-read](../../../00-front-matter/how-to-read.md). Standing decisions P0-29 apply (survival + health and wellbeing; cautious end; jot notes). Quote check: see footer. Section blocks copied verbatim into the chapters named in each src marker on 2026-10-09 (user decision [P0-31](../../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a–k.*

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

