# Verdict and defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| B5-17 | **MUST NOT** require prophylactic appendectomy of the general population: expected deaths averted and caused are of the same size and the ranges overlap, with or without a surgeon | EB2-52, EB2-87, EB2-88, EB2-91, EB2-86, EB2-85 | PARTIAL |
| B5-17a | **MUST** keep ≥2 people able to perform an appendectomy and adhesion surgery under anaesthesia (Prep 3 skills matrix; Prep 12 kit), because surgical skill cuts deaths per case from 3.4–10.2 % to ≤2.6 % and is the only protection for children born inside | EB2-88, EB2-89, EB2-90, EB2-91, EB2-52 | PARTIAL ; ≥2 = MISSION TIEBREAK — SPECULATIVE |
| B5-17b | **SHOULD** make prophylactic laparoscopic appendectomy before sealing a condition of holding a surgical role while fewer than 2 surgical-capable people exist (the person may decline the role, not be compelled) | EB2-97, EB2-98 (precedent only), EB2-54 (case) | **MISSION TIEBREAK** — SPECULATIVE |
| B5-17c | **MAY** offer voluntary prophylactic appendectomy to any adult before sealing, with informed consent that shows the numbers in this table | EB2-85, EB2-86 | SPECULATIVE |
| B5-17d | **MUST** stock the antibiotics-first pathway (B5-14), portable ultrasound and the obstruction kit (nasogastric tubes, IV fluids) for every case without an operation | EB2-91, EB2-94, EB2-95 | PARTIAL |
<!-- /src -->

---

## 5. Quote check

- Script: `/tmp/em/gen/qcheck_appx.py` (per-ID, normalised text) over this file against `/workspace/appx/` (PubMed abstracts `pmNNNN.txt`; `bristol.txt`; `aad_health.txt`; `aad_news.txt`) and `/workspace/ebsrc/abs/` for EB2-51, EB2-52.
- Result recorded in the integration audit (§13, P0-32).

## 6. Bibliography rows (added to `03-research-appendix/bibliography.md` §BC)

