# Life support — WATER: build and fix jot notes (2026-10-09)

*Jot notes. Task t20u ("bare essentials … how to build a system pre-crisis and how to fix the system when you're sealed in"), water track. Index and shared sections (bibliography rows, placement, quote check, blocked sources): [`life-support-water-air-waste-2026-10-09.md`](../life-support-water-air-waste-2026-10-09.md). Companion files: [`-air`](../life-support-water-air-waste-2026-10-09-air.md), [`-waste`](../life-support-water-air-waste-2026-10-09-waste.md). Outcome evidence only for MUST/SHOULD/MAY; laws, codes, WHO guideline values, NASA SMAC / NASA-STD-3001 / ISS specs = PRECEDENT ONLY (checklist, not proof). Labels per [how-to-read](../../../00-front-matter/how-to-read.md): STRONG / PARTIAL / SPECULATIVE; depth [E] everyone, [T] technician, [S] specialist; MISSION TIEBREAK = survival + health and wellbeing, cautious end of range. Section blocks copied verbatim into the chapters named in each src marker on 2026-10-09 (user decision [P0-31](../../../04-decisions/register.md#p0-31)); conflicts resolved P0-31a–k.*

*Existing rules linked, not repeated: Prep 8 (dual dissimilar treatment strings; E14 ≥ 5.3 L/person/day drinking target; 20 L/p/d emergency floor; ~50 L/p/d planning figure — EB-27); Prep 10 (TH-20, TH-21); Crisis 3 (life-support casualty procedures).*

## Placement summary

- Prep 8 §8.A — Water budget per person (drinking, food, hygiene, crops, O2 electrolysis) [E/T] (new section)
- Prep 8 §8.B — Treatment chains compared (LRV, consumables, energy, failure modes, repairability) [T/S] (new section)
- Prep 8 §8.C — Potability targets and field tests [E/T] (new section)
- Prep 8 §8.D — Closing the loop: what % is achievable, where water is lost, how to make it up [T/S] (new section)
- Prep 8 §8.E — Humidity, condensate and the crop water load [T] (new section; Prep 7 cross-ref)
- Prep 8 §8.F — Water BUILD checklist (materials, spares, test kits, tools, skills) [T] (new section; Prep 28 master checklist line)
- Crisis 3 §3.x / Crisis 6 — Water OPERATE and FIX: monitoring, intervals, fault trees, degraded modes, rebuild from local materials [E/T/S] (new subsection)
- Crisis 29 — Water treatment in power-shed tiers (line) [T]
- Prep 6 — Water-system power line (cross-ref) [S]

## Section jot notes

<!-- src: life-support-water-air-waste-2026-10-09-water.md L24 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-budget"></a>

##### Prep 8 §8.A — Water budget per person [E/T]

###### Evidence

- **LW-01** Ewert, Chen, Powell 2022 (NASA BVAD Rev2, design reference, Table 3-31, per crew member per day): potable water content 3.217 kg; water in food 0.760 kg; metabolic water 0.490 kg; out: respiration + perspiration water 2.946 kg; urine water 1.420 kg; faecal water 0.101 kg → body alone turns over ~4.5 kg/d; ~3.2 kg must be drunk or added to food — PARTIAL
- **LW-01** BVAD Table 4-20 (water use): drinking 2.00, food rehydration 0.50; ISS total 5.38 kg/CM-d; Mature Planetary Base total 9.12 kg/CM-d incl. hygiene 6.62 (shower 1.08, laundry 1.1, dish wash 3.54) → hygiene is the biggest and most elastic slice — PARTIAL
- **LW-01** BVAD Table 4-91 (crop water uptake / transpiration, kg/m²·d): wheat 11.79, white potato 4.00, soybean 4.70, rice 3.43, lettuce 2.10 → crops move far more water than people, but almost all of it comes back as humidity (see §8.E) — PARTIAL
- **EB-27** (existing) WHO Howard 2020 — keep existing Prep 8 numbers (20 L emergency floor, ~50 L planning) as the habitat default; BVAD 9.12 kg shows what a disciplined crew with recycling can live on — PARTIAL
- Own arithmetic (SPECULATIVE): OGA-type electrolysis splits water for O2: 0.895 kg O2/person/d ÷ (16/18) ≈ 1.0 kg water/person/d consumed by an electrolyser (returned only if CO2 is reduced, see -air Sabatier/Bosch)

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST budget ≥ 5.3 L/person/day accessible potable water for drinking + food (EB-27: supply should meet all hydration needs, including water taken via food; set by the highest-need group); more in heat or strenuous work. BVAD 3.217 kg (≈ 3.5 L with margin) is a sedentary, temperate-cabin mass-balance mean: use it only to size average loop throughput, never as a ration or floor (*revised P0-31a 2026-10-09; prior text in struck-text history*) | EB-27, LW-01, Prep 8 | PARTIAL |
| 2 | MUST size total domestic loop at ≥ 50 L/person/day planning (Prep 8), with a written step-down to 20 L (hygiene cut first, then laundry, then dish) | EB-27, LW-01 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 3 | MUST add ~1 L/person/day feed water for electrolytic O2 if O2 comes from water and CO2 is not reduced | LW-01 (arithmetic) | SPECULATIVE |
| 4 | MUST size crop water as a separate loop (kg/m²·d × area) and its condensate capacity separately from crew humidity | LW-01 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-water.md L47 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-chains"></a>

##### Prep 8 §8.B — Treatment chains compared [T/S]

