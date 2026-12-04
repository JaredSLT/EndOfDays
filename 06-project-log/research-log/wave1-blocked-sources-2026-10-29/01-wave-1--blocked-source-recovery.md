# Wave 1 — blocked-source recovery

Date: 2026-10-29. Scope: the browser-pass table in [open gaps §1](../../../04-decisions/open-gaps.md) and the retrieval-failure list in [Wave 0 §4](../wave0-inventory-2026-10-29.md). Quotes below are only from pages or files opened in this pass (Europe PMC, PMC HTML or XML, NTRS API or downloads, agency or repository PDFs, publisher landing pages, Internet Archive). Search snippets are not quoted. A law, treaty, code, or agency limit is marked PRECEDENT and is not turned into a habitat rule. No culture steps, drug-synthesis steps, or attack procedures are copied.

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

