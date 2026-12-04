# Phase 3 Gap-Fill — Print, Microfilm, and Digital Media Longevity; Waterproof Caches (P7-c) (2)
##### 5. Migration and copy practice — STRONG (practice standards)

- **NDSA Levels of Digital Preservation v2.0** (Oct 2019; v2.1 Mar 2026, ML-11), Storage row (verified text):
  - L1: "Have two complete copies in separate locations".
  - L2: "Have three complete copies with at least one copy in a separate geographic location".
  - L3: "at least one copy in a geographic location with a different disaster threat"; "at least one copy on a different storage media type"; "Track the obsolescence of storage and media".
  - L4: "at least three copies in geographic locations, each with a different disaster threat"; plan and act on obsolescence.
  - Integrity row: generate and verify fixity information, at fixed intervals at L3.
  - Content row: monitor obsolescence, and "Perform migrations, normalizations, emulation".
- **Habitat translation of "geographic location":** separate **fire/flood/pressure zones** inside the habitat, plus **daughter-habitat copies** (Prep 26 fission). "Different disaster threat" = different compartment failure modes.
- **OAIS reference model:** ISO 14721:2012 is **withdrawn**; **ISO 14721:2025** is current (ML-12). Cite the 2025 edition for archive-system vocabulary (ingest, preservation planning, access).
- **Format jot:** prefer open, documented, plain formats (plain text, simple markup, uncompressed or lossless images). Keep a **paper description of each format** with the archive. Principle-level; no source-specific claim beyond NDSA Content row.

---
<!-- /src -->

<!-- src: phase3-gapfill-media-longevity.md L85 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-longevity-l85"></a>

##### 6. Waterproof caches — MIL-PRF-121 (PM-03) + practice

- **MIL-PRF-121G** (PM-03): barrier materials, greaseproof, waterproof, flexible, heat-sealable. **STRONG** as material spec; **PARTIAL** as a complete cache design. *(2026-10-09: liquid-water barrier only — dry caches need MIL-PRF-131 + MIL-D-3464 + indicator, see [`phase3-gapfill-media-radiation-caches.md`](../../06-project-log/research-log/phase3-gapfill-media-radiation-caches.md) §3, register P0-4 ER.)*
- **Correction (batch 4, 2026-10-07):** MIL-PRF-121 blocks **liquid** water only. A **dry** sealed cache needs a water-**vapour** barrier (MIL-PRF-131 class) + MIL-D-3464 desiccant + humidity indicator. See [`phase3-gapfill-media-radiation-caches.md`](../../06-project-log/research-log/phase3-gapfill-media-radiation-caches.md) §3.
- Cache stub (principle level): sealed barrier bag → rigid container → labelled outer (contents, date, next inspection) → map entry in the archive index.
- **Unknowns:** permeation over decades; seal ageing; condensation inside sealed packs when temperature cycles. **Inspection interval = local** (no sourced interval).
- Desiccant and humidity-indicator use: practice common, **not sourced this pass** (PARTIAL).

---
<!-- /src -->

<!-- src: phase3-gapfill-media-longevity.md L95 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-longevity-l95"></a>

##### 7. Radiation, humidity, and unknown environments — SPECULATIVE

- Ionizing radiation effects on paper, ink, microfilm, and flash over decades: **no source gathered this pass**. Do not claim tolerance or vulnerability values. *(Batch 4 update: acute-dose data now in [`phase3-gapfill-media-radiation-caches.md`](../../06-project-log/research-log/phase3-gapfill-media-radiation-caches.md) §1; long, low-dose-rate data still missing.)*
- Humidity extremes beyond archive bands: NARA/IPI show decay accelerates with temperature and RH (ML-04, ML-05). Rates outside tested bands = **PARTIAL**.
- **Handbook rule:** under unknown-environment branches, diversify media type (NDSA L3) and keep **at least one machine-independent copy** (paper or microfilm).

---
<!-- /src -->

<!-- src: phase3-gapfill-media-longevity.md L103 | applies: Prep 20; Prep 21; Crisis 26 | skip: 0 -->
<a id="src-phase3-gapfill-media-longevity-l103"></a>

##### 8. MUST / SHOULD / MAY stubs (Prep 21 / Prep 20 / Crisis 26)

