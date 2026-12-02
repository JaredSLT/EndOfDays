# Wave 1 — blocked-source recovery

Date: 2026-10-29. Scope: the browser-pass table in [open gaps §1](../../04-decisions/open-gaps.md) and the retrieval-failure list in [Wave 0 §4](wave0-inventory-2026-10-29.md). Quotes below are only from pages or files opened in this pass (Europe PMC, PMC HTML or XML, NTRS API or downloads, agency or repository PDFs, publisher landing pages, Internet Archive). Search snippets are not quoted. A law, treaty, code, or agency limit is marked PRECEDENT and is not turned into a habitat rule. No culture steps, drug-synthesis steps, or attack procedures are copied.

New bibliography IDs, used only where no row already exists: RV-01 van Doremalen 2020; RV-02 Paruthi 2016; RV-03 GAO-09-385 (the primary; EC-52 is the NNSA FAQ); RV-04 in-situ simulation review PMID 37725494; RV-05 WHO Housing and Health Guidelines overview page; RV-06 NTSB AAR-10/03; RV-07 NTSB AAR-90/06; RV-08 CERT Common Sense Guide, 7th edition; RV-09 NIOSH Pocket Guide entries for CO, ammonia, and ozone (archived HTML).

## TH-01 — FEMA NIMS 2017

Official PDF `https://www.fema.gov/sites/default/files/2020-07/fema_nims_doctrine-2017.pdf` returned HTTP 403. Open mirror `https://opencommons.org/images/b/bc/Fema_nims_doctrine-2017.pdf` returned HTTP 200, PDF, 133 pages, title *National Incident Management System*, FEMA, created 12 June 2017. Printed page numbers are the footers, not the PDF page index (printed page 1 is PDF page 11).

The worklist asked to confirm printed p. 13 (priorities) and pp. 32–33 (command, span, accountability). On this copy those topics are not on those printed pages. Priorities are on printed page 3. Span of control, command, and accountability are on printed pages 22–23, which are PDF file pages 32–33. Printed page 13 is resource ordering. Printed pages 32–33 are incident facilities, delegation of authority, IMATs, incident complexes, and Area Command.

Question: Crisis 0, Crisis 4, Crisis 25 standing orders and accountability. PRECEDENT (doctrine).

<!-- src: wave1-blocked-sources-2026-10-29.md L15 | applies: Crisis 0; Crisis 4; Crisis 25 | skip: 0 -->
- **TH-01** "Incident management priorities include saving lives, stabilizing the incident, and protecting property and the environment." (FEMA, *National Incident Management System*, October 2017, opencommons PDF, printed p. 3). — PARTIAL. PRECEDENT. Transfer: a sealed habitat can copy the priority order as doctrine, not as a measured survival result.
- **TH-01** "The optimal span of control for incident management is one supervisor to five subordinates; however, effective incident management frequently necessitates ratios significantly different from this." (same PDF, printed p. 22). — PARTIAL. PRECEDENT. Transfer: the 1:5 figure is guidance for an incident organization, not a tested crew size for a multi-generation habitat.
- **TH-01** "Effective accountability for resources during an incident is essential. Incident personnel should adhere to principles of accountability, including check-in/check-out, incident action planning, unity of command, personal responsibility, span of control, and resource tracking." (same PDF, printed p. 23). — PARTIAL. PRECEDENT. Transfer: check-in and a single reporting line transfer as an accountability pattern; the page does not measure how often people are missed.
<!-- /src -->

## IL-01 and IL-01-alt — ILO C138 Articles 6 and 7

OHCHR instrument page and NORMLEX both returned HTTP 403 to curl. Wayback capture of the NORMLEX English text returned HTTP 200 HTML and contains Articles 6 and 7. The same wording was opened as a PDF from `https://webapps.ilo.org/public/libdoc/ilo/1973/73B09_423.pdf` (HTTP 200 via fetch, 16 pages). ILO "at a glance" summary PDF (IL-02) also returned HTTP 200 and was not used for the article text.

Question: Crisis 13 duty ages. PRECEDENT. No habitat age rule is written from this text.

<!-- src: wave1-blocked-sources-2026-10-29.md L27 | applies: Crisis 13 | skip: 0 -->
- **IL-01** "This Convention does not apply to work done by children and young persons in schools for general, vocational or technical education or in other training institutions, or to work done by persons at least 14 years of age in undertakings, where such work is carried out in accordance with conditions prescribed by the competent authority, after consultation with the organisations of employers and workers concerned, where such exist, and is an integral part of—" a school-led course, an approved programme mainly in an undertaking, or a guidance programme (ILO C138, Article 6, PDF 73B09_423). — PARTIAL. PRECEDENT. Transfer: the article is a treaty exception for training, not evidence that age 14 is safe in a sealed habitat.
- **IL-01** "National laws or regulations may permit the employment or work of persons 13 to 15 years of age on light work which is— (a) not likely to be harmful to their health or development; and (b) not such as to prejudice their attendance at school, their participation in vocational orientation or training programmes approved by the competent authority or their capacity to benefit from the instruction received." (Article 7, paragraph 1, same PDF). — PARTIAL. PRECEDENT. Transfer: light work is defined by health and schooling, and the convention leaves the activity list to a competent authority.
<!-- /src -->

Article 7 paragraph 4 on the same PDF also allows a Member using the Article 2 developing-country age to substitute 12 and 14 for 13 and 15. That clause is precedent only.

## TH-12 — SDSU Hutterite bulletin

Curl of `https://openprairie.sdstate.edu/cgi/viewcontent.cgi?article=1673&context=agexperimentsta_bulletins` returned HTTP 403. The same URL opened by fetch as a PDF (8.6 MB, 24 pages), title *The Hutterites and Their Agriculture: 100 years in South Dakota*, J. Satterlee, bulletin, March 1980. On PDF page 6 the words "1" and "25" are adjacent glyph boxes on one line (xMin 178.26 then 181.41) before "to", so the reading is 125; pdftotext inserted a space.

