# Bibliography counts (Phase 3 starter)

<a id="bibliography-counts"></a>

**What “verified” means.** In the **1,225** running verified-reachable figure (A–BG; **1,260** rows and **35** still not counted — those three figures are unchanged), “verified” means a locator answered (HTTP, PubMed, abstract, or similar). It does not mean the sentence a chapter MUST uses was quote-checked. This table’s “not counted” rows, and source notes marked **NOT quote-verified**, are outside that figure. Do not read 1,225 as a quote-check total.

| Metric | Count |
|---|---|
| Phase 0 §28 seed entries carried forward | 44 |
| Closely related primaries added (+) | 5 (CE-07, CE-08, NS-08, WH-06, IL-03) |
| **Total bibliography rows (A–M, 2026-10-06)** | **49** |
| HTTP **200** verified (A–M) | **46** |
| HTTP **403** / blocked (A–M, durable ID kept) | **3** (CDC ST-02; Severinghaus DOI CE-07; AGU landing) |
| New rows families N–S (2026-10-07) | **59** (QE 16, PP 5, PG 10, GE 9, SB 3, DI 16) |
| N–S reachable 2xx | **55** (51 × 200 incl. multi-locator rows; 4 × PubMed 203) |
| N–S HTTP 403 (DOI kept, not read) | **2** (QE-09, DI-12) |
| N–S secondary-cited (not retrieved) | **2** (PG-01, PG-10) |
| **Total bibliography rows (A–S)** | **108** |
| New rows families T–Y (2026-10-07, batch 3) | **74** (IX 16, ML 14, RP 10, GV 9, RN 10, GF 15) |
| T–Y reachable 2xx | **70** (64 × 200; 5 × 203 PubMed; 1 × 202 DOI) |
| T–Y blocked / 403 (locator kept, not read) | **3** (IX-05 MDPI 403; ML-08 CCI blocked; RN-07 AAAS 403) |
| T–Y secondary-cited (not retrieved) | **1** (GF-04) |
| T–Y vendor/trade-hosted (flagged) | **5** (IX-01 trade-body mirror; ML-13; ML-14; RN-06; RN-10 trade-body list) |
| **Total bibliography rows (A–Y)** | **182** |
| **Running verified-reachable (A–Y)** | **171** (46 + 55 + 70) |
| New rows families Z–AD (2026-10-07, batch 4) | **74** (MR 15, CP 15, RI 11, FP 18, SR 15) |
| Z–AD reachable / read | **65** (MR 13, CP 13, RI 9, FP 16, SR 14 — incl. 4 × PubMed 203; SR-04/06/07/13 read via fetch tool where curl gave 403/202) |
| Z–AD blocked / not read (locator kept) | **9** at b4 (MR-04, MR-09, CP-03, CP-14, RI-10, FP-06, SR-15 = 403; RI-11, FP-12 = 000) → **6** after b5 retry (MR-04 metadata only; MR-09; CP-03; FP-06; FP-12; RI-11) |
| Z–AD reachable but content via search/catalogue only (flagged) | **4** (MR-03, MR-10, MR-11, MR-14) |
| Z–AD vendor / secondary-hosted (flagged) | **7** (MR-12 secondary host; MR-13 vendor; MR-14 contractor; CP-15 consultancy; FP-08 community guide; FP-17 gurdwara host; SR-14 NWCG copy) |
| Reused, not re-added | RN-09, GV-04/07/09, CE-02, PM-03, ML-02/06/10, RP-01/07/10 |
| **Total bibliography rows (A–AD)** | **256** |
| **Running verified-reachable (A–AD)** | **236** (46 + 55 + 70 + 65) |
| New rows families AE–AH (2026-10-07, batch 5) | **96** (RG 36, SI 26, CO 21, FA 13) |
| AE–AH reachable / read | **88** (RG 34, SI 26, CO 15, FA 13 — incl. 4 read via fetch tool where curl gave 403/000: RG-19, RG-31, CO-04, FA-02) |
| AE–AH blocked / search only (locator kept, not counted) | **8** (RG-07, RG-30, CO-07, CO-08, CO-11, CO-13, CO-15, CO-21) |
| AE–AH reachable but content via headline/metadata/search only (flagged) | **7** (RG-08, RG-13, RG-28, SI-05, CO-06, CO-12, CO-18) |
| AE–AH secondary / vendor / reseller / news hosts (flagged) | **10** (RG-33 Aeternitas; RG-34 industry submission; RG-35 commercial blog; SI-04 everyspec; SI-07, SI-12, SI-14 reseller previews; FA-01 secondary host of official compilation; FA-08 republished; FA-11 news) |
| Batch-4 blocked rows retried (9) | **3 now read** (CP-14 fetch; SR-15 Crossref abstract; RI-10 Wayback) → added to verified. MR-04 citation confirmed (metadata only, not counted); MR-09 corroborated via SI-25/26 (not counted); **still blocked 4** (CP-03, FP-06 = 403; FP-12, RI-11 = 000) |
| **Total bibliography rows (A–AH)** | **352** |
| **Running verified-reachable (A–AH)** | **327** (236 + 88 + 3 retried) |
| New rows family AI (2026-10-07, flag resolutions) | **36** (FR genetics 21, FR governance 15) |
| AI reachable / read | **35** (30 × 200 direct; 5 × PubMed 203 with abstract via E-utilities: FR-08, FR-09, FR-12, FR-13, FR-14) |
| AI blocked / metadata only (locator kept, not counted, not used) | **1** (FR-35 SSRN 403) |
| AI secondary / news / abstract-only / mirror hosts (flagged) | **7** (FR-14 full text on secondary host; FR-17, FR-21 news; FR-19 abstract only; FR-20 news page reporting a 403 paper; FR-26, FR-27 CRS mirror) |
| **Total bibliography rows (A–AI)** | **388** |
| **Running verified-reachable (A–AI)** | **362** (327 + 35) |
| New rows families AJ–AL (2026-10-07, deepen + III.3 scenarios) | **68** (TD 30, CC 8, ES 30) |
| AJ–AL reachable / read | **62** (TD 29, CC 7, ES 26 — incl. 6 × PubMed 203; TD-09, TD-10, CC-05 read via fetch tool where curl gave 401/403) |
| AJ–AL blocked / no text (locator kept, not counted, not used for content) | **6** (TD-30 FEMA 403; CC-08 ontario.ca JS-only; ES-26 BAILII short page; ES-28 SCC Lexum 403/title only; ES-29 CanLII 403; ES-30 IASC GBV PDF returns HTML) |
| AJ–AL secondary / news / mirror hosts (flagged) | **5** (TD-01 gwern mirror of journal PDF; TD-15 mi.train.org HSEEP copy; CC-06 CBC news; ES-12 ReliefWeb copy; ES-17 UNHCR-hosted Sphere) |
| **Total bibliography rows (A–AL)** | **456** |
| **Running verified-reachable (A–AL)** | **424** (362 + 62) |
| New rows families AM–AN (2026-10-07, custody/training/margins + remains/faith pass 3) | **65** (CU 35, RF 30) |
| AM–AN reachable / read | **48** (CU 26, RF 22 — CU-08 and CU-26 text via fetch tool) |
| AM–AN blocked / no text / locator (kept, not counted) | **17** (CU-02, -03, -04, -13, -30, -31, -33, -34, -35; RF-07, -09, -13, -16, -18, -27, -29, -30) |
| AM–AN secondary / news / mirror hosts (flagged) | **6** (CU-15 trust policy copy of MHA Code; CU-16 NNSA FAQ on CACNP; RF-22 Dawn; RF-25 Indian embassy; RF-26 LITT mirror of UAE law; RF-06 headline only) |
| **Total bibliography rows (A–AN)** | **521** |
| **Running verified-reachable (A–AN)** | **472** (424 + 48) |
| Browser pass A/B (2026-10-07): blocked rows now read | **15** (ES-28, ES-30, TD-30, CC-08, MR-09, ST-02, RG-07, RG-30, CU-13, CU-30, CU-31, CU-35, RF-09, RF-16, RF-30) — RG-31, FA-02 confirmed (already counted) |
| Browser pass A/B: new rows (all read) | **4** (RG-37 Opinion 79 PDF; RF-31 GVOBl 2026/73; RF-32 juris; CU-36 Sky archive copy) |
| Browser pass C (2026-10-07): blocked rows now read / abstract-only | **12** (CE-07 abs; QE-09 abs; DI-12; IX-05 abs; RN-07; ML-08; CO-07; CO-11 via Wayback; CO-15 abs; CO-21 abs; FR-35 abs; RF-07) |
| Still not counted (blocked / secondary-cited / locator only) | **21** (2026-10-09: drop the A–M AGU entry — not a row) = A–M 0 + N–S 2 (PG-01, PG-10 secondary-cited) + T–Y 1 (GF-04 secondary-cited) + Z–AD 5 (MR-04, CP-03, FP-06, FP-12, RI-11) + AE–AH 2 (CO-08, CO-13) + AJ–AL 2 (ES-26 short page, ES-29) + AM–AN 9 (CU-02, CU-03 live URL, CU-04, CU-33, CU-34 short page, RF-13, RF-18, RF-27, RF-29) |
| **Total bibliography rows (A–AN, after browser pass)** | **525** (521 + 4) |
| **Running verified-reachable (after browser pass)** | **504** (525 rows − 21 not counted) *(2026-10-09 recount, phase4 audit O1: "AGU landing" is the read-at locator inside row CE-07, not a separate row; CE-07 was read (abstract) in batch C and is already counted in the 12. Verified = 525 − 21 = 504.)* |
| New rows family AO (TH, 2026-10-09 gap-fill) | **25** |
| AO reachable / read | **22** (TH-01, TH-02, TH-20 via mirrors; official host blocked or JS-only) |
| AO blocked (kept, not counted; [`browser-pass-worklist.tsv`](../../04-decisions/open-gaps.md)) | **3** (TH-12, TH-18, TH-19) |
| **Total bibliography rows (A–AO)** | **550** (525 + 25) |
| **Running verified-reachable (A–AO)** | **526** (504 + 22) |
| Still not counted (A–AO) | **24** (21 + 3) |
| New rows family AP (EB, 2026-10-09 evidence re-base) | **36** |
| AP reachable / read | **35** (EB-20 via mirror; EB-07 via National Policing Institute report; PubMed rows via E-utilities) |
| AP blocked (kept, not counted; [`browser-pass-worklist.tsv`](../../04-decisions/open-gaps.md)) | **1** (EB-21) |
| **Total bibliography rows (A–AP)** | **586** (550 + 36) |
| **Running verified-reachable (A–AP)** | **561** (526 + 35) |
| Still not counted (A–AP) | **25** (24 + 1) |
| New rows family AQ (GO, 2026-10-09 GAP-chapter outcome pass) | **52** |
| AQ reachable / read | **52** (GO-19 via PMC; GO-44 via IEA EBC PDF; rest E-utilities) |
| AQ blocked (kept, not counted) | **0** (blocked candidates not given rows; see [`phase5-gap-outcomes.md`](../../06-project-log/research-log/phase5-gap-outcomes.md) §5) |
