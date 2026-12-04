# Emergencies track B — Part 1: infectious outbreak, water contamination, foodborne outbreak (2026-10-09)

*Jot notes only. Research log; not chapter text. Parent file: [emergencies-B-biomedical-2026-10-09.md](../emergencies-B-biomedical-2026-10-09.md) (ranking, defaults summary, bibliography rows, placement). Tags [E]/[T]/[S] and MUST/SHOULD/MAY per [how to read](../../../00-front-matter/how-to-read.md). Every quote is verbatim from the PubMed abstract (or PMC full text where marked) and was checked by script. 'Existing' = already in the wiki; not repeated, only deepened.*

---

## B1. Infectious outbreak spreading through shared air

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L12 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b1-1"></a>

##### B1.1 What happens — infectious outbreak (shared air)

- **Mechanism.** One infectious person puts infectious particles into the shared air. Everyone breathing that air takes a dose. In a sealed habitat the same air is recirculated, so one case can reach every compartment on the same air loop.
  - Wells–Riley (named in EB2-04): risk of infection P = 1 − exp(−I·q·p·t / Q). I = infectors, q = infectious 'quanta' per hour, p = breathing rate, t = exposure time, Q = clean-air supply. The model is published method; the numbers below are an illustration only — **SPECULATIVE**.
  - Illustration (assumed numbers, not data): 1 infector, q = 10 quanta/h, p = 0.5 m³/h, t = 8 h, module 500 m³. Clean-air delivery 500 m³/h (1 air change/h equivalent) → dose 0.08 → P ≈ 7.7 %. At 2,000 m³/h (4 equivalent changes/h) → dose 0.02 → P ≈ 2 %. Lesson: risk falls in proportion to clean-air delivery per person.
  - **Sealed-habitat trap (SPECULATIVE, reasoned):** EB2-04 estimates the "rebreathed fraction" from CO₂, assuming outdoor air dilutes it. In a sealed habitat CO₂ is removed by scrubbers, not by dilution. Low CO₂ therefore does **not** mean clean air. Pathogen removal comes only from filtration, UV and surface die-off. Do not use CO₂ readings as an infection-risk gauge.
- **Evidence that shared recirculated air spreads disease:**
  - EB2-01 Riley 1978 (measles school): "The index case was a girl in second grade who produced 28 secondary cases in 14 different classrooms. Organisms recirculated by the ventilating system were strongly implicated." — PARTIAL (school, not sealed habitat; strong mechanism).
  - EB2-01: "the index case produced approximately 93 units of airborne infection (quanta) per minute" — one 'super-spreader' can seed a whole air loop.
  - EB2-02 Li 2007 (systematic review, 40 studies): "There is strong and sufficient evidence to demonstrate the association between ventilation, air movements in buildings and the transmission/spread of infectious diseases such as measles, tuberculosis, chickenpox, influenza, smallpox and SARS." — STRONG (association).
  - EB2-02: "There is insufficient data to specify and quantify the minimum ventilation requirements in hospitals, schools, offices, homes and isolation rooms" → minimum clean-air rate for a habitat = MISSION TIEBREAK.
  - EB2-03 Moser 1979 (airliner on ground, ventilation off 3 h, 54 people): "Within 72 hours, 72 per cent of the passengers became ill" and "The airplane ventilation system was inoperative during the delay and this may account for the high attack rate." — PARTIAL. **Habitat lesson:** a power or fan failure during an outbreak raises spread; outbreak = protect air-handling power (link Crisis 29 load-shed order).
- **Clean-air tools that worked:**
  - EB2-06 Escombe 2009 (TB ward, guinea-pig air sampling, 535 days): "35% (106/304) of guinea pigs in the control group developed TB infection, and this was reduced to 14% (43/303) by ionizers, and to 9.5% (29/307) by UV lights"; "UV lights prevented 70% of TB infection". Conclusion: "Provided there is adequate mixing of room air, upper-room UV light is an effective, low-cost intervention" — STRONG (real ward, measured infection).
  - EB2-05 Escombe 2007: open windows gave "median ventilation of 28 air changes/hour (ACH), more than double that of mechanically ventilated negative-pressure rooms ventilated at the 12 ACH"; Wells–Riley predicted "39% of susceptible individuals would become infected following 24 h of exposure" in mechanically ventilated rooms — PARTIAL (no outside air in a sealed habitat; the 12 ACH figure is the hospital reference point).
  - EB2-08 Lindsley 2021 (simulated room): two HEPA cleaners "reduced overall exposure to simulated exhaled aerosol particles by up to 65% without universal masking"; "universal masking reduced the combined mean aerosol concentration by 72%"; combined "by up to 90%"; "most effective when they were close to the aerosol source" — PARTIAL (simulation).