Question: Prep 26 fission trigger.

<!-- src: wave1-blocked-sources-2026-10-29.md L40 | applies: Prep 26 | skip: 0 -->
- **TH-12** "To maintain the colony as an effective and viable organizational unit, a daughter colony is established at a new location when the original (mother) colony reaches a population from 125 to 150. Approximately half of the original population moves to the new location. The other half stays at the old colony site." (Satterlee 1980, SDSU bulletin, PDF p. 6; the bulletin cites Hostetler pp. 123–124 for the division note). — PARTIAL. Transfer: this is a described practice of one religious farming group, not a trial of habitat fission under closed life support.
<!-- /src -->

## TH-18 and TH-19 — IOM migration health PDFs

`https://www.iom.int/sites/g/files/tmzbdl2616/files/hap-2_pager_info-sheet_may-2025.pdf` returned HTTP 403. `https://publications.iom.int/system/files/pdf/migration-health-assessments.pdf` returned HTTP 403. A Wayback fetch of the assessments PDF returned HTTP 200 but the file was exactly 1,048,576 bytes and pdfinfo reported a missing trailer, so it is a truncated archive object, not a readable PDF. No core-services list and no MHA / PDMP / PEC timing was recovered. Question: Crisis 19 entry screening. Not recovered.

## GAMEO — Hutterian Brethren

`https://gameo.org/index.php?title=Hutterian_Brethren` returned HTTP 403. Wayback of that URL returned HTTP 404. Not recovered. The SDSU bulletin above is the text that was opened on colony division.

## TH-22 — Abramitzky 2011 JEP

`https://www.aeaweb.org/articles?id=10.1257/jep.25.1.185` returned HTTP 200 HTML (landing page, about 4,500 characters of visible text). `https://pubs.aeaweb.org/doi/pdf/10.1257/jep.25.1.185` returned HTTP 403. Unpaywall reported the DOI as not open access. The landing page states the three incentive problems and a membership count. It does not give exit rates or a shirking effect size.

Question: Prep 15 and Crisis 7.

<!-- src: wave1-blocked-sources-2026-10-29.md L58 | applies: Prep 15; Crisis 7 | skip: 0 -->
- **TH-22** "First, high-ability members have an incentive to exit equal-sharing arrangements to earn a wage premium—so-called \"brain drain.\" Second, low-ability individuals have an incentive to enter equal-sharing arrangements so that they can be subsidized by more-able individuals—so-called adverse selection. Third, in context of equal sharing, shirking and free-riding are likely to be prevalent. However, kibbutzim have survived successfully for the past century and currently consist of 120,000 members living in 268 kibbutzim." (Abramitzky 2011, JEP landing page, AEA). — PARTIAL. Transfer: equal sharing in a sealed habitat faces the same three incentives on this account, but this page does not measure how often people left or shirked.
<!-- /src -->

## RV-05 — WHO Housing and Health Guidelines 2018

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

## EC-29 — Burian checklist paper already in the bibliography

The worklist did not name a second URL (TLS error on an unnamed host). The NTRS API for `20060023295` (*The Challenge of Aviation Emergency and Abnormal Situations*, NASA/TM-2005-213462) returned HTTP 200 JSON. The abstract's first sentence is: "Emergency and abnormal situations occur on flights everyday around the world." The same response says crew response depends on several issues and names "(1) the design of non-normal procedures and checklists" before the field was truncated in the saved extract, so no further sentence is quoted. The design points used above are the NTSB's words in AAR-10/03, which cite a 2005 NASA report. Question: Crisis 0. No new Burian sentence beyond that opening.

## EC-11 — Cullen report text check

`https://www.hse.gov.uk/offshore/assets/docs/piper-alpha-public-inquiry-volume1.pdf` returned HTTP 200, PDF, 9.0 MB, 266 pages, title *The Public Inquiry into the Piper Alpha Disaster: Volume 1*. pdftotext of pages 10–12 returned no words. The official file is still an image scan. OCR quotes already tied to EC-11 were not re-checked. Question: Crisis 30. Not recovered as a text check.

## EC-blk-NCBI — Bookshelf HRO and hypoxic brain injury

`https://www.ncbi.nlm.nih.gov/books/NBK542883/` and `https://www.ncbi.nlm.nih.gov/books/NBK537310/` returned HTTP 200. The body fetched for the housing chapter on the same host was a reCAPTCHA page, and the housing fetch is the one whose bytes were inspected. No Bookshelf chapter text was read. Question: Crisis 0. Not recovered.

## EA-blk-MMWR, NIOSH HHE, CFC-113, HFC-134a, NFPA, news, misc

No stable URL was printed in the worklist for the remaining MMWR case series, the ice-rink HHE, the CFC-113 stacks document, or the HFC-134a chapter. NCBI Bookshelf for housing, opened as a stand-in for the HFC Bookshelf block, was a reCAPTCHA page (HTTP 200, not article text). NFPA official pages were not re-fetched; the worklist already recorded a script shell and a PDF mirror (EA-11) that was not re-opened. Reuters and CBS were not re-requested. ADS, the OSTI hydrogen report, memoryofantarctica.com, and the emcrit hypothermia PDF were not re-requested. Question: Crisis 2 and Prep 7. Not recovered in this pass. No new case numbers are quoted.

## EA-blk-Miami and LP-Navy

The NAVSEA USS Miami PDF was not given a direct URL in the worklist. It was not re-fetched. USNI Bonefish, the Navy major-fires review, and GAO-23-105481 were not re-fetched. Question: Prep 6 and Crisis 2 electrical fire. Not recovered.

## LA-19 — LLIS 1143

