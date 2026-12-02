# Research log — Emergencies track B add-on: prophylactic appendectomy before sealing (2026-10-09)

*Jot notes only. Research log; not chapter text. Written at integration (register [P0-32k](../../04-decisions/register.md#p0-32k)) to settle open item B5-17 in [Part 2](emergencies-B-biomedical-2026-10-09-part2-mci-medical.md#src-eb-b5-9). Abstracts fetched from PubMed E-utilities on the box 2026-10-09; Antarctic pages fetched by curl (HTTP 200); cache in `/workspace/appx/`. Every quoted fragment checked by script against the cached text (§5).*

---

<!-- src: emergencies-B-appendectomy-2026-10-09.md L10 | applies: Prep 12; Crisis 5; Prep 3 | skip: 0 -->
<a id="src-eb-appx"></a>

##### B5.9a Prophylactic appendectomy — evidence, arithmetic, verdict

###### Evidence

- **How often (risk to be prevented)**
  - EB2-52 Addiss 1990: "the lifetime risk of appendicitis is 8.6% for males and 6.7% for females"; highest incidence at "10-19 years (23.3 per 10,000 population per year)" — STRONG (US national discharge data).
  - EB2-99 Buckius 2012: "The annual rate of AA increased from 7.62 to 9.38 per 10,000 between 1993 and 2008." → all-age average ≈ 0.94 per 1,000 per year — STRONG (US national inpatient sample).
- **What happens without surgery**
  - EB2-91 Cochrane 2024 (13 RCTs, 3,358 people, uncomplicated cases): at one year "30.7% (95% CI 24.0 to 37.8; I2 = 80%; 9 studies, 1396 participants) of participants in the antibiotic group required appendectomy"; "It is uncertain whether there was any difference in mortality due to the very low-certainty evidence" — STRONG (trial base) / PARTIAL (habitat transfer: trials had a surgeon on hand for failures).
  - EB2-51 APPAC 5-year: "the likelihood of late recurrence within 5 years was 39.1%" — STRONG.
  - EB2-96 Andersson 2007: "spontaneous resolution of untreated, non-perforated appendicitis is common" — PARTIAL (review of observational data).
  - EB2-94 French nuclear submarines (Hornez 2009): for appendiceal abscess, "This nonsurgical treatment, based on intravenous administration of antibiotics, is successful in about 93% of the patients."; "The proportion of adult patients who need percutaneous drainage of abscesses is about 27%." — PARTIAL (closed-vessel analog; drainage still needs a skilled operator).
  - EB2-95 US Navy remote settings (Adams 1990): "A review of nine such cases treated with various antibiotic protocols was conducted and demonstrated good response in all patients." — PARTIAL (9 cases).
  - EB2-89 Berry & Malt 1984 (Fitz-era cases vs modern): "the overall mortality rate has declined from 26% overall (40% for surgery) to 0.8%"; "the current rate of perforation is 28%" — PARTIAL (historical series, pre-antibiotic).
  - EB2-90 Cooper 1986: "In 1890 the overall mortality was 26%"; of Fitz's cases treated without surgery, "observation was safer with a death" … "rate of 11%" — PARTIAL (secondary historical review; observation group was selected, no antibiotics).
- **What surgery costs**
  - EB2-88 Blomqvist 2001 (all 117,424 Swedish appendectomies 1987–96): 30-day deaths "decreasing to 0.07 at 20-29 years" per 1,000; "0.8 per 1,000 appendectomies after nonperforated appendicitis, 5.1 after perforated appendicitis" — STRONG (complete national cohort).
  - EB2-87 Andersson 2001 (245,400 open appendicectomies + matched controls): surgically treated small-bowel obstruction "1.30 per cent after 30 years of follow-up, compared with 0.003 per cent at 1 year and 0.21 per cent after 30 years of follow-up among the non-operated controls"; "The relation with age was J shaped, with the lowest risk at 20-39 years." — STRONG (national cohort; open surgery, all indications).
  - EB2-92 Behman 2021 (27,026 first adhesive obstructions, ages 18–80): "30-day mortality was 4.2% (n = 1146)" — STRONG (population cohort, with surgeons available).
  - EB2-93 Sakari 2020 (402 operated adhesive obstructions, median age 70): "early mortality (n = 21, 5.2%)" — PARTIAL (regional series, older patients).
- **Direct evidence on prophylaxis**
  - EB2-85 Davis 2016 systematic review: "No papers focused explicitly on prophylactic appendicectomy in asymptomatic patients."; "Prophylactic appendicectomy is rarely performed and not without risk." — PARTIAL (no trial exists).
  - EB2-86 Reyes 2021 NASA probabilistic risk model, 2.5-year Mars mission: "A slightly higher probability for the loss of crew life (pLOCL) was found in the no surgery group"; "this analysis does not support the prophylactic removal of appendix and/or gallbladder for spaceflight" — PARTIAL (model; closest analog: no evacuation, small crew).
- **Antarctic precedent (precedent only, not outcome evidence)**
  - EB2-97 Australian Antarctic Program: "doctors who are wintering at Australian Antarctic stations do have to have their appendix removed"; "This is because there is usually only one doctor on station during winter."; "The requirement dates from the 1950s, when an Australian Antarctic doctor got appendicitis on Heard Island." Everyone else keeps their appendix. — precedent.
  - EB2-98 AAD 2019 (Chief Medical Officer): "The Australian Antarctic doctors since 1950 have had to have their appendix out." — precedent.
  - EB2-97: "In 1961, a Russian doctor at Novolazarevskaya station removed his own appendix." (Rogozov; EB2-54) → the single-doctor failure mode is real — case only.
  - Gap: no Soviet/Russian or other national programme requirement found in a readable source; no outcome data from any programme.

###### Arithmetic — deaths per 1,000 adults over 30 years (own arithmetic; inputs above; habitat factors SPECULATIVE)

| Step | Low | High (cautious) | Basis |
|---|---|---|---|
| Appendicitis cases per 1,000 adults sealed at age 20–40, 30 years | 28 (0.94/1,000/yr × 30) | 86 (lifetime 8.6 %) | EB2-99, EB2-52 |
| No surgeon: share that fail antibiotics or recur | 30.7 % (1 yr) | 39.1 % (5 yr) | EB2-91, EB2-51 |
| No surgeon: death if antibiotics fail and no operation | 11 % | 26 % | EB2-90, EB2-89 (pre-antibiotic era → likely upper bounds) |
| No surgeon: death per case | 3.4 % | 10.2 % | product |
| **No surgeon: appendicitis deaths per 1,000** | **0.95** | **8.8** | 28 × 3.4 %; 86 × 10.2 % |
| One surgeon: death per case (hospital figure × habitat factor 1–5, SPECULATIVE) | 0.007 % | 2.6 % | EB2-88 (0.07 to 5.1 per 1,000) |
| **One surgeon: appendicitis deaths per 1,000** | **0.002** | **2.2** | product |
| Prophylaxis: operative deaths per 1,000 operated (healthy, before sealing, full hospital) | 0.07 | 0.8 | EB2-88 |
| Prophylaxis: extra operated bowel obstructions per 1,000 by 30 years | 10.9 | 10.9 | EB2-87 (1.30 % − 0.21 %; open surgery → likely an over-estimate for laparoscopy, no source) |
| Obstruction death with a surgeon | 4.2 % | 5.2 % | EB2-92, EB2-93 |
| Obstruction death with no surgeon (operation needed, none available) | 25 % | 50 % | no source → SPECULATIVE |
| **Prophylaxis harm per 1,000, one surgeon** | **0.53** | **1.37** | 0.07 + 10.9 × 4.2 %; 0.8 + 10.9 × 5.2 % |
| **Prophylaxis harm per 1,000, no surgeon** | **2.8** | **6.3** | 0.07 + 10.9 × 25 %; 0.8 + 10.9 × 50 % |

- No surgeon: prophylaxis averts 0.95–8.8 deaths per 1,000 and causes 2.8–6.3 → net from −5.4 to +6.0; the ranges overlap; no clear benefit — SPECULATIVE (arithmetic on STRONG/PARTIAL inputs).
- One surgeon: averts 0.002–2.2, causes 0.53–1.37 → net from −1.4 to +1.7; no clear benefit — SPECULATIVE.
- The obstruction risk that prophylaxis creates also needs a surgeon; so surgery before sealing does not remove the need for surgical skill inside — STRONG (EB2-87, EB2-92 mechanism).
- Children born inside cannot be operated on before sealing and carry the full lifetime risk (EB2-52) → only surgical capability protects them — STRONG (EB2-52).
- Sole surgical-capable person: if they get appendicitis there is no surgeon for them (3.4–10.2 % death per case) and the habitat loses its surgeon (Track B 'can take out the medic' factor; Rogozov) → consequence is community-wide, which is the reason the Australian programme removes only the wintering doctor's appendix (EB2-97, precedent) — PARTIAL (case + precedent).

###### Verdict and defaults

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
