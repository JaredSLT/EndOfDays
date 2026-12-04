# Phase 3 Gap-Fill — Ageing of Seals, Desiccants, Ink, Microfilm; Chronic Low-Dose Radiation (P7-c follow-on, batch 5)

| Field | Value |
|---|---|
| **Project** | Closed Habitat Survival Bible |
| **Document** | Phase 3 gap-fill batch 5. Follow-on to [`phase3-gapfill-media-radiation-caches.md`](../../06-project-log/research-log/phase3-gapfill-media-radiation-caches.md) (batch 4: acute doses, cache stack, iron-gall hazard) |
| **Date** | 2026-10-07 (America/Toronto, EDT) |
| **Mode** | **JOT NOTES ONLY** |
| **Feeds** | Prep 2 (records), Prep 6 (knowledge base), Prep 20/21 (caches, media), III.4 worksheet 12, P7-c |
| **New IDs** | SI-01..SI-26 (family AF). Reuses MR-01, MR-05, MR-12, MR-13, MR-15 |
| **Tiers** | [E] essential / [T] technician / [S] specialist on each block |
| **Units** | Metric first, imperial in brackets. 1 rad = 0.01 Gy; 1 krad = 10 Gy. For gamma and muons, 1 mSv ≈ 1 mGy (radiation weighting 1); used only for rough comparison |

---
<!-- /src -->

<!-- src: phase3-gapfill-aging-seals-ink-microfilm.md L16 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-aging-seals-ink-microfilm-l16"></a>

##### 0. One-line thesis

- **No source found gives multi-decade real-time data for heat seals, barrier laminates or bagged desiccant.** The standards themselves say accelerated ageing is a stand-in "until data from real-time aging studies are available" (ASTM F1980). The military specs test **short, harsh ageing** (e.g. MIL-PRF-131J: **72 h at 71 °C (160 °F), 80–85 % RH**), not decades. The best long run found is **3 years** of MRE pouch storage (Natick). So **seal life beyond a few years is unproven: inspect, use humidity indicators, and plan to re-pack.**
- **Records:** **processed silver-gelatin microfilm on polyester = LE-500** (≥ 500 years at 21 °C, 50 % RH, if residual thiosulfate is ≤ 0.014 g/m²) (ISO 18901). **Carbon-black ink** on permanent paper is the stable choice; **iron-gall ink attacks paper** (iron catalyses cellulose breakdown); most dye inks fade in light. **Document-type and pigment inks** showed no noticeable change after light ≈ 100 years of museum display.
- **Chronic low-dose radiation:** at external natural background (≈ **0.7 mSv/yr**: terrestrial 0.40 + cosmic 0.30; UNSCEAR 2024), a century adds ≈ **0.07 Gy**. That is **tiny for paper** (damage measured at kGy) and **small for electronics** (the "softest" NASA-tested parts showed damage at 5 Gy). However, it **does matter for unprocessed high-speed film**, where background radiation is "one of the most important determining factors" for shelf life (Fuji, 2002). **Develop film; do not stockpile raw high-speed film.**

---
<!-- /src -->

<!-- src: phase3-gapfill-aging-seals-ink-microfilm.md L24 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-aging-seals-ink-microfilm-l24"></a>

##### 1. Barrier films, heat seals, desiccants [T]

