# 8.1 Evidence
- **LP-45** Bulzacchelli et al. 2007 (interrupted time series): "There is no evidence that the lockout/tagout standard decreased fatality rates relative to other trends" → the **rule on paper** didn't move population fatality rates — PARTIAL.
- **LP-46** Bulzacchelli et al. 2008: "Lockout procedures were not even attempted in the majority (at least 58.8%) of fatal incidents reviewed." → actually doing lockout is the protective behaviour — PARTIAL (case review).
- **LP-47** Parker et al. 2016 (160 businesses): the intervention raised LOTO procedure and programme scores → training and audits improve practice — PARTIAL (process outcome, not injury outcome).
- **LP-48** McCann et al. 2003: "Arc flash or blast caused 31% of electrical injuries among construction workers, but less than 2% of electrical deaths." → arc flash maims, shock kills — STRONG (large dataset).
- **LP-49** Arnoldo et al. 2004 (700 burn-centre admissions): mortality 5.3% high-voltage, 2.8% low-voltage, 1.1% arc flash — PARTIAL.
- **LP-50** Campbell & Dini 2015 (FPRF):
  - "nearly 6,000 fatal electrical injuries to workers in the U.S. between 1992 and 2013";
  - "work inappropriately performed on energized equipment is associated with a substantial share of electrical injuries";
  - "Many workers who experience electrical injury have insufficient training".
  - → STRONG (national data synthesis).
- **LP-51** Taylor et al. 2002 (occupational electrocutions): training is needed, including for non-electrical workers → PARTIAL.
- **LP-52** Kowalski-Trakofler & Barrett 2007 (MSHA arc reports): behavioural and organisational factors contribute → PARTIAL.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L689 | applies: Prep 6; Prep 22 | skip: 0 -->
<a id="src-lp-8-2"></a>

##### 8.2 Defaults — maintainer safety
| # | Default | Evidence | Label |
|---|---|---|---|
| E-1 | [T] **MUST** isolate, lock, tag and **test before touch** (with a proved tester) before any work beyond plug-in devices | LP-46, LP-50 | PARTIAL |
| E-2 | [T] **MUST NOT** work on energised conductors; live work is limited to measurement with rated meters and PPE | LP-50, LP-48 | STRONG |
| E-3 | [T] **MUST** use two-person work for battery strings, panels above 50 V DC/AC, and any switching on the critical bus | No outcome study; **MISSION TIEBREAK** | SPECULATIVE |
| E-4 | [E] **MUST** train every resident in basic electrical hazard recognition (don't open panels; isolate; call for help; shock first aid) | LP-51, LP-50 | PARTIAL |
| E-5 | [T] **MUST** audit LOTO practice (not just the written rule) quarterly | LP-45, LP-47; interval **MISSION TIEBREAK** | PARTIAL / SPECULATIVE (interval) |
| E-6 | [T] **MUST** wear arc-rated PPE, face shield and insulating gloves when operating or testing battery and main-bus equipment | LP-48, LP-49 | PARTIAL |
| E-7 | [E] Existing age gate: 18+ for hazardous voltage (Prep 6) | (existing) | (existing) |
<!-- /src -->

---

## 9. Mission tiebreaks raised (for `04-decisions/tiebreaks.md`) — all SPECULATIVE
| ID | Tiebreak | Cautious choice |
|---|---|---|
| TB-LP-1 | N-1 vs N-2 firm capacity (existing Prep 6 open gap) | Keep-alive met with the 2 largest sources out (N-2); full load with 1 out (N-1) |
| TB-LP-2 | Burn-in before sealing | ≥24 months full-configuration operation (LP-19 window) |
| TB-LP-3 | Battery gas alarm set points | H₂ alarm ≤0.4% vol, isolate ≤1% vol (P0-31g; prior: H₂ ≤1% vol); HF/CO at or below short-term exposure limits |
| TB-LP-4 | PV spare fraction | ≥5% |
| TB-LP-5 | Fuel test interval | 6 months |
| TB-LP-6 | Thermal scan / switch exercise intervals | 3 months / 12 months |
| TB-LP-7 | AFCI on living circuits | Fit |
| TB-LP-8 | LSZH cable; isolation monitoring | Fit both |
| TB-LP-9 | Two-person rule on >50 V work | Yes |
| TB-LP-10 | Degrade-tier triggers | Down if the 72-h forecast is short; up only with storage >80% and a 7-d forecast |
| TB-LP-11 | Measured-load re-baseline | Every 12 months |
| TB-LP-12 | Dissimilar storage types | ≥2 types or ≥2 separated strings |

---

## 10. Remaining gaps
- Verified per-subsystem kW for ISS OGA, CDRA and WPA (only the ECLSS aggregate is verified).
- A **verified** diesel storage-life figure in months (only the degradation mechanism, LP-39).
- Geothermal electricity: no source fetched.
- DC arc physics; DC arc-fault detection field outcomes.
- Evidence comparing maintenance **intervals** (capacity tests, thermal scans) by outcome.
- Electrical-fire statistics in closed vessels (submarines, ships, stations); Navy/GAO sources blocked.
- Sodium-ion field data (lab gas data only, LP-11).
- Operating small reactors without specialists: none (correctly out of scope).
- Princess Elisabeth Station primary data (only via LP-24).
- Wire drawing and copper recovery from scrap.
- Chemical O₂ generator safety (air track).
- LSZH cable and grounding/isolation outcome data.

## 11. Blocked or unretrieved sources
| Source | Problem | Workaround |
|---|---|---|
| Preger et al. 2020, J Electrochem Soc, DOI 10.1149/1945-7111/abae37 | IOP captcha | Sandia 2026 poster (LP-12) |
| Jordan et al. 2017 (PV degradation/failure, OSTI purl) | 8 KB block page | Existing LG-08 covers degradation rates |
| Sandia NEPO cable report PDF (OSTI purl; OSTI biblio 404 on 2026-10-09) | Blocked / 500 / 404 | Sandia publication page abstract (LP-44); UNT record page 200 |
| USNI Proceedings, USS Bonefish fire article | Blocked | None |
| US Navy "Comprehensive Review of Major Fires" PDF | Corrupt download | None |
| GAO-23-105481 (Navy ship fires) | HTML block page | None |
| ICES OGA paper (TTU repository) | Returned HTML | NTRS OGA papers (LP-04) |
| Butchers et al. 2020 full PDF (UWE) | Returned HTML | Bristol abstract page (LP-33) |
| antarcticstation.org (Princess Elisabeth) | Downloads hung | LP-24 |
| PubMed article pages | HTTP 203 bot wall on recheck | Abstracts fetched via NCBI E-utilities (efetch 200) |
| NREL docs (fy16osti/60730) | Connection timeout on recheck | Copy cached earlier the same day |
| RSC Golubkov PDF | 403 on recheck | Copy cached earlier the same day |
| PubChem PUG-View JSON | 503 on recheck (compound page 200) | JSON cached earlier the same day |

---

