# From [`life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md) (2)
##### Prep 8 §8.B — Treatment chains compared [T/S]

###### Evidence

- **LW-07** WHO GDWQ 4th ed. incl. 1st+2nd addenda 2022 (guideline, Table 7.8 household treatment, baseline / maximum log reduction): free chlorine bacteria 3/6, viruses 3/6, Cryptosporidium 0/1; ceramic/carbon block filters bacteria 2/6, viruses 1/4, protozoa 4/6; membrane filtration baseline MF / UF-NF-RO: bacteria 2 / 3, viruses 0 / 3, protozoa 2 / 3; maximum MF / UF-NF-RO: bacteria 4 / 6, viruses 4 / 6, protozoa 6 / 6 ("Varies with membrane pore size"); intermittent slow sand bacteria 1/3, viruses 0.5/2, protozoa 2/4; SODIS bacteria 3/5+, viruses 2/4+, protozoa 2/4+; UV lamps bacteria 3/5+, viruses 2/5+, protozoa 3/5+; boiling bacteria 6/9+; sedimentation 0/0.5; flocculation + disinfection bacteria 7/9, viruses 4.5/6, protozoa 3/5 → no single household step covers all three pathogen groups at high LRV except boiling and good membranes — PRECEDENT (WHO evidence synthesis; numbers PARTIAL)
- **LW-07** GDWQ Table 7.7: chlorine "not effective against Cryptosporidium oocysts"; "turbidity should be kept below 1 NTU to support effective disinfection"; UV protozoa 4 log at "< 1–60 mJ/cm2" → chlorine-only chain leaves the protozoa gap; turbidity removal comes before any disinfectant — PARTIAL
- **LW-07** GDWQ: "dose with free chlorine at about 2 mg/l to clear water (< 10 nephelometric turbid- ity units [NTU]) and twice that (4 mg/l) to turbid water (> 10 NTU)"; "free chlorine residual of 0.2 mg/l in stored household water treated by chlorination" — PRECEDENT
- **LW-07** GDWQ: iodine "is generally not recommended for extended use unless the residual concentrations are controlled" — PRECEDENT
- **LW-08** Georgitis 1993 (n=14 trial, 7 days): "32 mg free iodine" daily → TSH "(122%)" rise; "One week of daily exposure to the iodine load from four tetraglycine hydroperiodide water-purification tablets causes mild impairment of thyroid function in humans." → iodine tablets = short emergency only; ISS-style iodine needs removal before drinking — PARTIAL
- **LW-07** GDWQ (boiling): "The recommended procedure for water treatment is to raise the temperature so that a rolling boil is achieved" → highest-LRV, simplest fallback; costs fuel/power — PRECEDENT / PARTIAL
- **LW-09** Hijnen 2006 (review): "The most UV-resistant organisms are viruses, specifically Adenoviruses, and bacterial spores."; bacteria and protozoa "<20 mJ/cm(2) for an MIC of 3 log" → UV dose must be set by viruses, not bacteria — STRONG (review of dose data)
- **LW-10** Wolf 2022 Lancet (meta-analysis, LMIC children): POU "filtration (n=23 studies; RR 0·50 [95% CI 0·41-0·60]), solar treatment (n=13; 0·63 [0·50-0·80]), and chlorination (n=25; 0·66 [0·56-0·77])" → filtration at point of use gave the biggest diarrhoea cut — STRONG
- **LW-11** Young-Rojanschi 2014 (bench columns): continuous vs intermittent biosand "Escherichia coli (3.71 log10 versus 1.67 log10), bacteriophage MS2 (2.25 log10 versus 0.85 log10)" → run sand filters continuously — PARTIAL
- **LW-12** Elliott 2015 (bench): schmutzdecke growth gives "E. coli reductions of up to 5-log10"; "virus reductions were modest and did not meet the 5- or 3-log10 World Health Organization performance targets" → sand alone is not a virus barrier — PARTIAL
- **LW-15** Tobin 1981 (lab + field): carbon filters "Standard plate count bacteria in the effluent increased steadily with time for 3 weeks"; "Pseudomonas aeruginosa was recovered from the effluents of all filters" → carbon goes BEFORE the disinfectant, never last — PARTIAL
- **LW-16** Su 2009 (lab): "Low flow rate, long stagnation period and high filter temperature were found favorable for bacterial growth inside." — PARTIAL
- **LW-02** Williamson, Wilson et al. 2023 (ISS WRS status, operating history): UPA "designed to recover 85% of the water content from the pretreated urine, though issues with urine quality encountered in 2009 required the recovery to be dropped to 75%"; catalytic reactor "limited to approximately a two year life due to leaking elastomer o-rings" → even the best-engineered chain lives on seals and pretreat chemistry — PARTIAL
- **LW-06** Carter, Wilson, Orozco 2012 (ISS WRS status): DA failure root cause "precipitation of calcium sulfate in the urine brine"; "Calcium is present in the urine primarily due to bone loss from the crew, whereas sulfate is present primarily due to the use of sulfuric acid in the urine pretr[eatment]" (quote cut at source line) → recovery % must be set by brine chemistry, not ambition — PARTIAL
- **LW-19** Perry & Kayatin 2017 (ISS siloxane fate): siloxanes "arise from diverse, pervasive sources aboard crewed spacecraft ranging from materials offgassing to volatilization from personal care products"; degradation products "such as dimethylsilanediol (DMSD) are highly soluble in water leading to a unique load challenge for water purification processes" → what you put in the AIR ends up in the WATER — PARTIAL

