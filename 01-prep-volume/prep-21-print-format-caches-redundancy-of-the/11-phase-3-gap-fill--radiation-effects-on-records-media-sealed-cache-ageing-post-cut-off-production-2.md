# Phase 3 Gap-Fill — Radiation Effects on Records Media; Sealed-Cache Ageing; Post-Cut-Off Production (2)
##### 4. What can and cannot be produced after cut-off

| Item | After cut-off? | Basis | Strength |
|---|---|---|---|
| Permanent paper (ISO 9706 class) | **Hard.** Plant-fibre paper is possible in principle, but permanence depends on paper chemistry (ISO 9706 / 11108 requirements). Without testing ability, assume **non-permanent** | PM-01/02 (standards exist; thresholds not read) | **PARTIAL** |
| Carbon-based ink | **Plausible** in principle (carbon pigment). Lightfastness/permanence testing (ISO 11798) unlikely to be available | ML-01; MR-15 | **SPECULATIVE** (no habitat test) |
| Iron-gall ink | **Avoid for permanent records.** "Because of its acidic and oxidative nature, iron gall ink promotes the endogenous degradation of paper" | MR-15 | **STRONG** (hazard) |
| Microfilm stock + processing | **No** (film base + emulsion manufacture). Stored raw stock is radiation-sensitive (fog) and has its own shelf life | ML-02, MR-05 | **STRONG** (cannot make) |
| Optical discs, flash, drives | **No** (semiconductor/optical fabrication) | Inference | **PARTIAL** |
| Desiccant reactivation | **Yes, if heat available** (≥ 118.3 °C, ≤ 24 h per cycle) | MR-13 | **STRONG** |
| Vapour-barrier film (foil laminate) | **No** (industrial laminate) — stock it | MR-12 | **PARTIAL** (inference) |
| Heat sealing | **Yes, if sealer + power** survive | PM-03, MR-12 (heat-sealable specs) | **PARTIAL** |
| Copying by hand / typewriter | **Yes** — machine-independent copying never stops | Design principle | **PARTIAL** |

---
<!-- /src -->

<!-- src: phase3-gapfill-media-radiation-caches.md L80 | applies: Prep 20; Prep 21; Crisis 26 | skip: 0 -->
<a id="src-phase3-gapfill-media-radiation-caches-l80"></a>

##### 5. MUST / SHOULD / MAY stubs (Prep 21 / Prep 20 / Crisis 26)

| Binding | Rule stub | Basis |
|---|---|---|
| **MUST** | Treat radiation as a **people hazard first**. Records rules never override shelter/dose rules (Prep 2) | §1 comparison |
| **SHOULD** *(2026-10-09, phase4 audit C2: caches sit outside outline §1.2 MUST definition; aligns with media-longevity + outline Prep 21; the spec fact stays STRONG)* | Dry caches = vapour-barrier (MIL-PRF-131 class) + desiccant (MIL-D-3464 units) + humidity indicator. MIL-PRF-121 = liquid-water wrap only | MR-12, MR-13, PM-03 |
| **MUST** | Keep at least one **machine-independent** copy (paper or processed microfilm) of core handbook + vital records | §1; ML-11 |
| **MUST NOT** | Use iron-gall ink for permanent records | MR-15 |
| **SHOULD** | Store raw (unprocessed) film stock shielded and log its age; treat fogged stock as degraded | MR-05 |
| **SHOULD** | Count wood/paper dunnage when sizing desiccant | MR-14 |
| **SHOULD** | Keep a desiccant **reactivation** log (temperature, hours, cycle count) | MR-13 |
| **SHOULD** | Stock barrier film, sealer spares, indicator cards, and raw film **before** cut-off. None can be made after | §4 |
| **MAY** | Use flash as a working copy only; refresh (rewrite) rather than leave unpowered for years | ML-10, MR-08 |
| **MAY** | Use radiation-rated parts data (ECSS / NASA EEE) when choosing electronics for archive readers | MR-10, MR-11 |

---
<!-- /src -->

<!-- src: phase3-gapfill-media-radiation-caches.md L97 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-radiation-caches-l97"></a>

##### 6. Cross-references

| Volume | Chapter | Hook |
|---|---|---|
| Prep 21 | Print, caches | §3 cache stack; §4 stock list |
| Prep 20 | Archives | Machine-independent copy rule |
| Prep 2 | Hazard environment | Radiation is a people hazard first |
| Prep 6 | Power / tech-degrade tiers | Desiccant reactivation and sealer need heat/power |
| Crisis 26 | Logs & archives | Reactivation log; cache inspection log |
| P7-c file | [`phase3-gapfill-media-longevity.md`](../../06-project-log/research-log/phase3-gapfill-media-longevity.md) | §6 corrected: MIL-PRF-121 = waterproof only; vapour barrier = MIL-PRF-131 |
| III.4 | Worksheets | Proposed: cache desiccant sizing + inspection log |

---
<!-- /src -->

<!-- src: phase3-gapfill-media-radiation-caches.md L111 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-radiation-caches-l111"></a>

##### 7. Evidence table

| claim/default | analog strength | best sources | what still missing | Prep/Crisis cross-ref |
|---|---|---|---|---|
| Paper survives ≈ 5–10 kGy in usable condition | **STRONG** | MR-01, MR-02 | Ink-specific data | Prep 21 |
| Recorded optical discs readable after 60–300 kGy | **PARTIAL** | ML-06 (secondary) | Primary test report | Prep 21 |
| PET film base changes only ≥ 60 kGy | **PARTIAL** | MR-04 | Full paper; processed-image data | Prep 20 |
| Raw film stock fogs under gamma | **STRONG** | MR-05 | Dose thresholds | Prep 20 |
| NAND flash errors from ~50 krad(Si) (≈ 500 Gy) in some parts | **STRONG** (tested parts) | MR-06..08 | Unpowered decades-long low-dose data | Prep 20 |
| Human lethality at single-digit Gy | **STRONG** (source) / **verified 2026-10-07** (ranges differ by source) | MR-09; SI-25/26 | resolved | Prep 2 |
| Dry cache needs vapour barrier + desiccant + indicator | **STRONG** | MR-12..14, PM-03 | Multi-decade seal ageing | Prep 21 |
| Desiccant is reusable by heating | **STRONG** | MR-13 | Habitat heat budget | Prep 6 |
| What can't be made after cut-off | **PARTIAL** | §4 | — | Prep 21 |

---
<!-- /src -->