| Binding | Rule stub | Basis |
|---|---|---|
| **MUST** | Print master and field handbooks on ISO 9706 (field) / ISO 11108 (master) paper, with ISO 11798-tested marking | PM-01, PM-02, ML-01 |
| Not the seal count | Older stub said at least 3 complete copies in at least 2 disaster zones, and at least one machine-independent copy. Unreconciled with 4 places. Do not treat any of these counts as the seal requirement. | ML-11 (L2–L3); CR-02 |
| **MUST** | Run fixity checks on digital copies at a fixed interval and log them (Crisis 26) | ML-11 Integrity row |
| **MUST** | Treat flash/SSD as **short-term** (spec floor ~1 yr unpowered at 30 °C for worn client drives). Never the sole archive copy | ML-10 |
| **MUST NOT** | Cite vendor century-scale lifetimes as handbook fact | ML-06, ML-07, ML-13 |
| **SHOULD** | Archive locker at 10–18 °C, 30–50% RH, dark, stable (paper). Do **not** cold-store electronic/magnetic media | ML-04 |
| **SHOULD** | Pre-cut-off microfilm of the core handbook + vital records (polyester base) | ML-02 |
| **SHOULD** | Migrate digital holdings to new media **before** obsolescence; record each migration (Prep 20 / Crisis 26) | ML-11 Content row |
| **SHOULD** | Waterproof caches per MIL-PRF-121 wrap **plus** MIL-PRF-131-class vapour barrier + desiccant + indicator (corrected batch 4), with labelled inspection dates | PM-03; MR-12, MR-13 |
| **MAY** | Use "archival-grade" optical media as **one** media type among several | ML-07, ML-13 (PARTIAL) |
| **SHOULD** *(added 2026-10-07, ML-08)* | If optical is used: prefer **CD-R phthalocyanine dye + gold** (CCI estimate >100 yr); do **not** rely on BD-R, DVD-RW or DVD+R DL (5–10 yr) for archive copies; keep migration schedule regardless | ML-08 (STRONG source; estimates) |
| **MAY** | Keep a preservation-metrics log (temperature/RH history) for the archive locker | ML-05 |

---
<!-- /src -->

<!-- src: phase3-gapfill-media-longevity.md L122 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-longevity-l122"></a>

##### 9. Cross-references

| Volume | Chapter | Hook |
|---|---|---|
| Prep 21 | Print format, caches, redundancy | Home of §§1, 6, 8 |
| Prep 20 | Archives, person ID, vital records | Copy count, migration log |
| Prep 14 | Open library | Format choice; machine-independent copies |
| Prep 6 / Prep 11 | Power; thermal/humidity | Archive locker load |
| Prep 26 / Crisis 21 | Fission | Daughter-habitat archive copy = "different disaster threat" |
| Crisis 26 | Logs & archives | Fixity + migration records |
| III.6 | Citation durability | Same "copy + check + migrate" logic as URL audit |
| III.4 | Worksheets | Proposed: media inventory & migration schedule |

---
<!-- /src -->

<!-- src: phase3-gapfill-media-longevity.md L137 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-longevity-l137"></a>

##### 10. Evidence table (P7-c fill-in)

| claim/default | analog strength | best sources | what still missing | Prep/Crisis cross-ref |
|---|---|---|---|---|
| Permanent paper + tested marking = durable machine-independent record | **STRONG** | PM-01, PM-02, ML-01 | Full standard text for thresholds | Prep 21 |
| Archive bands 10–18 °C / 30–50% RH for paper; no cold storage for electronic media | **STRONG** | ML-04, ML-05 | Habitat power budget | Prep 11, 20 |
| Polyester silver-gelatin microfilm LE-500 (prediction) | **STRONG** standard / **PARTIAL** duration | ML-02, ML-03 | Production capacity post-cut-off | Prep 20, 21 |
| Optical disc life varies widely; vendor claims exceed independent results | **STRONG** | ML-06, ML-07, ML-08 (CCI table, read 2026-10-07) | Newer product tests | Prep 21 |
| Unpowered flash retention floor is short | **STRONG** (spec) | ML-10 | Fresh-drive retention data | Prep 20 |
| Copy + fixity + migration practice | **STRONG** | ML-11, ML-12 | Habitat staffing for migration | Prep 20; Crisis 26 |
| Radiation/unknown-environment media effects | **SPECULATIVE** | — | Any sourced data | Prep 2, 21 |

---
<!-- /src -->

<!-- src: phase3-gapfill-media-longevity.md L151 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-longevity-l151"></a>

##### 11. Unknowns

- Radiation tolerance of paper, ink, film, flash — no source this pass.
- **Read 2026-10-07 (browser) → see table below.**
<!-- /src -->

<!-- src: phase3-gapfill-media-longevity.md L156 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-longevity-l156"></a>

###### CCI Notes 19/1 estimated lifetimes (ML-08, read 2026-10-07)

- Range: "from a couple of years to more than 200 years"; ignoring care guidelines → failure "perhaps in as little as 2 to 10 years".
- **>100 yr:** CD-R phthalocyanine/gold.
- **50–100 yr:** CD-R phthalocyanine/silver alloy; DVD-R gold; CD read-only.
- **20–50 yr:** CD-RW; BD-RE; DVD+R silver alloy; CD-R cyanine or azo/silver alloy; DVD+RW.
- **10–20 yr:** BD-R non-dye gold; DVD-R silver alloy; DVD and BD read-only.
- **5–10 yr:** BD-R dye or non-dye SL/DL; DVD-RW; DVD+R DL.
- Table caption not captured in the browser pass; values = CCI estimates, not test results.
- Cross-check: NIST/LoC (ML-07) found some DVD products >45 yr; CCI lists DVD-R silver 10–20 yr. Sources differ (product-specific tests vs. category estimates) — cite both.
- Archive defaults checked: no default relied on optical as sole copy; added one SHOULD (prefer CD-R phthalocyanine/gold; avoid 5–10 yr types). Microfilm + paper defaults unchanged.
- Current tape-format and "archival optical" vendor claims vs independent tests — not gathered beyond ML-13.
- Long-term barrier-bag seal ageing data — not gathered.
- Desiccant practice sources — not gathered.

---
<!-- /src -->