`https://llis.nasa.gov/lesson/1143` returned HTTP 200, 1,733 bytes, a JavaScript shell titled "Llis" with no lesson text. Wayback of the same URL returned HTTP 200, 3,773 bytes, the archive player shell, not the lesson. Question: Prep 7 oxygen-candle handling. Not recovered. LA-19 stays not quote-verified.

## LA-27 — Apollo 13 LiOH canister test

NTRS API `https://ntrs.nasa.gov/api/citations/19720021432` returned HTTP 200 JSON. The full-text download `19720021432.txt` returned HTTP 200 (117 KB) and the PDF returned HTTP 200 (20 MB). The text file is a broken scan OCR (split words, figure noise). Numeric intervals in that OCR are not quoted. The API abstract is readable.

Question: Prep 7 canister adapter.

<!-- src: wave1-blocked-sources-2026-10-29.md L170 | applies: Prep 7 | skip: 0 -->
- **LA-27** "The test verified the effectiveness of the emergency system and established that the canisters in the command module would provide ample carbon dioxide removal for the return of the Apollo 13 crew." (NTRS 19720021432 abstract, LeBlanc, *Apollo 13 LiOH canister breakthrough test*). — PARTIAL. Transfer: a ground replica showed the improvised lithium-hydroxide hookup could keep carbon dioxide down for that return; the abstract does not give the hours between canister changes, and the scan body is not reliable enough to supply them.
<!-- /src -->

The same abstract says the test also set the interval between canister changes so the crew did not need telemetry to decide, and that a replica was assembled in the flight vehicle. No hour figure is in the abstract.

## LP-ICES-OGA — TTU repository item

`https://ttu-ir.tdl.org/items/94ef8a56-6050-43ab-af9b-9b89ba02fafa` returned HTTP 202 with an empty body. No kilowatts per kilogram of oxygen were read. Question: Prep 7 and Prep 6. Not recovered.

## LP-44 — Sandia NEPO cable report

`https://digital.library.unt.edu/ark:/67531/metadc879359/m2/1/high_res_d/` returned HTTP 200 HTML titled "DAM" with an altcha widget, not the PDF. The OSTI API call did not complete (connection failure). The full report was not opened. The existing LP-44 abstract quote was not re-checked. Question: Prep 6 cable ageing. Not recovered.

## LP-33 — Butchers 2020

ScienceDirect PDF URL from Unpaywall returned HTTP 403. `https://research-information.bris.ac.uk/en/publications/understanding-sustainable-operation-of-micro-hydropower-a-field-s/` returned HTTP 200 HTML and includes the abstract. The relative PDF link on that page was not downloaded.

Question: Prep 6 micro-hydro staffing.

<!-- src: wave1-blocked-sources-2026-10-29.md L190 | applies: Prep 6 | skip: 0 -->
- **LP-33** "Technically, the results of the study showed that trained operators delivered a higher standard of maintenance, however, technical issues were identified that arise during the design, manufacture and installation phases." (Butchers et al. 2020, abstract on the University of Bristol repository page; 24 sites in Nepal). — PARTIAL. Transfer: a small plant stayed in better condition when a trained operator was present, and it was still exposed when that person left.
- **LP-33** "Inherent features of the site, such as rated power and the population density, internal resilience to short-term shock events (failure of components, insufficient collection of tariffs and departure of trained operators) and long-term external development (increased incomes, increased energy consumptions and growth in rural settlements) were found to affect the sustainability of plants." (same abstract). — PARTIAL. Transfer: loss of the trained operator is named as a short-term shock for village hydro, which is the staffing risk for a habitat hydro set.
<!-- /src -->

## LP-Jordan2017 and LP-Preger2020

Unpaywall listed Jordan et al. 2017 (DOI 10.1002/pip.2866) at `https://www.osti.gov/servlets/purl/1349023` and Preger et al. 2020 (DOI 10.1149/1945-7111/abae37) at `https://www.osti.gov/servlets/purl/1650174`. Both servlet requests failed at the connection (no HTTP status). `https://www.osti.gov/biblio/1650174` also failed on fetch ("error sending request"). IOP and ScienceDirect were not opened. No cycle-life table and no failure-mode shares were read. LG-08 (Jordan 2013) and LP-12 (2026 poster) were not re-opened. Question: Prep 6. Not recovered.

## LP-PEA — Princess Elisabeth Antarctica

No operator URL was named in the worklist. No download was completed. Question: Prep 6 turbine losses. Not recovered.

## LF-BIOS3 — OUP BIOS-3 paper, and the two papers already in the bibliography

Unpaywall for DOI 10.2307/1313164 (the BioScience citation often used for Salisbury, Gitelson, and Lisovsky) returned `is_oa` false and no PDF URL. That OUP PDF was not opened.

Europe PMC core records for the two papers already catalogued were opened. They are not the OUP PDF.

Question: Prep 9 closure and area.

<!-- src: wave1-blocked-sources-2026-10-29.md L211 | applies: Prep 9 | skip: 0 -->
- **LW-22** "The system included 2 experimentators and 3 phytotrons with plants (total sowing area of 63 m2)." and "The total closure of material turnover constituted 91%." and "A 5-months period did not affect their health." (Gitelson et al. 1989, Europe PMC abstract, PMID 11537393; complex volume stated as 315 m2 in the same abstract). — PARTIAL. Transfer: two people, 63 square metres of sown plants, and 91 percent material closure for five months is a real closed run, far short of a multi-generation habitat.
- **LW-23** "The 66.2% coefficient of closure achieved in \"BIOS-3\" facility experiments has been taken as a base value." (Manukovsky et al. 2005, Europe PMC abstract, PMID 16175682). — PARTIAL. Transfer: a later material-balance paper treats 66.2 percent as the BIOS-3 base, so the 91 percent gas-and-water figure and the diet-closure figure are not the same number.
<!-- /src -->

## LF-03 — Lunar Palace 365 bioRxiv

