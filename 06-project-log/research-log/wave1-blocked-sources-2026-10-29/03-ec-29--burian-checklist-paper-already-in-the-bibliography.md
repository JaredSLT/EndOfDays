# EC-29 — Burian checklist paper already in the bibliography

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

