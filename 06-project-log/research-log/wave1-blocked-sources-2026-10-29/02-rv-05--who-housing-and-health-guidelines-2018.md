# RV-05 — WHO Housing and Health Guidelines 2018

`https://www.who.int/publications/i/item/9789241550376` returned HTTP 200 HTML. The overview says the guidelines, based on systematic reviews, give recommendations on inadequate living space (crowding), indoor temperature, injury hazards, and accessibility. It does not state the recommendation strength or a floor area. IRIS bitstream URLs for `9789241550376-eng.pdf` and the executive summary returned HTTP 200 but the body was a DSpace HTML shell (755 bytes), not a PDF. `https://www.ncbi.nlm.nih.gov/books/NBK535293/` returned HTTP 200 and the body was a reCAPTCHA challenge page, so the crowding table was not read. Web annex A redirect target on IRIS also returned the DSpace shell.

Question: Prep 4 space per person. The Strong grade and any square-metre figure were not recovered.

<!-- src: wave1-blocked-sources-2026-10-29.md L68 | applies: Prep 4 | skip: 0 -->
- **RV-05** "Based on newly commissioned systematic reviews, the guidelines provide recommendations relevant to inadequate living space (crowding), low and high indoor temperatures, injury hazards in the home, and accessibility of housing for people with functional impairments." (WHO publication page for *WHO Housing and health guidelines*, 23 November 2018). — PARTIAL. Transfer: crowding is in the guideline's scope, but this page does not give a floor area or an evidence grade for a sealed cabin.
<!-- /src -->

## DL-ATUS — BLS time-use tables

`https://www.bls.gov/tus/` returned HTTP 403 (Access Denied HTML, 1,323 bytes). No hours-per-day figures were read. Question: Prep 35 and Prep 15. Not recovered.

## LX-11 — WHO 2006 Guidelines, Volume 4

`https://iris.who.int/server/api/core/bitstreams/aac72370-9562-4545-92c7-19a2d03370c8/content` returned HTTP 200, PDF, 15.6 MB, 204 pages. The text layer identifies *WHO Guidelines for the Safe Use of Wastewater, Excreta and Greywater*, Volume IV, ISBN 92 4 154685 9. pdftotext of the whole file produced about 40 KB, almost all front matter and page numbers. Tables 4.2–4.6 were not in the text layer, so the earlier OCR figures were not re-checked against a clean text copy. Question: Prep 10. Not recovered as a quote check.

## RV-09 — NIOSH Pocket Guide, CO, ammonia, ozone

Live pages `https://www.cdc.gov/niosh/npg/npgd0106.html`, `npgd0028.html`, `npgd0476.html`, and the IDLH pages for CAS 630-08-0, 7664-41-7, and 10028-15-6 all returned HTTP 403. The 2005-149 pocket-guide PDF URL also returned HTTP 403. A 2023 Wayback snapshot of `npgd0106.html` is carbon tetrabromide, not carbon monoxide. The synonym index shows carbon monoxide at `npgd0105.html` (CAS 630-08-0). Wayback `id_` captures dated 1 January 2022 of `npgd0105.html`, `npgd0028.html`, and `npgd0476.html` returned HTTP 200 HTML. These are the archived pocket-guide pages, not a 2026 CDC confirmation.

Question: Prep 7 and Prep 10 alarm levels. PRECEDENT (agency limits).

<!-- src: wave1-blocked-sources-2026-10-29.md L86 | applies: Prep 7; Prep 10 | skip: 0 -->
- **RV-09** "IDLH 1200 ppm" and "NIOSH REL TWA 35 ppm (40 mg/m 3 ) C 200 ppm (229 mg/m 3 )" and "OSHA PEL TWA 50 ppm (55 mg/m 3 )" (NIOSH Pocket Guide, carbon monoxide, CAS 630-08-0, Wayback capture 2022-01-01 of npgd0105.html). — PARTIAL. PRECEDENT. Transfer: these are occupational limits for open workplaces, not a tested cabin set-point.
- **RV-09** "IDLH 300 ppm" and "NIOSH REL TWA 25 ppm (18 mg/m 3 ) ST 35 ppm (27 mg/m 3 )" and "OSHA PEL TWA 50 ppm (35 mg/m 3 )" (same guide, ammonia, CAS 7664-41-7, npgd0028.html, same capture). — PARTIAL. PRECEDENT. Transfer: ammonia from waste processing can be compared with these limits only as an outside benchmark.
- **RV-09** "IDLH 5 ppm" and "NIOSH REL C 0.1 ppm (0.2 mg/m 3 )" and "OSHA PEL TWA 0.1 ppm (0.2 mg/m 3 )" (same guide, ozone, CAS 10028-15-6, npgd0476.html, same capture). — PARTIAL. PRECEDENT. Transfer: a ceiling of 0.1 ppm is the archived occupational number for ozone, not a habitat trial of UV or ionisers.
<!-- /src -->

## RV-03 — GAO-09-385

`https://www.gao.gov/assets/gao-09-385.pdf` and `https://www.gao.gov/products/gao-09-385` returned HTTP 403. `https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-09-385/pdf/GAOREPORTS-GAO-09-385.pdf` returned HTTP 200 HTML, not the PDF. Wayback `https://web.archive.org/web/2017/https://www.gao.gov/assets/gao-09-385.pdf` returned HTTP 200, PDF, 35 pages, title *GAO-09-385 Nuclear Weapons: NNSA and DOD Need to More Effectively Manage the Stockpile Life Extension Program*. Only the skill-loss finding is quoted. Manufacturing steps are not copied.