`https://www.biorxiv.org/content/10.1101/2021.01.12.426282v1.full.pdf` returned HTTP 200, PDF, 23 pages. Authors on the PDF: Yuming Fu, Zhihao Yi, Yao Du, Hui Liu, Beizhen Xie, and Hong Liu. Posted 14 January 2021. The HTML full-text URL also returned HTTP 200.

Question: Prep 9 closure and food fraction.

<!-- src: wave1-blocked-sources-2026-10-29.md L222 | applies: Prep 9 | skip: 0 -->
- **LF-03** "Our results demonstrated the BLSS had excellent stability with a material closure degree of 98.2%." (Fu et al., bioRxiv 2021.01.12.426282, abstract; 370 days, eight volunteers in two groups, shifts of 60, 200, and 105 days). — PARTIAL. Transfer: material closure near 98 percent was held for a bit over a year on Earth with crew handovers, not for a multi-generation sealed city.
- **LF-03** "The food regeneration rate in the system, calculated in dry weight, was 73% throughout the experiment (Fig. S5). In fresh weight, the regeneration rate was 83% instead, with a 100% plant-based food regeneration rate." (same PDF, results). — PARTIAL. Transfer: plant food can meet the plant portion of the diet while the whole diet, dry weight, is still about three quarters regenerated.
<!-- /src -->

The same PDF says urine recovery was 99.7 percent and solid-waste recovery 67 percent, oxygen stayed between 20.11 and 21.52 percent, and planting area was 120 square metres. Those figures are in the opened PDF.

## LF-19 — Kratky CTAHR PDF

`https://www.ctahr.hawaii.edu/hawaii/downloads/ThreeNon-CirculatingHydroponicMethodsForGrowingLettuce.pdf` returned HTTP 404. The Acta Horticulturae abstract page was not re-opened. Question: Prep 9 non-circulating hydroponics. Not recovered.

## LM-Wainwright — crude penicillin papers

Europe PMC records, opened this pass: PMID 3543562, PMC1139683, title "The history of the therapeutic use of crude penicillin," abstract length 0; PMID 3511336, PMC1139580, title "C.G. Paine and the earliest surviving clinical records of penicillin therapy," abstract length 0. Full-text XML for both returned HTTP 500. Europe PMC PDF render and the article HTML returned HTTP 403. NCBI OA utility for PMC1139580 returned HTTP 404. efetch XML for PMC1139683 returned HTTP 200 and 4,016 bytes, the publisher-blocked front matter, not the article body. No clinical outcome sentence was readable. Preparation steps were not sought. Question: Prep 32. Not recovered.

## Heatley 1944 and Moyer 1946

Unpaywall listed Heatley, *Biochemical Journal* 38:61 (1944), at `https://portlandpress.com/biochemj/article-pdf/38/1/61/737465/bj0380061.pdf`. That URL returned HTTP 403. No outcome sentence was read, and the assay method was not copied. A 1946 Moyer paper was not opened. LM-01 is the 1948 patent, already in the bibliography, and it was not re-fetched. Question: Prep 32 penicillin outcomes. Not recovered.

## RV-01 — van Doremalen 2020

Europe PMC full text `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7121658/fullTextXML` returned HTTP 200 (PMID 32182409). The Europe PMC search record had an empty abstract; the XML has the letter. Half-lives and detection times only.

Question: Crisis 6 and Crisis 19 surface hold.

<!-- src: wave1-blocked-sources-2026-10-29.md L247 | applies: Crisis 6; Crisis 19 | skip: 0 -->
- **RV-01** "The half-lives of SARS-CoV-2 and SARS-CoV-1 were similar in aerosols, with median estimates of approximately 1.1 to 1.2 hours and 95% credible intervals of 0.64 to 2.64 for SARS-CoV-2 and 0.78 to 2.43 for SARS-CoV-1." (van Doremalen et al. 2020, NEJM, PMC7121658). — PARTIAL. Transfer: aerosol viability on the order of an hour is a lab result at the conditions below, not a cabin clearance time.
- **RV-01** "the estimated median half-life of SARS-CoV-2 was approximately 5.6 hours on stainless steel and 6.8 hours on plastic." (same letter). — PARTIAL. Transfer: steel and plastic in a habitat airlock can still carry viable virus for many hours after the last contact in this experiment.
- **RV-01** "On copper, no viable SARS-CoV-2 was measured after 4 hours and no viable SARS-CoV-1 was measured after 8 hours. On cardboard, no viable SARS-CoV-2 was measured after 24 hours and no viable SARS-CoV-1 was measured after 8 hours." (same letter). — PARTIAL. Transfer: the letter gives a copper half-life only as "similar" for the two viruses and warns that the cardboard result is noisy, so the 4-hour and 24-hour detection cutoffs are the numbers to use.
<!-- /src -->

The same XML says the surfaces were held at 21 to 23°C and 40 percent relative humidity. Viable virus was detected up to 72 hours after application to plastic and stainless steel.

## RV-04 — in situ simulation review, PMID 37725494

Europe PMC core record returned HTTP 200, abstract 1,257 characters, no PMCID. Unpaywall reported the DOI 10.1097/SIH.0000000000000747 as not open access. The publisher page was not opened. The abstract is the text that was read. It does not give a pooled count across all studies; it gives the high end from the multimodality subset.

Question: Crisis 22 drills.

<!-- src: wave1-blocked-sources-2026-10-29.md L261 | applies: Crisis 22 | skip: 0 -->
- **RV-04** "A total of 2921 articles were retrieved through database searches and a total of 15 were deemed to meet the inclusion criteria." and "Using a multimodality approach with input from observers and participants from different professional backgrounds yielded the highest number of threats per simulation case (43 per case). Equipment was the most commonly reported threat (83%), followed by teamwork/communication (67%)." (Europe PMC abstract, PMID 37725494, *Simulation in Healthcare* 2024). — PARTIAL. Transfer: in-place drills in working emergency departments found latent equipment and teamwork faults, up to 43 in one case design; that is not a pooled rate for a habitat drill.
<!-- /src -->