- **Silent spread (why symptom watch alone fails):**
  - EB2-11 Kasper 2020 (aircraft carrier, 4,779 crew): "1271 crew members (26.6% of the crew) tested positive"; "more than 1000 infections were identified within 5 weeks"; "76.9% (978 of 1271) had no symptoms at the time that they tested positive"; "Crew members who worked in confined spaces appeared more likely to become infected." — STRONG (whole-crew follow-up).
  - EB2-09 Mizumoto 2020 (Diamond Princess, 3,711 aboard): "The estimated asymptomatic proportion was 17.9%"; "Most infections occurred before the quarantine start." — PARTIAL (model).
  - Existing GO-25 (Rocklöv): isolation and quarantine prevented many cases; early evacuation would have been far better → already drives the 'smallest separate-air cohorts early' rule (P0-25f). Not repeated.
  - EB2-10 Moriarty 2020 (cruise ships): "more than 800 laboratory-confirmed cases among passengers and crew, including 10 deaths. Transmission occurred across multiple voyages" → infection persists in the closed system between "voyages"; cleaning and a gap are needed before re-use of a cohort space — PARTIAL.
- **Vaccination is not a wall:** EB2-12 Earhart 2001 (navy ship): outbreak "despite 95% of the crew's having been appropriately vaccinated"; "Virus isolated from ill crew members was antigenically distinct from the vaccination strain. With an attack rate of 42%" — PARTIAL. Pre-sealing vaccination (existing P0-31 rule) reduces but does not remove risk; strains drift.
- **Isolated populations lose immunity:**
  - EB2-15 Nygaard 2023 (1918–20 influenza, remote Sámi areas): "areas dominated by Sámi experienced 3-5 times higher mortality than the country's average"; "geographic isolation caused higher mortality among the elderly in the first and second waves, and among children in the first wave." — PARTIAL (historical; confounded by poverty, housing).
  - Existing GO-27/GO-28 (Antarctic colds after isolation; newcomers import colds). **Habitat lesson (SPECULATIVE extrapolation):** after years sealed, the population is immunologically naive. A pathogen arriving later (reopen, newcomer, a dormant agent) may hit every age group hard. Plan severity for all ages, not only the old.
- **Biosphere 2 health record (the only long sealed-habitat human record):**
  - EB2-13 Walford 1996: "Major medical problems encountered during the 2 yr included adaptation to a low-calorie (1800-2200 kcal.d-1 per person) but otherwise nutritionally adequate diet, with substantial weight loss (18% for men, 10% for women), and a declining oxygen atmosphere (down to 14.2%)." — PARTIAL (8 people). Infectious outbreak is **not** among the major problems the abstract names. With 8 people and no newcomers, absence of outbreaks is expected and does not prove sealed habitats are safe from them.
  - EB2-14 Lassinger 2004: a participant developed "an unusual gait disorder and progressive motor neuron disease after residing for 2 years within Biosphere 2"; authors "postulate that this unusual syndrome resulted from chronic hypoxia possibly coupled with carbon monoxide and nitrous oxide exposure" — SPECULATIVE (single case, causation unproven). Relevant to B6 (CO) and to life-support monitoring.
- **Warning signs.** Two or more people with fever, cough or vomiting within 72 h in the same air zone, work team, or meal group; a rise in sick-call numbers above the zone baseline; absenteeism from a shift. Asymptomatic share can be 18–77 % (EB2-09, EB2-11), so a cluster is always bigger than it looks.
- **Timeline to danger.** Influenza-like agents: most infections within 72 h of a shared exposure (EB2-03). Large crowded crew: >1,000 infections in 5 weeks (EB2-11). Incubation spread by pathogen: existing QE-10 (under 1 day to ~12.5 days). Medic team infected = care capacity collapses within the first week (SPECULATIVE).
<!-- /src -->

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L47 | applies: Crisis 6 | skip: 0 -->
<a id="src-eb-b1-2"></a>

