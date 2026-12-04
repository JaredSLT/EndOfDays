# Worksheet 1 — Carrying capacity (gas, crop, water)

| Input | Sourced value or range | ID | HABITAT |
|---|---|---|---|
| O2 at rest (sleep), reference 82 kg | 0.37 g/min; CO2 0.44 g/min | WK-01 | crew mass and duty |
| O2 at nominal awake | 0.59 g/min; CO2 0.69 g/min | WK-01 | same |
| O2 at aerobic work | 3.99 g/min; CO2 5.22 g/min | WK-01 | exercise minutes |
| O2 / CO2 per person-day, reference | 0.90 / 1.08 kg (Table 3-27); nominal balance 0.895 / 1.085 kg (Table 3-31) | WK-01, WK-02, LW-01 |  |
| 5th to 95th percentile person-day | O2 0.61–1.08 kg; CO2 0.74–1.31 kg | WK-01 | design toward the high end or the real crew |
| Drinking water | 2.00 kg/person-day (HIDH via BVAD); 2.59 kg measured at Devon Island | WK-02 | leaks, cooking, heat |
| Food-rehydration water | 0.50 kg/person-day | WK-02 | diet form |
| Extra drink in the exercise balance | 0.717 kg in the 3.217 kg potable total | WK-02 | exercise profile |
| Crop area analog | 1.35 m²/person salad only; 19.50 salad plus carbohydrate crops; 65.29 all listed ELS crops | WK-03 | lit area, yield, diet |
| Wheat edible biomass analog | 22.73 g/m²·day | WK-03 | light and CO2 |
| Element loss | 90–100 kg fertilizer salt per person-year to supply 2500 kcal; more than half of those nutrients might be recycled from inedible biomass; further losses to microbes, precipitation, and nitrogen gas | WK-04 | measured unrecovered fraction |

No rule change. The air chapter’s sizing toward the high percentile is already a tiebreak; these rows are the inputs, not a new ceiling.

### Worksheet 2 — Stockpile bridge, BOM × MTBF

Inputs to fill: part, duty cycle, MTBF with a source tag (estimate, flight, or vendor), λ, repair time, spares on hand, endurance target, risk target. Relation opened: λ = duty cycle / MTBF (WK-05). Numeric failure rates for life-critical spares: NOT FOUND in the BVAD pages read. Query: "NASA ECLSS ORU MTBF table open PDF Jones Lange Owens". Re-cited caution from Prep 23: flight MTBF is often worse than the preflight estimate, and a point MTBF is a naive input. HABITAT: every λ. No rule change.

### Worksheet 3 — Skill redundancy

Inputs: role, primary, secondary, trainee, last drill date, next drill date. Band labels already in the stub: MVP 8/16, Stable 50/100. No new numeric constant. HABITAT: names and dates. No rule change.

### Worksheet 4 — Quarantine window

Inputs: agent, incubation distribution, percentile chosen, accepted leak count, resulting window, test schedule, release reviewer. Opened example, not a default agent: SARS-CoV-2 median 5.1 days, 97.5th percentile 11.5 days, about 101 per 10,000 still symptomatic after 14 days (99th percentile of that estimate 482) (WK-06). Other agents: HABITAT, from that agent’s own distribution. No universal day count. No rule change.

### Worksheet 5 — Pedigree / Ne

Inputs, re-cited, not invented: census N; breeders by sex; family-size variance if the habitat measures it; Ne/N 0.25–0.75 for age-structured adults (FR-11); ΔF = 1/(2Ne) per generation (FR-04); generation length 26.9 ± 3.4 years (FR-10). The unequal-sex formula and the family-size-variance formula were NOT FOUND as an opened equation this pass. Query: "FAO in vivo conservation Ne = 4 Nm Nf family size variance formula PDF". HABITAT: the actual N, the sex counts, and the variance. Privacy gate stays. No rule change. See RQ4: horizons not newly confirmed.

### Worksheet 6 — Seed-bank viability

Inputs: accession, initial germination, storage class, predicted years to 85 percent of initial, monitoring interval, regeneration trigger, seeds per test. Opened: initial germination above 85 percent for most cultivated species; interval = one-third of the predicted drop to 85 percent of initial, and not longer than 40 years; if that time is unknown, 10 years (long-lived) or 5 years or less (short-lived) at −18 °C in a sealed container; regenerate below 85 percent of initial viability or when seed is below three sowings; about 200 seeds for the first test (WK-07). First test of a weak lot: the FAO technical note says 3–5 years. HABITAT: species and the Ellis–Roberts constants if used. No rule change. The Prep 17 tiebreak of a flat 5-year test is stricter than FAO’s 10-year long-lived default and looser than the 3–5 year weak-lot note; it is not rewritten here.

