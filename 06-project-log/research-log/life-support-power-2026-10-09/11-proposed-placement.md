# Proposed placement
| Finding / defaults | Volume → chapter → section |
|---|---|
| LB-1…LB-6, load worksheet §2.3, electrolysis and food-light arithmetic | Prep 6 → **new §6.6 Load budget per person** |
| Generation table §3.1, G-1…G-12 | Prep 6 → §6.1–6.2 (expand) + **new §6.7 Generation options compared** |
| G-1 (no combustion on habitat air) | Prep 6 §6.7 **and** Prep 7 (air) cross-reference **and** Crisis 2 (fire/atmosphere) |
| Storage table §4.1, compartment §4.3, S-1…S-12 | Prep 6 → **new §6.8 Storage and battery compartment** |
| Battery gas/fire response (FT-3 gas branch) | Crisis 2 → fire/toxic-atmosphere section; Crisis 29 → **new §29.6** |
| Distribution §5, D-1…D-10 | Prep 6 → **new §6.9 Distribution and protection** |
| Burn-in and design rules §6.1 | Prep 6 → **new §6.10 Build and commissioning** |
| Spares §6.2, tools §6.3 | Prep 6 → **new §6.11** + Prep 5 BOM (power section, materials only) |
| Documentation §6.4 | Prep 6 §6.11 + Prep 33 (records / ageing assets) |
| Roles and skills §6.5 | Prep 6 → **new §6.12** + Prep 22 (training) + Prep 3 (roles) |
| Monitoring and PM §7.1–7.2 | Crisis 29 → **new §29.5 Watch routine and PM**; Prep 6 §6.5 (extends 6.5-2) |
| Fault trees FT-1…FT-6 | Crisis 29 → **new §29.7 Fault trees**; Crisis 3 §3.3 (power casualty: FT-1 summary) |
| Swap vs repair §7.4 | Crisis 29 → **new §29.8** |
| Degraded-mode ladder §7.5 | Crisis 29 → §29.1 (extends C29-1) + Prep 6 degrade tiers |
| Rebuild from scrap §7.6 | Prep 31 (manufacturing/repair) + Crisis 29 → **new §29.9** |
| Maintainer safety §8, E-1…E-6 | Prep 6 §6.4 (extends age gate) + Prep 22 + Crisis 3 (electrical injury first-aid cross-reference) |
| Heat pumps (G-10) | Prep 11 (thermal) cross-reference |
| Crop-light load (LB-3), LED driver spares | Prep 9 (food production) cross-reference |
| Biogas (G-6), H₂S | Prep 10 (waste) cross-reference |
| Tiebreaks §9 | 04-decisions/tiebreaks.md (proposed rows) |
| Gaps §10 | Home.md gap list / phase backlog |
- Chapter numbers follow the current Home.md map; re-map if the book structure changes.

---

## Quote check
- Script: `/workspace/lp-src/qcheck.py` (outside the wiki). For every double-quoted string in §1–§11, it checks each `...`-separated segment against the cached text of the LP source(s) cited on that line or bullet. Normalisation: whitespace, line-break hyphenation, curly vs straight quotes, ligatures.
- Run 2026-10-09 (America/Toronto): **99 pass · 3 flagged**. All 3 were resolved by manual inspection:
  - LP-09 Golubkov: the text matches, but PDF extraction dropped the degree glyph ("195  C" in the extracted text). Verbatim in the article → **manual pass**.
  - LP-12 Sandia poster: the source breaks "long-" / "term" across a line, so the extracted text reads "longterm". Verbatim as printed → **manual pass**.
  - "Comprehensive Review of Major Fires" (§11): a document title in the blocked-sources table, not a source quote → **n/a**.
- Verbatim fixes made during the check:
  - ISS "3.95 V/cell End of Charge Voltage" and "10 year (60,000 cycles) life" were first attributed to LP-18; the check found them in LP-17. Moved, and LP-18 now quotes its own "Batteries being operated at EOCV of 3.95V".
  - The BVAD "keep alive" quote now uses the source's curly inner quotes.
- Paraphrased only, not quoted: LP-07 (IEA 2017), LP-13 numeric table values, LP-49 mortality figures, LP-47 score changes (verified in the abstract: procedure score "8% to 33%", programme score "55% to 76%").