| ID | Citation | URL | HTTP | Strength | Notes |
|---|---|---|---|---|---|
| EB2-85 | Davis CR, Trevatt A, Dixit A, Datta V 2016, "Systematic review of clinical outcomes after prophylactic surgery", *Ann R Coll Surg Engl* 98(6):353-7, DOI 10.1308/rcsann.2016.0089, PMID 27023639 | https://pubmed.ncbi.nlm.nih.gov/27023639/ | eutils | PARTIAL (systematic review, no trials) | No direct evidence; adhesion case |
| EB2-86 | Reyes DP, Carroll DJ, Walton ME, Antonsen EL, Kerstman EL 2021, "Probabilistic Risk Assessment of Prophylactic Surgery Before Extended-Duration Spaceflight", *Surg Innov* 28(5):573-581, DOI 10.1177/1553350620979809, PMID 33339485 | https://pubmed.ncbi.nlm.nih.gov/33339485/ | eutils | PARTIAL (model) | Does not support prophylaxis |
| EB2-87 | Andersson RE 2001, "Small bowel obstruction after appendicectomy", *Br J Surg* 88(10):1387-91, DOI 10.1046/j.0007-1323.2001.01869.x, PMID 11578297 | https://pubmed.ncbi.nlm.nih.gov/11578297/ | eutils | STRONG (national cohort) | 1.30 % vs 0.21 % at 30 years |
| EB2-88 | Blomqvist PG, Andersson RE, Granath F, Lambe MP, Ekbom AR 2001, "Mortality after appendectomy in Sweden, 1987-1996", *Ann Surg* 233(4):455-60, DOI 10.1097/00000658-200104000-00001, PMID 11303128 | https://pubmed.ncbi.nlm.nih.gov/11303128/ | eutils | STRONG (national cohort) | CFR by age and diagnosis |
| EB2-89 | Berry J Jr, Malt RA 1984, "Appendicitis near its centenary", *Ann Surg* 200(5):567-75, DOI 10.1097/00000658-198411000-00002, PMID 6385879 | https://pubmed.ncbi.nlm.nih.gov/6385879/ | eutils | PARTIAL (historical series) | 26 % → 0.8 % mortality |
| EB2-90 | Cooper MJ 1986, "Appendicitis in Bristol — 100 years ago", *Bristol Medico-Chirurgical Journal* (December 1986) | https://pdfs.semanticscholar.org/d720/03ef52a86898289ac40afacc59f74d6e7139.pdf | 200 | PARTIAL (secondary history) | Fitz cases: observation 11 % deaths |
| EB2-91 | Doleman B, Fonnes S, Lund JN et al. 2024, "Appendectomy versus antibiotic treatment for acute appendicitis", *Cochrane Database Syst Rev* 4(4):CD015038, DOI 10.1002/14651858.CD015038.pub2, PMID 38682788 | https://pubmed.ncbi.nlm.nih.gov/38682788/ | eutils | STRONG (Cochrane, 13 RCTs) | 30.7 % surgery by 1 year |
| EB2-92 | Behman R, Karanicolas PJ, Nathens A, Gomez D 2021, "Hospital-level Variation in the Management and Outcomes of Patients With Adhesive Small Bowel Obstruction: A Population-Based Analysis", *Ann Surg* 274(6):e1063-e1070, DOI 10.1097/SLA.0000000000003739, PMID 31850993 | https://pubmed.ncbi.nlm.nih.gov/31850993/ | eutils | STRONG (population cohort) | 30-day mortality 4.2 % |
| EB2-93 | Sakari T, Christersson M, Karlbom U 2020, "Mechanisms of adhesive small bowel obstruction and outcome of surgery; a population-based study", *BMC Surg* 20(1):62, DOI 10.1186/s12893-020-00724-9, PMID 32252752 | https://pubmed.ncbi.nlm.nih.gov/32252752/ | eutils | PARTIAL (regional series) | Early mortality 5.2 % |
| EB2-94 | Hornez E, Gellie G, Entine F et al. 2009, "Is there still a benefit to operate appendiceal abscess on board French nuclear submarines?", *Mil Med* 174(8):874-7, DOI 10.7205/milmed-d-00-1509, PMID 19743747 | https://pubmed.ncbi.nlm.nih.gov/19743747/ | eutils | PARTIAL (closed-vessel analog) | Nonoperative ~93 % |
| EB2-95 | Adams ML 1990, "The medical management of acute appendicitis in a nonsurgical environment: a retrospective case review", *Mil Med* 155(8):345-7, PMID 2119012 | https://pubmed.ncbi.nlm.nih.gov/2119012/ | eutils | PARTIAL (9 cases) | All responded |
| EB2-96 | Andersson RE 2007, "The natural history and traditional management of appendicitis revisited: spontaneous resolution and predominance of prehospital perforations imply that a correct diagnosis is more important than an early diagnosis", *World J Surg* 31(1):86-92, DOI 10.1007/s00268-006-0056-y, PMID 17180556 | https://pubmed.ncbi.nlm.nih.gov/17180556/ | eutils | PARTIAL (review) | Spontaneous resolution common |
| EB2-97 | Australian Antarctic Program, "Do you need your appendix removed before you go?" (health page) | https://www.antarctica.gov.au/about-antarctica/people-in-antarctica/health/ | 200 | precedent | Wintering doctors only, since 1950s |
| EB2-98 | Australian Antarctic Program 2019, "Operation Antarctic Appendix" (news) | https://www.antarctica.gov.au/news/2019/operation-appendix-antarctica-calls/ | 200 | precedent | CMO quote |
| EB2-99 | Buckius MT, McGrath B, Monk J et al. 2012, "Changing epidemiology of acute appendicitis in the United States: study period 1993-2008", *J Surg Res* 175(2):185-90, DOI 10.1016/j.jss.2011.07.017, PMID 22099604 | https://pubmed.ncbi.nlm.nih.gov/22099604/ | eutils | STRONG (national sample) | 9.38 per 10,000 per year |
