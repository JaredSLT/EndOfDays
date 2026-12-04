# Proposed placement

| Item | Chapter § | Tag |
|---|---|---|
| Water budget per person + defaults | Prep 8 new §8.A | [E/T] |
| Treatment chain table + defaults | Prep 8 new §8.B (extends existing dual-string rule) | [T/S] |
| Potability targets, test kit | Prep 8 new §8.C; Prep 28 checklist line | [E/T] |
| Loop closure %, loss list, make-up | Prep 8 new §8.D; Prep 23 reserves cross-ref (water reserve sizing) | [T/S] |
| Humidity/condensate/crop water load | Prep 8 new §8.E; Prep 7 cross-ref; Prep 9 (food) crop area cross-ref; Prep 10 mould (TH-21) | [T] |
| Water BUILD checklist | Prep 8 new §8.F; Prep 28 master checklist; Prep 33 (skills) | [T] |
| Water OPERATE/FIX: schedule, fault tree, decision levels, degraded modes, rebuild | Crisis 3 new subsection; Crisis 6 (contamination) line; Crisis 29 power-shed line | [E/T/S] |
| O2/CO2 rates and ranges incl. CO2-cognition critique | Prep 7 new §7.A (extends §7.1–7.2) | [E/T] |
| O2 source comparison, candle rules | Prep 7 new §7.B; Crisis 2 §2.1 fire line | [T/S] |
| CO2 removal comparison, lime fallback | Prep 7 new §7.C | [T/S] |
| Sabatier/Bosch arithmetic | Prep 7 new §7.D; Prep 6 power cross-ref | [S] |
| Trace contaminants, SMAC precedent, offgassing bake-out | Prep 7 new §7.E; Prep 4 (layout/materials) line; Prep 5 (construction materials) line | [T/S] |
| Fire + O2-generator hazards | Prep 7 new §7.F; Crisis 2 §2.1 | [E/T] |
| Pressure and leaks | Prep 7 new §7.G; LG-09 cross-ref | [T] |
| Air BUILD checklist | Prep 7 new §7.H; Prep 28; Prep 33 | [T] |
| Air OPERATE/FIX: intervals, CO2 and O2 fault trees, degraded modes, rebuild | Crisis 3 new subsection; Crisis 29 power-shed ordering | [E/T/S] |
| Waste quantities | Prep 10 new §10.A | [E/T] |
| Waste treatment comparison with die-off times | Prep 10 new §10.B; Prep 30 (nutrient return) cross-ref | [T/S] |
| Waste gas hazards, confined-space rule | Prep 10 new §10.C; Prep 7 TCC cross-ref; Crisis 3 casualty (H2S rescue) line | [E/T] |
| Multi-barrier reuse on crops | Prep 10 new §10.D; Prep 30 §30.x; Prep 9 (food) cross-ref | [E/T] |
| Waste BUILD checklist | Prep 10 new §10.E; Prep 28; Prep 12 (tetanus immunisation) line | [T] |
| Waste OPERATE/FIX | Crisis 3 / Crisis 6 new subsection; Crisis 30 (outbreak surge) line | [E/T] |
| Reliability (MTBF ~42 days; common-cause; verify spares) | Prep 11 (maintenance/spares) or Prep 31 (reliability) cross-ref lines; Prep 23 spares | [T/S] |

## Quote check

- Script check 2026-10-09 (`/workspace/lsdraft/qcheck.py`): every quoted string in Evidence bullets of the three split files (198 quote segments, 0 unmatched) was found verbatim (case, whitespace, punctuation and dash/quote-mark normalised) in saved source text in the box scratch folder `/workspace/ls-src` (NTRS PDFs via pdftotext, PubMed abstracts via NCBI E-utilities, WHO IRIS PDFs via the IRIS bitstream API, web pages via curl/WebFetch). WHO 2006 Vol 4 is a scanned PDF and was OCR'd with tesseract; its quotes were checked against the OCR text and only clean passages were quoted.
- Not quote-verified: LA-19 (LLIS page script-rendered); LA-27 (Apollo 13 OCR unreadable — title-level only). Own arithmetic is marked SPECULATIVE and is not a quote.

## Blocked or partial sources

- NASA LLIS lesson 1143: page returns 200 but content is script-rendered (no text via curl, WebFetch or the /api path); spaceref mirror returns 410; Wayback 403 → LA-19 kept as unverified precedent; substance carried by LA-18 (NESC) and LA-28.
- NIOSH Pocket Guide pages (H2S, CO, NH3, ozone): 403 to box curl; H2S read via WebFetch (saved); CO, NH3, ozone not read.
- BBC HMS Tireless page: fetch hung (not used; MoD + Glasgow sources used instead).
- NTRS abstract-only records: CDRA 2013 status, UPA precipitation 2017, CHX 2013 (LW-18 abstract used), ECLSS 2013, microbial anomalies 2010.
- WHO IRIS handle/bitstream web URLs return HTML/403; IRIS REST API bitstream URLs work (used in LW-07, LX-11).
- Apollo 13 LiOH test document (NTRS 19720021432): scan OCR unreadable.

## Remaining gaps (all three systems)

- Energy per litre for VCD, RO and simple stills, and heat-drying energy per kg faeces — no source read; Prep 6 power budget lines still open.
- No sourced upper O2 % limit at normal pressure for fire; no hypoxic fire-prevention evidence found.
- Long-run (≥ 1 year) water-only closure % for a bioregenerative system not found (LP365 gives whole-system ">98%" only); MELiSSA has no crewed water figure (rats).
- Algae O2 per m², field-made ceramic filter LRV, helminth-egg field testing, ozone hazard from UV/ionisers, silver drinking-water health limits — not read.
- Chemistry quantities (LiOH, lime, chlorate, Sabatier/Bosch, CH4 accumulation) are own stoichiometry, labelled SPECULATIVE.