| Item | What the source says | ID | Strength |
|---|---|---|---|
| Accelerated ageing (medical sterile barriers) | ASTM F1980-21 scope: protocols to "model the possible effects of the passage of time" on sterile barrier systems. **"Real time aging programs provide the best data"**; accelerated ageing is accepted as evidence for expiry claims **until real-time data exist**. Determining acceleration factors is **beyond the guide's scope**. Q10 = 2 default + 45–55 % RH = **search only** (full text paywalled) | SI-01 (ASTM store page, 200) | **STRONG** for the principle; Q10 numbers **PARTIAL** |
| Seal strength test | ASTM F88/F88M-21: force to separate a strip through the seal; tail-holding techniques (unsupported, 90°, 180°) change results, so **report the technique and failure mode** | SI-02 (ASTM store page, 200) | **STRONG** (method) |
| MIL-PRF-131J barrier ageing | Aged specimens: **80–85 % RH and 71 ± 1 °C (160 ± 2 °F) for 72 consecutive hours**, then cut and tested; WVTR limits as received and **after ageing** (e.g. 0.02 g/100 in²/24 h max for listed classes); breaking strength after ageing | MR-12 (spec, secondary host) | **STRONG** (spec text). **Correction:** a search summary claiming a "14-day cycle" for MIL-PRF-131 was **not** in the spec text read; do not use |
| Longest real-time pouch data found | Natick / SERDP nanocomposite MRE packaging: storage studies **3 years at 4, 27, 38, 49 °C (40, 80, 100, 120 °F)**; sensory panels acceptable to 3 years; oxygen, hexanal, micro tested | SI-03 (SERDP-ESTCP project page, 200) | **STRONG** (DoD programme). DTIC report AD1030669 **403** |
| Desiccant shelf life | MIL-D-3464E sets **no shelf life in years**. It requires air-tight containers for shipment "to the first receiving activity for immediate use"; after reactivation (**≥ 118.3 °C (245 °F)**, ≤ 24 h) bags must keep **≥ 90 % adsorption capacity and ≥ 80 % rate** | MR-13 (+ alternate host Impak PDF, 200) | **STRONG** (spec; vendor hosts) |
| Humidity indicator card | **MIL-I-8835A (Notice 1) text now read**: cards for **MIL-P-116 Method II** packs, to show that the desiccant is still active enough to keep RH below the corrosion level. Design per **MS20003** unless stated; impregnant = **cobaltous chloride** in distilled water on white blotting paper; spots are tested 5 ± 1 % RH above and below each spot's critical RH at 23 °C (73.5 °F) (blue dry / pink wet); thermal cycling test at 71 °C (160 °F); **125 cards per can**, with MIL-D-3464 desiccant in the can (Level A) | SI-04 (everyspec PDF, 200) | **STRONG** (spec text; secondary host). **MS20003C sheet itself: catalogue page only** (SI-05) |

**Jot (SPECULATIVE design inference):**
- Treat seal and laminate life as **unknown after ≈ 3 years**. Put an **indicator card in every dry cache**, inspect on a schedule, and re-dry or re-pack when the 30–50 % spots turn pink.
- Desiccant can be **regenerated** (≥ 118 °C) with ≤ 10 % capacity loss per spec test. This is a post-cut-off skill ([T]); the barrier film is **not** remakeable (batch 4).
- Cobalt-chloride cards: handling and hazard info **not sourced here**. Gap.
<!-- /src -->

<!-- src: phase3-gapfill-aging-seals-ink-microfilm.md L40 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-aging-seals-ink-microfilm-l40"></a>

##### 2. Ink permanence [E]/[T]

| Item | What the source says | ID | Strength |
|---|---|---|---|
| ISO 11798:2023 | Requirements and test methods for **permanence and durability of writing, printing and copying on paper** in archives. Applies to images on **permanent paper per ISO 9706 / ISO 11108**; tests include colour fastness (CIELAB ΔL*, Δa*, Δb*), lightfastness, water resistance, heat resistance, and effect on paper | SI-06 (iso.org, 200); SI-07 (preview PDF, 200) | **STRONG** (standard; preview only) |
| Iron-gall ink | Iron acts as a **catalyst for cellulose chain scission** (partly via acid hydrolysis), plus oxidation; ink pH is about 2–3 when made | SI-08 (npj Heritage Science 2022 review, 200); MR-15 | **STRONG** (peer-reviewed review) |
| Iron-gall, reference hub | Iron Gall Ink Website, presented by the **Cultural Heritage Agency of the Netherlands (RCE)** since 2011: corrosion, risk, treatments | SI-09 (200) | **STRONG** (state heritage body) |
| Carbon vs dye | PSAP (Univ. Illinois): black has historically been **carbon black, "a highly stable pigment"**; **any dye colour is at risk of fading** in light; pigments are preferred as more stable. Iron gall "fades to reddish brown" | SI-10 (PSAP inks page, 200) | **STRONG** (university preservation programme) |
| Modern pens, tested | > 100 blue/black fountain pen inks tested under 3000 K LED: **most highly light-sensitive (Blue Wool 1–3)**; **document-type and pigmented inks** were the exceptions, with most showing **no noticeable change after 100 Mlx·h** (≈ > 100 years at 250 lx, 10 h/day). Some inks labelled "archival" or **ISO 12757-2** still changed colour, so **labels ≠ lightfastness** | SI-11 (npj Heritage Science 2025, 200) | **STRONG** (peer-reviewed; light only, not humidity or acid) |

**Jot:** default record ink = **carbon-black / pigment document ink on permanent (ISO 9706) paper**, stored dark. No iron-gall ink for anything meant to last (batch 4 already said this; now with two more sources). Post-cut-off: lamp-black (soot) + binder is the **carbon route**. Making it is not sourced here (gap).
<!-- /src -->

<!-- src: phase3-gapfill-aging-seals-ink-microfilm.md L52 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-aging-seals-ink-microfilm-l52"></a>

