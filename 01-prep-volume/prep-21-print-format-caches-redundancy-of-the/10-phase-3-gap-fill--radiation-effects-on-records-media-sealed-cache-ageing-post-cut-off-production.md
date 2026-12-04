# Phase 3 Gap-Fill — Radiation Effects on Records Media; Sealed-Cache Ageing; Post-Cut-Off Production

| Field | Value |
|---|---|
| **Project** | Closed Habitat Survival Bible |
| **Document** | Phase 3 gap-fill batch 4 — follow-on to P7-c ([`phase3-gapfill-media-longevity.md`](../../06-project-log/research-log/phase3-gapfill-media-longevity.md) §7, §11 holes) |
| **Date** | 2026-10-07 (America/Toronto, EDT) |
| **Mode** | **JOT NOTES ONLY** — evidence tables + stubs; no handbook prose; no manufacturing recipes |
| **Feeds** | Prep 21 (print, caches), Prep 20 (archives), Prep 2 (hazard environment), Prep 6 (power tiers / tech degrade), Crisis 26 (logs & archives) |
| **Existing IDs reused** | PM-01..03 (ISO 9706, ISO 11108, MIL-PRF-121G); ML-02 (ISO 18901 microfilm); ML-06/07 (NIST optical); ML-10 (JESD218 via SNIA) |
| **Units rule** | Absorbed dose in **gray (Gy)** first. 1 rad = 0.01 Gy (NIST SP 811 App. B9), so **1 krad = 10 Gy**. Flash test reports quote krad(Si) or krad(SiO₂) |

---
<!-- /src -->

<!-- src: phase3-gapfill-media-radiation-caches.md L15 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-radiation-caches-l15"></a>

##### 0. One-line thesis

- Doses that measurably harm **paper, PET film base, and recorded optical discs** sit in the **kGy** range (thousands of Gy). Doses that harm **commercial NAND flash** sit in the **hundreds of Gy** range (tens of krad). Doses that kill **people** sit in the **single-digit Gy** range (CDC, *page read 2026-10-07: LD50/60 ≈ 2.5–5 Gy; SI-25/26: 3.5–4.0 Gy without care*). So: **if radiation is high enough to wreck paper records, the population is already gone** (STRONG by comparison of sourced ranges). Flash is the **most radiation-sensitive** archive medium but still far tougher than people. **Unprocessed film stock** is the clear exception: gamma rays **fog** it, so stored raw microfilm is radiation-sensitive (STRONG). Long, low-dose-rate, decades-long exposure data for any medium = **SPECULATIVE** (none found).

---
<!-- /src -->

<!-- src: phase3-gapfill-media-radiation-caches.md L21 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-radiation-caches-l21"></a>

##### 1. Radiation effects by medium

| Medium | Finding (verified text unless marked) | Dose context | Strength |
|---|---|---|---|
| **Paper (cellulose)** | IAEA 2017 (MR-01): high doses "significantly" deteriorate the substrate; low-dose irradiated books "still in good, consultable condition 10 years later" (Sinco 2000, cited there). Chapter on **8 ± 2 kGy** disinfection of mould-infected paper | Disinfestation dose class ≈ 8 kGy | **STRONG** |
| **Paper** | Moise et al. 2012 (MR-02, abstract): effective treatment "with doses lower than 10 kGy"; "for doses <15 kGy, the measurement uncertainty of mechanical properties is higher than the radiation induced degradation"; old paper less affected than new; chosen range **5–7 kGy** | < 15 kGy ≈ no measurable mechanical loss | **STRONG** (one lab) |
| **Paper** | ENEA study (MR-03; read via search highlights): radiation causes chain scission, oxidation, colour change; dose **rate** and paper type matter | ≤ 8 kGy tested | **PARTIAL** (not fully read) |
| **Inks on paper** | No radiation study of iron-gall or carbon ink found this pass | — | **Gap** |
| **PET (polyester) film base** | Gamma on biaxially oriented PET film 0–200 kGy: molecular weight etc. "decreased slightly after 60 kGy"; permeability, colour, haze "not significantly affected" (MR-04, abstract via search; publisher page not read) | Changes ≥ 60 kGy, minor to 200 kGy | **PARTIAL** (abstract only) |
| **Unprocessed silver-halide film** | Kodak 1960 (MR-05, OSTI abstract): gamma-ray fog reduces effective contrast and speed and increases graininess | Fog at doses far below base damage (no dose value read) | **STRONG** (mechanism) |
| **Processed microfilm (image)** | No source found on radiation effects on the **developed** silver image | — | **Gap** |
| **Recorded CD/DVD** | NIST SP 500-252 (ML-06): discs tested at **60–300 kGy** (US mail irradiation); "disc data were unaffected"; packaging and discs discoloured, burnt odour. Original test = vendor/no-date source cited by NIST | 60–300 kGy | **PARTIAL** (secondary report of an undated test) |
| **NAND flash (powered tests, Co-60)** | JPL/NEPP 2012 (MR-06): Micron 32-Gb SLC, read-only mode, samples failed at **55, 75, 70 krad(Si)**; rapid bit-error build-up ~**50–65 krad(Si)** | ≈ 500–750 Gy(Si) | **STRONG** (parts tested) |
| **NAND flash** | NEPP Micron 4G (MR-07): "no errors at all up to 65 krads (SiO₂), and no functional failures until 170 krads" | ≈ 650–1,700 Gy | **STRONG** (one part) |
| **NAND flash retention** | Oldham et al. 2011 (MR-08): "Under some circumstances, radiation exposure has a significant effect on the retention"; effect is dose-dependent; test ran without error correction, which manufacturers assume | 50–200 krad(SiO₂) tested | **STRONG** (direction) |
| **Flash, failure mode** | MR-06 reports TID damage to the on-chip **charge pump** limiting reads; MR-07 notes charge-pump failure limited "nearly every other flash memory test" | — | **PARTIAL** |
| **Humans (comparison)** | CDC clinician page (MR-09; read 2026-10-07, see ER below — struck 2026-10-09): ARS generally > 0.7 Gy; LD50/60 ≈ 2.5–5 Gy. **Batch 5 readable alternates:** ARS typically > 1 Gy; LD50/60 ≈ 3.5–4.0 Gy (no care), 4.5–7 Gy (support) (SI-25, SI-26). **ER 2026-10-07 (CDC page read, MR-09):** "greater than 0.7 Gray (Gy)" for ARS; "Mild symptoms may be observed with doses as low as 0.3 Gy"; haematopoietic: "Death may occur in some individuals at 1.2 Gy"; "The LD50/60 is about 2.5 to 5 Gy"; GI: "The LD100 is about 10 Gy" (no with/without-care split on that page). **The sources give different ranges:** CDC ARS > 0.7 Gy, LD50/60 ≈ 2.5–5 Gy vs SI-25/26 ARS > 1 Gy, LD50/60 ≈ 3.5–4.0 Gy (no care) / 4.5–7 Gy (support). Cite **both** side by side; do not merge into one number. | Single-digit Gy | **STRONG** source / **text verified 2026-10-07** |