### Worksheet 7 — Volatile load (fermentation)

Inputs: substrate mass, batch volume, emission factor, processor capacity, measured cabin VOC. Emission factor: NOT FOUND on a page opened this session. Query: "EPA AP-42 OR IPCC ethanol fermentation CO2 kg per litre beer OR wine". Stoichiometry was not copied from memory. HABITAT: litres fermented and the air/water processor’s measured ethanol and CO2 capacity. No rule change.

### Worksheet 8 — Media inventory and migration

Inputs: copies, locations, media type, last fixity check, next migration. Re-cited from Prep 21 (not a new ISO open): processed silver-gelatin microfilm on polyester, life-expectancy 500 years at 21 °C and 50 percent RH if residual thiosulfate is at or below 0.014 g/m² (ISO 18901); seal and laminate life unproven after about 3 years of real-time pouch data. NOT FOUND this pass: a re-opened ISO page. Query: "ISO 18901 LE-500 residual thiosulfate 0.014 preview". HABITAT: the copy map. No rule change.

### Worksheet 9 — Protected roster (duty, medical exercise, leisure)

Inputs: person, duty line, medical-exercise line, protected leisure line, pause, payback. Play or leisure dose in minutes: NOT FOUND (WK-15 is 150 minutes per week of adult moderate activity, and it names play as one way to be active, without a play quota). Query: "WHO guidelines physical activity children under 5 minutes play not screen". HABITAT: the protected hours the charter actually rosters. No rule change.

### Worksheet 10 — Deadlock tree and emergency declaration

Inputs: trigger, scope, who declares, start time, sunset, reviewer, renewal count. No numeric renewal cap was opened (RQ5). The 6-seat tie stays open (RQ8). HABITAT: the form. No rule change.

### Worksheet 11 — Disposition directive and exclusion checklist

Inputs: witnessed directive, method, timing, ritual materials, nutrient opt-in or opt-out (default opt-out), exclusion flags. Exclusion flags from opened law: embalmed, prion, Ebola, TB, radioisotope, any further condition the health role lists, and "suspected" counts (WK-10). Test-and-release limits if a process is ever used: WK-11. Food-crop use stays off (WK-10). HABITAT: the witness names. No rule change.

### Worksheet 12 — Cache desiccant

Inputs: barrier area, rigid volume if metal, dunnage mass by type, units of MIL-D-3464 desiccant, indicator reading, reactivation temperature and hours and cycle count, next inspection. Opened coefficients: Formula I U = CA + X1D + X2D + X3D + X4D; Formula II U = KV + the same; X1 8.0, X2 3.6, X3 2.0, X4 0.5; D in pounds; K = 1.2 per cubic foot; C = 0.011 per square inch or 1.6 per square foot; K = 0.0007 per cubic inch; indicator MS20003; bag sized for two reseals; desiccant MIL-D-3464 (WK-08). Inspection interval: HABITAT. Precedent only, not a mandate. No rule change.

### Worksheet 13 — Child play zone and time

Inputs: space type, child-directed minutes, adult support, peer access, screen minutes. Target dose: NOT FOUND (WK-15). The stub’s "no target dose" stands. HABITAT: the log. No rule change.

### Worksheet 14 — Review-options matrix

Inputs: option R1–R15, band size, whether outsiders are required, time cost, failure mode, option chosen. No new size threshold (RQ6). HABITAT: the chosen row. No rule change.

### Worksheet 15 — Cache re-pack

Inputs: pack date, barrier spec, ageing basis, indicator history, re-pack due. Re-cited: no multi-decade real-time seal life; about 3 years is the longest pouch run logged in Prep 21. Interval: HABITAT. No rule change.

### Worksheet 16 — Disposal-law pattern checklist

Inputs: who decides, minimum hold, maximum hold, approved place, register of where remains went, consent, emergency trigger, reviewer, per-tradition red lines. Opened constants that can be copied as precedent options, not as a code: suspect-or-known exclusion list (WK-10); metal and pathogen release table (WK-11); hold from about 4 hours to about 3.5–4 days inside one Buddhist page (WK-12); 15-year grave then smaller reburial where burial is required (WK-13); refrigerate or temporary burial, and do not rush a mass grave for epidemic fear after ordinary deaths (WK-09). Food-chain opt-in is not a line this checklist turns on. HABITAT: the charter’s own order. No rule change.

---

## Rule-change scan

No sourced outcome in this pass reverses a settled default or supplies a number the charter was missing in a way that forces a new rule. Food-crop use remains unsupported. Companion gates stay. Task competence stays. The genetic unit stays the network. The 6-seat tie stays open. Worksheet numbers are analogs and blanks, not a new hull.

WAVE_STATUS: DONE
