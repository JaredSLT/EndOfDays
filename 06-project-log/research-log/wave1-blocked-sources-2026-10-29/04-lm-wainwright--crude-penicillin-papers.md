# LM-Wainwright — crude penicillin papers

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

