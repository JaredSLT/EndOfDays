# Phase 3 Gap-Fill — Stockpile BOM × MTBF Method (U3 / P0-11) (2)
##### 3. Method notes — how to compute without universal numbers
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L73 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l73"></a>

###### 3.1 Separate three failure modes

| Mode | Driver | Bridge tag | Example |
|---|---|---|---|
| **A. Random hardware failure** | λ (failures/unit time), repair time T_repair, spares n | Mostly C12 parts; E90 if failure kills loop | Fan motor, pump, sensor |
| **B. Life-limited consumable burn** | Use rate × duty cycle × calendar | C12 primary | Filters, scrubber media, UV lamps, cal gas, gloves |
| **C. Cascade / total-loss** | Loop unavailable for duration D_loss | **E90** rations + process spares | Atmosphere scrubber both strings down; crop failure |

**MUST** size E90 from **C**, not from civic go-bag days.  
**MUST** size C12 from **A+B** with local λ and use rates.
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L84 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l84"></a>

###### 3.2 Core fields (metric worksheet stub)

Populate per SKU / ORU-equivalent. Empty cells OK until measured.

| Field ID | Field | Unit | Notes |
|---|---|---|---|
| S01 | Habitat ID / envelope | — | |
| S02 | Headcount N | persons | Measured roster |
| S03 | Function string | text | AIR / WATER / POWER / MED / FOOD |
| S04 | Item ID | text | Local annex ID |
| S05 | Item description | text | |
| S06 | Redundancy class | A / B dissimilar / none | P0-19 |
| S07 | Qty installed Q_inst | ea | |
| S08 | Duty cycle d | 0–1 | Fraction of time powered/used |
| S09 | MTBF (or life limit) | h or d | **Source required**; mark EST vs FLIGHT vs VENDOR |
| S10 | Failure rate λ | 1/h or 1/d | λ = 1/MTBF if constant-rate model |
| S11 | λ uncertainty flag | LOW / MED / HIGH | Default HIGH if no ops data |
| S12 | Mean repair time T_repair | h | Incl. diagnose + R&R + checkout |
| S13 | Max acceptable downtime T_max | h | Survival / mission limit for that function |
| S14 | Consumable use rate u | unit/d | Filters, media, reagents |
| S15 | E90 contribution? | Y/N | Counts toward total-loss window |
| S16 | C12 contribution? | Y/N | Counts toward 1-year bridge |
| S17 | Spares on hand n_spare | ea | |
| S18 | Consumable stock Q_stock | unit | |
| S19 | Risk target | e.g. POS or P(shortage)<α | **Local charter** — do not invent global α |
| S20 | Data as-of date | date | Re-audit |
| S21 | Strength | STRONG / PARTIAL / SPECULATIVE | Of the λ/u numbers themselves |
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L112 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l112"></a>

###### 3.3 Stub formulas (illustrative — not universal answers)

Use as **calculator shapes**. Results are habitat-specific.

**Consumable days of supply (mode B):**

```
Days_C = Q_stock / (u × N_factor)
```

- N_factor = 1 for non-per-capita items; or scale with N when per-person.
- **C12 gate:** Days_C ≥ 365 for each C12-tagged critical SKU **or** documented regenerable substitute + spare depth.
- If regenerable: still stock media/energy/seals for ≥365 d burn at expected duty.

**Random-failure spare depth (mode A) — Poisson / POS style (conceptual):**

```
Expected failures in endurance τ:  μ = Q_inst × λ × d × τ
P(shortage) ≈ P(X > n_spare)  for X ~ Poisson(μ)   [simple model]
```

- Choose smallest n_spare such that P(shortage) ≤ α (**α = local**).
- If λ uncertain (HIGH): inflate μ (safety factor) or use literature gamma-mixture approaches — mark **PARTIAL**.
- **E90 link:** if single-string failure + T_repair > T_max, need dissimilar string **or** E90 consumables covering T_repair (whichever longer credible).

**Total-loss emergency days (mode C):**

```
E90_food_person_days ≥ N × 90
E90_water_L ≥ N × ration_L_per_day × 90   [ration from local medical/LS SOP]
E90_air_media ≥ metabolism_load × 90 + leak_term
```