###### Chain comparison (own synthesis from LW-07/09/10/11/12/15, SPECULATIVE ranking)

| Chain | Covers | Consumables | Energy | Main failure | Repairable sealed? |
|---|---|---|---|---|---|
| A. Settle → slow/biosand filter → chlorine (residual ≥ 0.2 mg/L) | bacteria, protozoa (partial), viruses (by Cl) | sand (reusable), hypochlorite or salt for electrochlorination | ~none (gravity) / low (electrolyser) | Cryptosporidium passes Cl; sand ripening weeks; intermittent use halves LRV | YES: sand, gravel, barrels; Cl from salt electrolysis [S] |
| B. Pre-filter → ceramic/hollow-fibre UF → UV | bacteria, protozoa, viruses (UV dose by virus) | cartridges, UV lamps, O-rings | low (UV ~W scale per L/min) | fibre breach (silent), lamp age/sleeve fouling, no residual | PARTIAL: spares only; integrity test needed |
| C. RO → UV/Cl residual | all three + dissolved chemicals | RO membranes, pre-filters, antiscalant | medium-high (pump) | scaling/fouling; high reject water | NO: membranes cannot be made locally |
| D. Distillation (vapour compression or simple still) → polish (carbon/ion exchange) → residual | all (boiling-level) + salts | heat or compressor parts; carbon | high (heat) / medium (VCD) | carry-over, scale, volatile organics pass with vapour | PARTIAL: simple stills buildable; VCD not |
| E. Boil (fallback) | all three (6/9+) | fuel/power | high | recontamination after boiling; no residual | YES |
| ISS-type (urine → VCD; condensate+distillate → MF beds → catalytic oxidation → iodine/silver) | all + organics | MF beds, catalyst, pretreat chemicals, seals | high | seals, pumps, brine scaling, TOC breakthrough | NO without spares (LW-02, LA-25) |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST run two dissimilar strings (Prep 8 rule) where string 1 = buildable/repairable (Chain A or D-simple) and string 2 = high-LRV spares-based (Chain B or C) | LW-07, LW-10, Prep 8 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST put turbidity removal (settle/filter) before any disinfectant; target < 1 NTU, never disinfect > 5 NTU without raising dose | LW-07 | PRECEDENT / PARTIAL |
| 3 | MUST NOT rely on chlorine alone for protozoa — pair it with a ≤ 1 µm filter, UV or boiling | LW-07 | PARTIAL |
| 4 | MUST set UV dose for viruses (≥ 40 mJ/cm² class; adenovirus most resistant) not for bacteria | LW-09, LW-07 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 5 | MUST place carbon before, not after, the final disinfectant; replace or heat-sanitise carbon on a schedule | LW-15, LW-16 | PARTIAL |
| 6 | MUST NOT use iodine as the long-term drinking disinfectant; iodine tablets = ≤ 1-week emergency; if iodine/silver is used in storage, measure it | LW-07, LW-08 | PARTIAL |
| 7 | SHOULD run sand filters continuously (recirculate if demand is intermittent) | LW-11 | PARTIAL |
| 8 | SHOULD keep a residual (Cl ≥ 0.2 mg/L, or silver measured) in all stored drinking water | LW-07, LW-17 | PRECEDENT |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-water.md L95 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-potability"></a>