## GO-44 — Cheung 2019

`https://escholarship.org/uc/item/2kd0135t` returned HTTP 202 with an empty body. `https://escholarship.org/content/qt2kd0135t/qt2kd0135t.pdf` returned HTTP 200, PDF, 25 pages.

Question: Prep 11 thermal model.

<!-- src: wave1-blocked-sources-2026-10-29.md L271 | applies: Prep 11 | skip: 0 -->
- **GO-44** "The accuracy of PMV in predicting OTS was only 34%, meaning that the thermal sensation is incorrectly predicted two out of three times." and "The accuracy of PMV was similarly low for air-conditioned, naturally ventilated and mixed-mode buildings." (Cheung et al. 2019, eScholarship PDF of the *Building and Environment* article, abstract). — PARTIAL. Transfer: a sealed cabin should not treat PMV as a reliable predictor of whether people feel hot or cold; the miss rate was similar across building types in this database.
<!-- /src -->

## NR-28 — Chaney and Hornbeck 2016

Unpaywall reported DOI 10.1111/ecoj.12309 as not open access. `https://scholar.harvard.edu/files/chaney/files/moriscos_chaney_hornbeck.pdf` returned HTTP 403. The OUP page was not re-opened. No effect size was read. Question: Crisis 20. Not recovered.

## NR-29 — Waldinger 2010

`https://researchonline.lse.ac.uk/id/eprint/68325/1/Waldinger_Quality%20matters_2016.pdf` returned HTTP 200, PDF, 46 pages. The cover page says it is the published version: *Journal of Political Economy* 118(4):787–831, 2010. The abstract uses "a full professor", not a hyphenated form.

Question: Crisis 20 loss of skilled people.

<!-- src: wave1-blocked-sources-2026-10-29.md L285 | applies: Crisis 20 | skip: 0 -->
- **NR-29** "A one-standard-deviation increase in faculty quality increases the probability of publishing the dissertation in a top journal by 13 percentage points, the probability of becoming a full professor by 10 percentage points, the probability of having positive lifetime citations by 16 percentage points, and the number of lifetime citations by 6.3." (Waldinger 2010, JPE, LSE published-version PDF, opening abstract). — PARTIAL. Transfer: losing high-quality teachers moved students' later output in this historical expulsion; it is not a measure of skill loss inside a sealed crew.
<!-- /src -->

## NR-27 — Hornung 2014 AER

`https://www.aeaweb.org/articles?id=10.1257/aer.104.1.84` returned HTTP 200 HTML. The PDF URL returned HTTP 403. Unpaywall's open file for this DOI was the online appendix (`20111335_app.pdf`), which was not used as the paper. The landing-page abstract has no percentage effect.

Question: Crisis 19 skilled arrivals.

<!-- src: wave1-blocked-sources-2026-10-29.md L295 | applies: Crisis 19 | skip: 0 -->
- **NR-27** "Exploiting this settlement pattern in an instrumental-variable approach, we find substantial long-term effects of Huguenot settlement on the productivity of textile manufactories." (Hornung 2014, AER 104(1):84–122, AEA landing-page abstract). — PARTIAL. Transfer: skilled immigrants left a long productivity mark in this historical case; the open page does not give the size of the effect.
<!-- /src -->

## NX-20 — Owens and de Weck 2016

AIAA DOI 10.2514/6.2016-5394 was not opened (prior 403). NTRS `https://ntrs.nasa.gov/api/citations/20160011570/downloads/20160011570.txt` returned HTTP 200, 73 KB of text, and the PDF returned HTTP 200. This is the same paper as GF-14 and NX-20.

Question: Prep 31 spares mass.

<!-- src: wave1-blocked-sources-2026-10-29.md L305 | applies: Prep 31 | skip: 0 -->
- **NX-20** "Over 13,000kg of on-orbit spares are provisioned to cover potential failures, and nearly 18,000kg are kept ready on the ground, to be flown if necessary; in total, over 31,000kg of spares are kept available to respond to maintenance demands." (Owens and de Weck 2016, NTRS 20160011570 text, citing Cirillo et al. for 2012–2020 ISS estimates). — PARTIAL. Transfer: a station that can still be resupplied already carries tens of tonnes of spares, most of which are not expected to be used; a habitat with no resupply cannot copy the ground half of that mass.
<!-- /src -->

## NX-19 — Prater 2017

Unpaywall reported DOI 10.1108/RPJ-09-2016-0142 as not open access. No author manuscript was opened. Question: Prep 31 printed parts. Not recovered.

## NX-12 and NX-13 — Staffell 2014 and Hamilton 2020

Unpaywall marked both open. The ScienceDirect PDF for Staffell returned HTTP 403 (an HTML block page, 1.2 MB). The Cell PDF for Hamilton returned HTTP 403. No abstract page was opened in this pass, so no new sentence is quoted. Question: Prep 6 wind ageing. Not recovered beyond the earlier OpenAlex notes, which were not re-read.

## NX-14 — Keil 2016

`https://iopscience.iop.org/article/10.1149/2.0411609jes/pdf` returned HTTP 200, PDF, 10 pages.

Question: Prep 6 battery calendar ageing.

<!-- src: wave1-blocked-sources-2026-10-29.md L323 | applies: Prep 6 | skip: 0 -->
- **NX-14** "Our study demonstrates that calendar aging does not increase steadily with the SoC. Instead, plateau regions, covering SoC intervals of more than 20%–30% of the cell capacity, are observed wherein the capacity fade is similar." (Keil et al. 2016, *J. Electrochem. Soc.* 163:A1872, open PDF, abstract). — PARTIAL. Transfer: storing lithium-ion cells a little fuller does not always age them faster; the fade sat on plateaus wider than 20 percent of capacity in these 18650 cells.
<!-- /src -->

## NX-15 — Mao 2017

