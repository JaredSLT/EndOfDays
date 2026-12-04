# 3. POWER (tiered degrade) — BOM starter

**Doctrine:** Do not single-point the habitat; high → mid → manual degrade; independent routing for catastrophic loads (Prep 6; P0-19).  
**Source families:** NASA-STD-3001; NASA-STD-8719.29 human-rating concepts; ISS cross-segment backup practice.  
**Analog strength:** STRONG.
<!-- /src -->

<!-- src: phase1-bom-starters.md L130 | applies: Prep 5 | skip: 0 -->
<a id="src-phase1-bom-starters-l130"></a>

### 3.1 Categories + example line items

| Category | Example line items | Unit | Bridge | Degrade tier |
|---|---|---|---|---|
| **Primary generation (menu)** | PV arrays + controllers; wind; fuel generator; other approved local source — **select ≥2 dissimilar** | kW / ea | C12 (spares) | High |
| **Energy storage** | Battery banks; charge controllers; disconnects; hydrometer/test gear | kWh / ea | C12 | High/Mid |
| **Distribution** | Dual-string panels; labeled breakers; segregated catastrophic-load bus (AIR fans, med cold-chain, fire detection, emergency lighting) | ea / m cable | C12 | High |
| **Mid-tier convert** | Inverters/spares; DC critical bus; fuel for limited generator hours | ea / L | E90 + C12 | Mid |
| **Manual / non-electric** | Hand tools; manual pumps; gravity feeds; chemical light discipline; mechanical timers | kit | E90 | Manual |
| **Load-shed board** | Printed priority board; clamp meters; lockout/tagout kits | ea | — | All tiers |
| **Lighting circadian** | Wake (higher melanopic) fixtures; dim/warm pre-sleep; emergency luminaires | ea | C12 (lamps) | High/Mid |
| **Cable & protection** | Cable (mm² / AWG); conduit; fuses; surge protection; grounding hardware | m / ea | C12 | |
| **Lubricants & bearings** | Generator/alternator service kits; dielectric grease | L / kit | C12 | |
<!-- /src -->

<!-- src: phase1-bom-starters.md L144 | applies: Prep 5 | skip: 0 -->
<a id="src-phase1-bom-starters-l144"></a>

### 3.2 Dissimilar redundancy callouts (POWER)

- MUST: ≥2 dissimilar generation or stored-energy paths for catastrophic loads.
- MUST: independent routing so one fire/fault does not kill AIR + MED cold-chain together if avoidable.
- MUST: written load-shed order trained monthly with fire/LS suite.
- SHOULD: manual tier materials staged before cut-off, not improvised after.
<!-- /src -->

<!-- src: phase1-bom-starters.md L151 | applies: Prep 5 | skip: 0 -->
<a id="src-phase1-bom-starters-l151"></a>

### 3.3 Competence gates (POWER)

| Task | Gate |
|---|---|
| Read load-shed board; report outage | [E] |
| Execute staged load-shed; swap labeled modules under LOTO | [T] |
| Parallel sources; bus reconfiguration; generator service | [S] |
| Hazardous voltage / fuel systems | **18+** only (ILO C138 floor) |
<!-- /src -->

<!-- src: phase1-bom-starters.md L160 | applies: Prep 5 | skip: 0 -->
<a id="src-phase1-bom-starters-l160"></a>

### 3.4 Stockpile bridge note (POWER) — PARTIAL

E90 covers fuel/stored energy + critical spare modules for cascade repair window. C12 covers lamps, fuses, brushes, filters, lubricants. Exact N+1 vs N+2 is mass/energy-budget local (**PARTIAL**).

---
<!-- /src -->

<!-- src: phase1-bom-starters.md L166 | applies: Prep 5 | skip: 0 -->
<a id="src-phase1-bom-starters-l166"></a>