Question: Prep 3 skill redundancy. EC-52 remains the FAQ row; RV-03 is the primary report.

<!-- src: wave1-blocked-sources-2026-10-29.md L98 | applies: Prep 3 | skip: 0 -->
- **RV-03** "In addition, NNSA had lost knowledge of how to manufacture the material because it had kept few records of the process when the material was made in the 1980s and almost all staff with expertise on production had retired or left the agency." (GAO-09-385, March 2009, p. 15 of the Wayback PDF). — PARTIAL. Transfer: a multi-generation habitat can lose a process when the people who ran it leave and the records are thin; the report is about one weapons-material restart, not a habitat factory.
<!-- /src -->

## RV-08 — CERT Common Sense Guide, 7th edition

`https://apps.dtic.mil/sti/pdfs/AD1150273.pdf` returned HTTP 200 HTML titled "Under Maintenance", not a PDF. `https://www.sei.cmu.edu/library/common-sense-guide-to-mitigating-insider-threats-seventh-edition/` returned HTTP 200 and states the corpus size. The PDF linked from that page, `https://www.sei.cmu.edu/documents/5777/5692_CSG_Book_20-optimized.pdf`, returned HTTP 200, 9.9 MB, 175 pages, title *Common Sense Guide to Mitigating Insider Threats, 7th Edition*, CERT National Insider Threat Center, 2022. Outcome counts only. Best-practice steps and incident methods are not copied. EC-42 remains the 2005 study.

Question: Prep 16 insider risk.

<!-- src: wave1-blocked-sources-2026-10-29.md L108 | applies: Prep 16 | skip: 0 -->
- **RV-08** "These evidence-based recommendations are based on our empirical research and analysis of 3,000 cases of insider threat." (CERT, *Common Sense Guide to Mitigating Insider Threats*, 7th ed., 2022, executive summary, p. iv). — PARTIAL. Transfer: the count is a case repository of prosecuted or liable insiders in ordinary organizations, not a rate inside a sealed crew.
- **RV-08** "The foundation of our work is the incident repository we maintain—a collection of over 3,000 cases of insider incidents in which the perpetrator was charged and convicted or found liable of a criminal or civil action." (same PDF, research section). — PARTIAL. Transfer: the series is limited to cases that became public legal actions, so quiet failures in a habitat would not be in this denominator.
- **RV-08** "Sixty percent of organizations surveyed by the Ponemon Institute in 2019 had at least twenty insider threat incidents per year. On average, a malicious insider can cost an organization $756,760 per incident [Ponemon 2020]." (same PDF, executive-summary footnote). — PARTIAL. Transfer: the survey is of outside organizations and a dollar cost, not a per-person-year rate for a closed crew.
<!-- /src -->

## EC-blk-Thresher — USNI Proceedings article

`https://www.usni.org/magazines/proceedings/2021/august/what-did-thresher-disaster-court-inquiry-find` returned HTTP 403. Not recovered. EC-10 (SUBSAFE hearing) was not re-opened. Question: Prep 28. Not recovered.

## RV-07 — NTSB AAR-90/06 (United 232)

`https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR9006.pdf` returned HTTP 200 HTML, not the report. `https://libraryonline.erau.edu/online-full-text/ntsb/aircraft-accident-reports/AAR90-06.pdf` returned HTTP 200, PDF, 129 pages. The text layer is OCR from a scan and is readable on the analysis pages used here.

Question: Crisis 1 crew coordination. The worklist had used Predmore (EC-35) because this PDF had been a stub.

<!-- src: wave1-blocked-sources-2026-10-29.md L124 | applies: Crisis 1 | skip: 0 -->
- **RV-07** "The Safety Board views the interaction of the pilots, including the check airman, during the emergency as indicative of the value of cockpit resource management training, which has been in existence at UAL for a decade." (NTSB AAR-90/06, United Airlines flight 232, analysis, printed p. 76 of the ERAU PDF). — PARTIAL. Transfer: a second qualified person in the control loop helped this crew talk through an untrained failure; it is one accident, not a habitat trial.
<!-- /src -->

## RV-06 — NTSB AAR-10/03 (US Airways 1549)

`https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1003.pdf` returned HTTP 200, PDF, 213 pages (ERAU mirror matched). EC-30 remains the FAA lessons page.

Question: Crisis 0 checklist length.

<!-- src: wave1-blocked-sources-2026-10-29.md L134 | applies: Crisis 0 | skip: 0 -->
- **RV-06** "according to postaccident interviews and CVR data, the flight crew did not complete the Engine Dual Failure checklist, which had 3 parts and was 3 pages long." (NTSB AAR-10/03, section 2.3.1). — PARTIAL. Transfer: a three-page abnormal checklist was not finished when altitude and time were short, which is the relevant constraint for a habitat emergency card.
- **RV-06** "Although the amendment allowed pilots to use one checklist, instead of several, for a dual-engine failure, it resulted in a lengthy checklist." (same section). — PARTIAL. Transfer: merging procedures into one card made the card too long for the event it was then used on.
- **RV-06** "Shorter checklists increase the likelihood that pilots can complete all pertinent items related to the emergency or abnormal situation without distracting them from other cockpit duties." (AAR-10/03, checklist-design discussion, printed p. 91). — PARTIAL. Transfer: the Board's finding supports short habitat cards with a way to leave a section that no longer fits, not a longer merged procedure.
<!-- /src -->