**Translation jot:** at typical sterilization/disinfestation doses (≈ 5–10 kGy) paper survives in usable condition. Flash data loss starts around **0.5 kGy**. Human lethality starts below **0.01 kGy**. Radiation is therefore a **people problem first, a flash problem second, a paper problem last**. The exception is **unprocessed film stock**, which radiation fogs.

---
<!-- /src -->

<!-- src: phase3-gapfill-media-radiation-caches.md L43 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-radiation-caches-l43"></a>

##### 2. Space-parts guidance (for selecting electronics, not records)

- **ECSS-Q-ST-60-15C Rev.1** (20 Mar 2025, MR-10): radiation hardness assurance for EEE parts. Defines the mission environment, assesses part sensitivity (TID, displacement damage, single-event effects), requires traceable test data and shielding analysis (catalogue summary via search; PDF reachable).
- **NASA EEE-INST-002** (MR-11): part selection, screening, qualification, derating. Radiation review needed when data are missing (search summary).
- **Habitat jot:** commercial storage parts have **no radiation rating**. Without test data, treat flash as **unrated**. Shielding plus diversity of media (NDSA "different media type") is the low-tech answer. **PARTIAL** (design inference).

---
<!-- /src -->

<!-- src: phase3-gapfill-media-radiation-caches.md L51 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-radiation-caches-l51"></a>

##### 3. Sealed caches — barrier, desiccant, indicator, seals

| Item | Finding (verified) | Implication | Strength |
|---|---|---|---|
| **MIL-PRF-121** (PM-03) | Greaseproof, **waterproof**, heat-sealable; tested for waterproofness "as received and aged"; used for MIL-STD-2073-1 Methods **20 and 33** | Blocks **liquid** water. It is **not** the water-**vapour** barrier spec (vendor page says this outright; spec title supports it) | **STRONG** |
| **MIL-PRF-131** (MR-12) | Barrier with "low water vapor transmission characteristics"; used in Methods 41, 42, 43, 51, 52, 53 (water-vapour-proof, and water-vapour-proof **with desiccant**) | **Correction to P7-c §6:** a dry sealed cache needs a **MIL-PRF-131-class** vapour barrier plus desiccant. MIL-PRF-121 alone = wet-proof wrap only | **STRONG** |
| **MIL-D-3464E desiccant** (MR-13) | 1 **unit** = adsorbs ≥ **3.00 g** water at 20% RH and ≥ **6.00 g** at 40% RH (25 °C). Unit weight ≤ 50.0 g. One unit keeps a closed metal test box ≤ **60% RH**. After reactivation keeps ≥ **90%** capacity / ≥ **80%** rate; reactivation **≥ 118.3 °C**, ≤ 24 h per cycle | Desiccant is **reusable by heating**, which can be done after cut-off if power allows | **STRONG** |
| **Desiccant quantity** (MIL-STD-2073-1 Method 50 text; MR-14, via a contractor's code-lookup page) | Formula: units = barrier-area term + dunnage terms (cellulose dunnage weighted highest, X₁ = 8.0 per lb). Humidity indicators per MS20003 | Wood/paper packing **soaks up desiccant capacity**. Formula is in imperial units in the source; convert locally | **PARTIAL** (secondary host) |
| **Humidity indicator cards** (MIL-I-8835 / MS20003) | 30/40/50% RH spots, blue = dry, pink = humid (vendor product pages via search; spec text **not read**) | Visual check without opening the inner barrier if the card is behind a window/viewport | **PARTIAL** |
| **Seal / barrier ageing over decades** | No long-term (multi-decade) seal-ageing data found. Specs test "aged" samples only by spec method | Inspection interval = **local value**; do not invent | **Gap** |

---
<!-- /src -->

<!-- src: phase3-gapfill-media-radiation-caches.md L64 | applies: Prep 21 | skip: 0 -->
<a id="src-phase3-gapfill-media-radiation-caches-l64"></a>

