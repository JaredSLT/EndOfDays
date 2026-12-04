# Q143. Siegel, König & Lazar 2022

**Answer.** The journal PDF and the Saarland repository remained the blocked hosts. The author manuscript opened from OSF (`https://osf.io/r6nhe`, the manuscript linked from the project's OSF wiki for DOI 10.1016/j.chbr.2022.100227). Seventy independent samples, 233 effect sizes. Pooled correlations, with 95% CIs from the results text and Table 2:

| Outcome | k | e | N | r (95% CI) |
|---|---|---|---|---|
| Job satisfaction | 16 | 31 | 3,258 | −0.10 (−0.16, −0.04) |
| Stress | 34 | 77 | 8,194 | +0.11 (0.05, 0.17) |
| Performance | 32 | 108 | 9,497 | −0.01 (−0.06, 0.03) |
| Counterproductive work behavior | 11 | 17 | 2,815 | +0.09 (0.02, 0.16) |

Field studies: job satisfaction r = −0.13 (−0.20, −0.06); stress r = 0.16 (0.10, 0.23). This is workplace electronic monitoring, not a custody study. No device list is taken from the paper.

**Transfer.** PARTIAL. Do not justify electronic monitoring by a performance or satisfaction gain. The pooled performance correlation is null. Satisfaction is lower, stress and counterproductive behavior higher.

**RULE CHANGE candidate.** Crisis 14 can drop any leftover claim that monitoring improves performance. **EB-21** is no longer "not used," if the manuscript is accepted as the text. Not adopted in this file.

<!-- src: wave5a-security-governance-2026-10-29.md L296 | applies: Crisis 14; Prep 16 | skip: 0 -->
- **EB-21** Siegel R, König CJ, Lazar V 2022, author manuscript opened from OSF (journal PDF still 403). "electronic monitoring decreases job satisfaction, r = −.10, and increases stress, r = .11"; "no relationship between electronic monitoring and performance, r = −.01, but a positive relationship with CWB, r = .09." Table 2 CIs: satisfaction −0.10 (−0.16, −0.04); stress 0.11 (0.05, 0.17); performance −0.01 (−0.06, 0.03); CWB 0.09 (0.02, 0.16). k = 70 samples in the abstract; Table 2 splits them by outcome. — PARTIAL. Transfer: workplace monitoring did not raise performance and was associated with worse satisfaction, higher stress, and more counterproductive behavior.
<!-- /src -->

## Q144. CERT insider-threat guide

**Answer.** The sixth-edition PDF was not downloaded. The SEI library abstract was retrieved: recommendations from more than 1,500 cases, 21 practices, case studies of organizations that did not implement them. That is a practice guide built on a case corpus, not a controlled outcome of any control. No effect size was on the abstract. No practice list, no surveillance list, and no case narrative is copied. **EC-42** remains the 2005 case study already in the corpus and is not re-quoted.

**Query:** SEI library page for CMU/SEI-2018-TR-010; PDF not opened.

**Transfer.** None beyond "a case catalogue is not an outcome trial."

**no rule change.**

## Q145. Long-stay forensic care with no outside transfer

**Answer.** PARTIAL analog. Two PubMed abstracts were read. Neither is a sealed habitat.

PMID 31522205 (16 European countries): length of stay above average was tied to care pathways, resources, law, and sharing of expertise, not only to the person. PMID 37072743 (Geneva prison acute forensic ward, admissions in 2020): pre-trial cases had worse clinical change; the authors say those cases "could benefit from less restrictive clinical settings." Education and a borderline personality diagnosis, not a security design, were what related to length of stay in that model.

**Failure mode.** Where there is no outside transfer, the custodian and the person share the same air and the same small care staff. A less restrictive outside ward, which the Geneva abstract says some patients needed, does not exist. Illness, conflict, or loss of the custodian hits both. That is the failure mode. It is not a punishment design, and none is proposed.

**Transfer.** PARTIAL. P0-5b already says permanent custody without an outside transfer has no precedent at habitat scale. These abstracts say length of stay is partly the system's, and that the acute locked ward was a poor fit for some of the people in it.

**no rule change.**

<!-- src: wave5a-security-governance-2026-10-29.md L322 | applies: Crisis 9; Prep 16 | skip: 0 -->
- **SG-16** PMID 31522205, "External factors influencing length of stay in forensic services - a European evaluation", abstract via E-utilities. "this trend to increased admission length cannot be solely attributed to patient characteristics." Themes: "care and treatment pathways; resources; legal and systemic impact; and sharing expertise." — PARTIAL. Transfer: long stay is partly the pathway and the resources, not only the person.
- **SG-17** PMID 37072743, "Determinants of clinical outcome and length of stay in acute care forensic psychiatry units", abstract via E-utilities. "cases in pre-trial detention showed a worst clinical outcome." "they seem to be less performant for persons in pre-trial detention that could benefit from less restrictive clinical settings." — PARTIAL. Transfer: a locked acute ward inside a closed institution was a poor clinical fit for some detainees; a habitat with no outside ward cannot send them to that less restrictive setting. Shared air is the structural limit, not a regime to design.
<!-- /src -->

## Q146. Guard role expanded inside an isolated unit

**Answer.** No historical case that met the question was opened. A guard-role expansion inside an isolated unit, with an outcome and without tactics, was not in the pages read. Stanford-type simulations, atrocity narratives, and cases involving minors were not used.

**Query:** the Q128 search and the forensic abstracts did not supply this case. No further case page was opened.

**Transfer.** SPECULATIVE if a story is invented. PARTIAL only as a stated gap.

**no rule change.**

## Q164. Two-person rules, succession timers, return-to-normal

**Answer.** No trial was opened. None was expected. This wave did not open a new accident report on two-person rules, on a succession clock, or on criteria for returning to normal operations. The 5-minute succession timer and the two-person work rules already in the tiebreak file stay tiebreaks. **EC-11** is the existing Piper Alpha leadership gap and was not re-read this wave.

**no rule change.**

## Q165. Negotiator and decider

**Answer.** No outcome study was opened. PubMed "crisis negotiator incident commander separation outcome" returned an empty id list. Separating the negotiator from the decider stays a tiebreak.

**no rule change.**

## Q166. Multiplying ordinal risk scores

**Answer.** Cox 2008, PMID 18419665, abstract via E-utilities (Wiley full text 403). Risk matrices correctly and unambiguously compare less than 10 percent of random hazard pairs in his examples, can rate a smaller risk above a larger one, can be "worse than useless" when frequency and severity are negatively correlated, and do not allocate countermeasures. Inputs and outputs need subjective interpretation; different users can rate the same numbers in opposite ways. The abstract says little research validates matrices as actually improving decisions. **EC-02** and **EC-03** already say multiplying ordinal scales is mathematically flawed and that FMEA scores missed the failures that were in fact reported. No alternative score with outcome data was opened this wave. Near-miss counts remain the habitat's own data, as C-HA-3 already says. The 1–5 product is not a measured risk.

**Transfer.** STRONG as a mathematical criticism of ordinal products. PARTIAL as applied to the habitat's drill-tier product, which P0-32a already confines to attention order.

**no rule change.** Do not treat the product as a measured probability or as a fix priority.

<!-- src: wave5a-security-governance-2026-10-29.md L357 | applies: Prep 28; Crisis 0 | skip: 0 -->
- **SG-18** Cox LA Jr 2008, "What's wrong with risk matrices?", *Risk Anal* 28(2):497–512, PMID 18419665, abstract via E-utilities. "Typical risk matrices can correctly and unambiguously compare only a small fraction (e.g., less than 10%) of randomly selected pairs of hazards." "Risk matrices can mistakenly assign higher qualitative ratings to quantitatively smaller risks." "For risks with negatively correlated frequencies and severities, they can be 'worse than useless,' leading to worse-than-random decisions." "little research rigorously validates their performance in actually improving risk management decisions." — STRONG as mathematics. Transfer: an ordinal product is not a measured risk; EC-02 and EC-03 already showed hospital FMEA scores missing the failures that actually occurred.
<!-- /src -->