`https://iopscience.iop.org/article/10.1149/2.0241714jes/pdf` returned HTTP 200, PDF, 16 pages.

Question: Prep 6 stored-cell ageing.

<!-- src: wave1-blocked-sources-2026-10-29.md L333 | applies: Prep 6 | skip: 0 -->
- **NX-15** "Three main sources of high-temperature capacity loss are identified: i) electrode dry-out due to gas formation (∼30%), ii) loss of cyclable lithium (∼10%) and iii) cathode active material loss (∼3%)." (Mao et al. 2017, *J. Electrochem. Soc.* 164:A3469, open PDF, abstract; high-temperature storage). — PARTIAL. Transfer: a hot stored pouch cell in this study lost capacity mostly because gas dried the electrode, not because the cathode vanished.
<!-- /src -->

## EB-21 — Siegel 2022

Unpaywall marked DOI 10.1016/j.chbr.2022.100227 open at a ScienceDirect PDF. That URL returned HTTP 403. `https://universaar.uni-saarland.de/bitstream/20.500.11880/34042/1/1-s2.0-S2451958822000616-main.pdf` returned HTTP 403. The DOAJ page returned a Cloudflare "Just a moment" interstitial on fetch. No pooled correlation was read. Question: Crisis 14 electronic monitoring. Not recovered.

## RV-02 — Paruthi 2016

Europe PMC abstract (PMID 27250809) does not contain the hour bands. NCBI efetch of PMC4877308 returned the front matter only ("publisher of this article does not allow downloading of the full text in XML form"). `https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4877308/` returned HTTP 200 HTML and the consensus recommendations are in the page text.

Question: Prep 14 and Prep 11 sleep.

<!-- src: wave1-blocked-sources-2026-10-29.md L347 | applies: Prep 14; Prep 11 | skip: 0 -->
- **RV-02** "Infants 4 months to 12 months should sleep 12 to 16 hours per 24 hours (including naps) on a regular basis to promote optimal health. Children 1 to 2 years of age should sleep 11 to 14 hours per 24 hours (including naps) on a regular basis to promote optimal health. Children 3 to 5 years of age should sleep 10 to 13 hours per 24 hours (including naps) on a regular basis to promote optimal health. Children 6 to 12 years of age should sleep 9 to 12 hours per 24 hours on a regular basis to promote optimal health. Teenagers 13 to 18 years of age should sleep 8 to 10 hours per 24 hours on a regular basis to promote optimal health." (Paruthi et al. 2016, PMC4877308 HTML, consensus recommendations). — PARTIAL. Transfer: these are consensus hour bands for children on Earth, including naps for the younger ages, not a measured result from a sealed cabin.
<!-- /src -->

The same page says recommendations for infants younger than 4 months are omitted because of wide normal variation and insufficient evidence, and that regularly sleeping fewer than the recommended hours is associated with attention, behavior, and learning problems, injuries, hypertension, obesity, diabetes, and depression.

## DL-32 — Fan 2025

`https://www.nature.com/articles/s41562-025-02259-6` returned HTTP 200 HTML. The abstract is on the page. The body is marked as subscription preview. No regression coefficient or percent change in output was on the open page.

Question: Prep 15 working time.

<!-- src: wave1-blocked-sources-2026-10-29.md L359 | applies: Prep 15 | skip: 0 -->
- **DL-32** "Analysis of pre- and post-trial data from 2,896 employees across 141 organizations in Australia, Canada, Ireland, New Zealand, the UK and the USA shows improvements in burnout, job satisfaction, mental health and physical health—a pattern not observed in 12 control companies." (Fan et al. 2025, *Nature Human Behaviour*, publisher abstract). — PARTIAL. Transfer: a paid four-day week improved well-being against 12 control companies in this non-random trial; the open page does not give the size of the productivity change.
<!-- /src -->

## DL-Rolls1981 and DL-Kramer2001

Europe PMC for PMID 7267792 and PMID 11358349 returned the titles and abstract length 0. Unpaywall for the DOIs that were guessed (10.1016/0031-9384(81)90014-9 and 10.1016/S0195-6663(01)00022-4) returned HTTP 404, so those DOIs are not confirmed. No intake or weight sentence was read. Question: Prep 35 and Crisis 7 menu variety. Not recovered.

## EB2-17 — Fischer 2020 respirator reuse

Europe PMC full text `PMC7454118` returned HTTP 200 XML (PMID 32491983). Decontamination method recipes are not copied. The reuse counts are the result.

Question: Crisis 6 respirator reuse.

<!-- src: wave1-blocked-sources-2026-10-29.md L373 | applies: Crisis 6 | skip: 0 -->
- **EB2-17** "Our results indicate that, in times of shortage, N95 respirators can be decontaminated and reused up to 3 times by using UV light and HPV and 1–2 times by using dry heat." (Fischer et al. 2020, *Emerging Infectious Diseases*, PMC7454118). — PARTIAL. Transfer: a lab cycle count, not a habitat wear trial; fit still has to be checked, and the same letter says ethanol and further heat cycles damaged filtration.
<!-- /src -->

## EB2-59 and EB2-60 — NASA IMM

Europe PMC full text `PMC8971481` (Antonsen et al. 2022, PMID 35361776) returned HTTP 200 XML. Walton and Kerstman 2020 (PMID 32493555) has an abstract on Europe PMC and no PMCID. Unpaywall reported that DOI as not open access.

Question: Prep 12 medical events per person-year. The opened full text does not state one lifetime rate per person-year. It states model outputs by mission length.