- Metabolism / leak from **measured** cabin data when possible (Uncertainty #1 caution).
- Dissimilar scrubber string reduces but does **not** zero E90 need (common-mode: power, fire, toxic).

**Bridge burn-down (ops):**

```
E90_days_remaining = min over E90 SKUs of (Q_remaining / daily_burn)
C12_days_remaining = min over C12 critical SKUs of (Q_remaining / daily_burn)
```

- Crisis 3 / Prep 23: trigger Revision Board / rationing / fission planning when floors threatened (Phase 2 LS jot).
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L157 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l157"></a>

###### 3.4 Worked *shape* only (no fake habitat numbers)

Example narrative for annex authors:

1. List AIR string A scrubber media: measure u (kg/d) at current N and CO₂ load.  
2. Set Q_stock so Days_C ≥ 365 → C12.  
3. List fan ORU: vendor MTBF → λ; mark EST; set HIGH uncertainty → add factor.  
4. Compute μ for τ = 365 d; pick n_spare for local α.  
5. Verify dissimilar string B exists for atmosphere (MUST).  
6. Size E90 O₂/scrub/rations for 90 d if both strings or power lost.  
7. Record all sources; schedule re-estimate after first ops year.

**Do not** publish step-6 kg figures in ed.1 body as universal.

---
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L173 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l173"></a>

##### 4. Worksheet stub layout (III.4 fill)
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L175 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l175"></a>

###### Sheet A — SKU register

Columns = S01–S21 above. One row per spare/consumable line from [`phase1-bom-starters.md`](../../05-tools-templates/bom-starters.md) lists (AIR, WATER, POWER, MEDICAL, FOOD/SEED).
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L179 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l179"></a>

###### Sheet B — Bridge summary

| Function | E90 days (min SKU) | C12 days (min SKU) | Limiting SKU | Dissimilar string? | λ data quality | Action |
|---|---|---|---|---|---|---|
| AIR | | | | Y/N | | |
| WATER | | | | | | |
| POWER | | | | | | |
| MEDICAL | | | | | | |
| FOOD/SEED | | | | | | |
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L189 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l189"></a>

###### Sheet C — Assumptions log

| Date | Assumption | Value | Source | Strength |
|---|---|---|---|---|
| | Headcount | | roster | |
| | Ration energy | kJ/person·d | local med | PARTIAL |
| | Water ration | L/person·d | local | PARTIAL |
| | Risk α / POS | | charter | PARTIAL |
| | Default λ safety factor | | eng judgment | SPECULATIVE if arbitrary |
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L199 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l199"></a>

###### Sheet D — Burn-down log (Crisis ops)

| Timestamp (local) | E90_days_remaining | C12_days_remaining | Event | Initials |
|---|---|---|---|---|

---
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L206 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l206"></a>

##### 5. Mapping to Phase 1 BOM tags

| BOM tag | Method role |
|---|---|
| E90 | Mode C + critical Mode A downtime cover |
| C12 | Mode B burn + Mode A spares for τ≥1 y |
| Dissimilar string | Reduces common-cause; still model spares on each string |
| Manual degrade tier | Lowers T_repair skill demand; still needs E90 if slow |

Cross-link: [`phase1-bom-starters.md`](../../05-tools-templates/bom-starters.md) §1–5 stockpile bridge notes; Phase 2 LS Crisis 3 burn-down cards.

---
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L219 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l219"></a>

##### 6. PARTIAL judgment honesty (say this in Appendix)

| Statement | Grade |
|---|---|
| Civic short kits insufficient alone | **STRONG** |
| Closed habitat needs multi-month–year bridges | **STRONG** need / **PARTIAL** exact duration |
| “≥90 d + ≥1 y” floors | **PARTIAL** engineering judgment (P0-11) — not a law of nature |
| Any published universal spare table for all habitats | **SPECULATIVE** / forbidden as doctrine |
| Poisson POS with known λ | **PARTIAL** (model); λ often wrong |
| ISS ORU lessons (update λ from ops; maintenance mass matters) | **PARTIAL** transferable method |

**Uncertainty #3 remains open** until each habitat fills Sheet A with measured/estimated data and re-audits.

---
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L234 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l234"></a>