<!-- src: wave1-blocked-sources-2026-10-29.md L383 | applies: Prep 12 | skip: 0 -->
- **EB2-59** "The number of predicted medical events range from <20 in mission durations <180 days, to many hundreds for mission durations exceeding 180 days, regardless of the crew compliment size used in each simulation." (Antonsen et al. 2022, PMC8971481; spelling "compliment" is the paper's). — PARTIAL. Transfer: the model expects medical events to pile up past six months even when crew size changes, which is a planning load for a sealed crew and not a measured habitat rate.
- **EB2-59** "The results suggest that the missions simulated with duration <42 days will have between 0.3 and 1% likelihood of EVAC even with Unlimited ISS Medical Capability provided." (same paper). — PARTIAL. Transfer: even a well-equipped station model still has a small chance that a short mission meets evacuation criteria.
- **EB2-59** "A 2009 report suggested that the most common cause of musculoskeletal injuries was due to exercise (incidence 0.003 injuries per day aboard the ISS), but when crewmembers were performing EVA the incidence was 0.26 injuries per EVA mostly in hands and upper extremities." (same paper, citing that report; the paper says EVA injury is not inside the IMM). — PARTIAL. Transfer: exercise, not the cabin atmosphere, was the main musculoskeletal injury source in the cited ISS figure.
- **EB2-60** "Results of this analysis revealed that the forecasted risk values of pEVAC and pLOCL due to medical events were improved by using the IMM with the ISS PRA model instead of using data from prior sources in which these values were underestimated." (Walton and Kerstman 2020, Europe PMC abstract). — PARTIAL. Transfer: earlier ISS risk models were low on medical evacuation and death relative to this model; the abstract does not give the corrected probabilities.
<!-- /src -->

## EB2-54 — Rogozov 2009

Europe PMC title record, abstract length 0. `https://www.bmj.com/content/bmj/339/bmj.b4965.full.pdf` returned HTTP 403. `https://europepmc.org/article/MED/20008968` returned HTTP 403. Unpaywall reported the DOI as not open access. No case narrative was read. Question: Prep 12 single-doctor surgery. Not recovered.

## EB2-83 — Armstrong 1995

Europe PMC title record for PMID 7561206, abstract length 0. Unpaywall reported the DOI as not open access. No exposure or outcome sentence was read. Question: Crisis 6 hantavirus. Not recovered.

## EB-blk-Antarctic — Summers, Lugg, Edgar, Torjussen

No new full text or abstract was opened for these reviews. Question: Crisis 5 and Crisis 6 rates. Not recovered.

## EA-59 — Darby 2005 radon

Europe PMC abstract for PMID 15613366 (PMC546066) was opened. Full-text XML returned HTTP 500. The abstract carries the risk numbers the worklist asked for.

Question: Prep 7 radon.

<!-- src: wave1-blocked-sources-2026-10-29.md L408 | applies: Prep 7 | skip: 0 -->
- **EA-59** "The risk of lung cancer increased by 8.4% (95% confidence interval 3.0% to 15.8%) per 100 Bq/m3 increase in measured radon (P = 0.0007)." (Darby et al. 2005, Europe PMC abstract; 7,148 cases and 14,208 controls). — PARTIAL. Transfer: a sealed cabin that traps soil gas would be using a residential dose-response, not a habitat study; the same abstract says the relation looked linear with no threshold.
<!-- /src -->

The same abstract says that, absent other causes of death, lung-cancer risk by age 75 at usual radon of 0, 100, and 400 Bq/m3 would be about 0.4, 0.5, and 0.7 percent in lifelong non-smokers and about 25 times higher in cigarette smokers.

## EA-blk-Sandy — Hurricane Sandy ICU evacuation

No Europe PMC record was opened for this item in this pass, and the worklist gave no article URL. Not recovered. Question: Crisis 5 evacuation of dependent patients.

## EC-blk-Peel — PMC2127586

`https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2127586/` returned HTTP 200 HTML. Citation metadata on that page: title "Hunger strikes", author M Peel, *BMJ* 1997, an editorial. The fetched HTML did not yield an article body (no readable results paragraph after tag stripping). No outcome number is quoted. Question: the worklist row was "full text" without a chapter. Not recovered as a results quote.

## LS-NTRS-abs — CDRA, UPA, CHX, ECLSS, microbial anomalies

The named "abstract only" records were not given NTRS identifiers in the worklist. No new full text for those five records was downloaded in this pass. Owens (20160011570) and the LiOH memo (19720021432) were downloaded and are reported above. Question: Prep 7 and Prep 8 failure data. Not recovered for the five unnamed records.

## Cohen and Tilman 1996 — PMID 8966587

Europe PMC returned the title "Biosphere 2 and biodiversity: the lessons so far." and abstract length 0. Unpaywall for DOI 10.1126/science.274.5290.1150 reported not open access. No biodiversity or pollinator sentence was read. Question: Prep 9 and Prep 18, the Phase 6 gap on Biosphere 2 pollinators. Not recovered.

## Black 1966 — PMID 5965486

Europe PMC returned the title "Measles endemicity in insular populations: critical community size and its evolutionary implication." and abstract length 0. Unpaywall for the guessed DOI 10.1016/0022-5193(66)90161-5 returned HTTP 404, so that DOI is not confirmed. No critical-community-size number was read. Question: Prep 34 and Crisis 6 measles persistence. Not recovered.

## EA-gap-shelter — 1960s fallout-shelter occupancy trials

No DTIC or National Archives URL was opened. Question: Crisis 30 refuge endurance. Not recovered. Wave 0 classed this as a retrieval failure for a later archive search.

## EC-blk-premortem and EC-gap-cases

The premortem thesis URL was not named. It was not fetched. Kursk, Salyut 7, Soyuz 11, and Comandante Ferraz English primaries were not found in this pass; no archive URL returned a report. Question: Prep 28 and Crisis 30. Not recovered.

## True absences named in Wave 0 and not treated as blocked PDFs

Observation-check intervals versus self-harm (NR-cand-custody-checks), a national prophylactic-appendectomy rule (EB-gap-appx-1), and untreated adhesive-obstruction mortality (EB-gap-appx-3) stay in the absence list. They were not re-fetched. Obstruction after laparoscopic appendectomy was left for a later query, as Wave 0 required.

## Recovery table

| Source | Recovered | Not recovered |
|---|---|---|
| TH-01 NIMS 2017 | Printed p. 3 priorities; printed pp. 22–23 span and accountability (PDF pp. 32–33). Official host 403. | Printed p. 13 is not the priorities page; printed pp. 32–33 are facilities and area command. |
| IL-01 C138 Arts. 6–7 | ILO PDF and Wayback NORMLEX text. | OHCHR and live NORMLEX 403. |
| TH-12 SDSU Hutterites | 125 to 150 and half the people move. | Curl 403; fetch PDF succeeded. |
| TH-18, TH-19 IOM | — | Both PDFs 403; Wayback file truncated. |
| GAMEO | — | 403 and Wayback 404. |
| TH-22 Abramitzky | Landing-page incentive paragraph and 120,000 / 268. | Full PDF 403; no exit effect size. |
| RV-05 WHO HHG | Overview names crowding. | Grade and floor area; IRIS PDF was HTML; NCBI reCAPTCHA. |
| DL-ATUS | — | bls.gov 403. |
| LX-11 WHO Vol. 4 | PDF opened; title page readable. | Tables not in the text layer. |
| RV-09 NIOSH CO, NH3, ozone | Archived 2022 pocket-guide IDLH and REL. | Live CDC pages 403. |
| RV-03 GAO-09-385 | Skill-loss sentence, p. 15. | gao.gov 403. |
| RV-08 CERT 7th ed. | 3,000 cases; Ponemon footnote. | DTIC PDF host under maintenance. |
| Thresher USNI | — | 403. |
| RV-07 AAR-90/06 | CRM sentence, p. 76. | ntsb.gov host returned HTML. |
| RV-06 AAR-10/03 | 3-page checklist not finished; shorter cards. | — |
| EC-29 Burian | NTRS abstract opening only. | Unnamed TLS host not found. |
| EC-11 Cullen | Official PDF is an image scan. | No text layer on the pages checked. |
| NCBI Bookshelf | — | reCAPTCHA or unread. |
| MMWR, HHE, CFC-113, HFC-134a, NFPA, news, misc, Miami, Navy fires | — | No readable copy opened. |
| LA-19 LLIS 1143 | — | Script shell; Wayback shell. |
| LA-27 LiOH | NTRS abstract: test verified ample CO2 removal. | Scan OCR not quote-safe for numbers. |
| LP-ICES-OGA | — | HTTP 202 empty. |
| LP-44 Sandia NEPO | — | UNT DAM widget; OSTI connection failed. |
| LP-33 Butchers | Abstract: trained operators; departure shock. | Publisher PDF 403. |
| Jordan 2017, Preger 2020 | — | OSTI connection failed. |
| Princess Elisabeth | — | No file opened. |
| OUP BIOS-3 PDF | — | Unpaywall not OA. |
| LW-22, LW-23 | Abstracts re-opened: 91% and 66.2%; 63 m2. | Not the OUP PDF. |
| LF-03 Lunar Palace | 98.2% closure; 73% dry-weight food. | — |
| Kratky CTAHR | — | 404. |
| Wainwright PMIDs | Titles only. | Full text 500 / 403 / 404. |
| Heatley 1944, Moyer 1946 | — | Heatley PDF 403; 1946 paper not opened. |
| RV-01 van Doremalen | Half-lives and copper/cardboard cutoffs. | — |
| RV-04 in-situ review | Abstract: 15 studies; 43 threats in the richest case. | Full text not OA. |
| GO-44 Cheung | 34% PMV accuracy, similar across building types. | Item page HTTP 202 empty. |
| NR-28 Chaney | — | Author PDF 403; not OA. |
| NR-29 Waldinger | JPE abstract: 13, 10, and 16 percentage points; "a full professor". | — |
| NR-27 Hornung AER | Landing abstract: substantial productivity effects. | PDF 403; no effect size on the page. |
| NX-20 Owens | 13,000 kg on orbit and 18,000 kg on the ground. | AIAA DOI not opened. |
| NX-19 Prater | — | Not OA; no manuscript opened. |
| Staffell, Hamilton | — | Publisher PDFs 403. |
| NX-14 Keil, NX-15 Mao | Calendar-age plateaus; hot-storage loss shares. | — |
| EB-21 Siegel | — | PDF hosts 403; DOAJ interstitial. |
| RV-02 Paruthi | Hour bands by age. | XML full text withheld by publisher. |
| DL-32 Fan | Abstract n and direction of well-being change. | No effect size; full text paywalled. |
| Rolls 1981, Kramer 2001 | — | No abstracts; guessed DOIs 404. |
| EB2-17 Fischer | Reuse up to 3 times (UV, HPV) or 1–2 (dry heat). | — |
| EB2-59 Antonsen | Event counts by duration; EVAC 0.3–1% under 42 days; 0.003 injuries/day. | No single per-person-year lifetime rate. |
| EB2-60 Walton | Prior sources underestimated pEVAC and pLOCL. | No numeric probabilities in the abstract. |
| EB2-54 Rogozov | — | No abstract; BMJ PDF 403. |
| EB2-83 Armstrong | — | No abstract; not OA. |
| Antarctic reviews | — | Not opened. |
| EA-59 Darby | 8.4% per 100 Bq/m3. | Full-text XML 500. |
| Sandy ICU | — | No URL opened. |
| Peel PMC2127586 | Title only: hunger-strike editorial. | Body not in the HTML extract. |
| Five NTRS ECLSS abstracts | — | Identifiers not in the worklist; not downloaded. |
| Cohen & Tilman 1996 | — | No abstract; not OA. |
| Black 1966 | — | No abstract; DOI unconfirmed. |
| Fallout-shelter trials | — | No archive copy opened. |
| Premortem thesis; Kursk, Salyut 7, Soyuz 11, Ferraz | — | No primary opened. |

WAVE_STATUS: DONE
