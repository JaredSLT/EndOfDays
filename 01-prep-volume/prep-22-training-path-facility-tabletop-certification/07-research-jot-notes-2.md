# Research jot notes (2)
### From [`phase3-gapfill-custody-training-rebuild.md`](../../06-project-log/research-log/phase3-gapfill-custody-training-rebuild.md)

<!-- src: phase3-gapfill-custody-training-rebuild.md L105 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-gapfill-custody-training-rebuild-l105"></a>

##### 2. Rebuilding training and certification after all qualified evaluators are lost [T/S] — *chapters (2026-10-09):* Prep 22
<!-- /src -->

<!-- src: phase3-gapfill-custody-training-rebuild.md L107 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-gapfill-custody-training-rebuild-l107"></a>

###### 2.1 Evidence

| Finding | Source | Strength |
|---|---|---|
| GAO: NNSA "had lost knowledge" of Fogbank manufacture, "kept few records", staff "retired or left". NNSA reply: knowledge not lost, but staff departures complicated restarting production; product now "as good as, if not better than" the original | NNSA FAQ reproduced by Center for Arms Control (CU-16) | **STRONG** (both positions on record) |
| Fogbank "impurity was the secret" story | **Not verified** in text read | — |
| F-1 engine: every Apollo document is still on file, but design documents "cannot tell the entire story"; each engine was hand-built with "undocumented quirks"; re-learning required test firing of a real gas generator | Ars Technica 14 Apr 2013 (CU-17) | **STRONG** (reported case) |
| FAA **initial cadre** check pilots: a new programme starts with candidates who are already **fully qualified** crewmembers; they are trained, **evaluated and approved**, and training records must show completion | FAA 2d-12 (CU-18) | **STRONG** (regulatory practice) |
| Peer assessment: 48 studies; peer marks match teacher marks more closely when **global** judgments are made against **well-understood criteria** (r ≈ .69 seen in search only, not verified) | Falchikov & Goldfinch 2000, Rev Educ Res 70(3) (CU-19) | **STRONG** (meta-analysis) |
| Emergency credentialing: disaster privileges allowed, but **primary-source verification** of licensure as soon as the emergency is under control or **within 72 h**; medical staff must **oversee** each volunteer's performance | Joint Commission EM FAQ (CU-20) | **STRONG** |
<!-- /src -->

<!-- src: phase3-gapfill-custody-training-rebuild.md L118 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-gapfill-custody-training-rebuild-l118"></a>

###### 2.2 Defaults

- **[T] MUST** prevent the problem first: **≥2 qualified evaluators per critical skill** (P0-10a, already locked), held in **different shifts / modules / fission groups** so one accident cannot remove both. **STRONG** (P0-10a) / dispersal **PARTIAL** (inference).
- **[T] MUST** keep the written standard **plus the tacit record**:
  - video of performance;
  - the "quirks" log;
  - worked examples of pass and fail.
  - Documents alone failed for the F-1 and complicated Fogbank (CU-16, CU-17). **STRONG**.
- **[T/S] MUST**, if all evaluators are lost, rebuild by **initial cadre**:
  1. select the most experienced practitioners whose own records show the skill;
  2. have them check **each other** against the written standard and recorded examples;
  3. record each check;
  4. only then let them evaluate others.
  - Source: FAA 2d-12 pattern. **PARTIAL** (aviation regulator has an outside approver; the habitat substitutes the Revision Board).
- **[T] MUST** prove the rebuilt skill against a **physical or simulated test outcome**, not paperwork alone. Examples: the pump runs, the patient model is ventilated, the weld passes a bend test. Iterate until the outcome matches the record (F-1 test-firing; Fogbank requalification). **STRONG** (case lessons) / **PARTIAL** (transfer).
- **[T] SHOULD** use **peer assessment with global judgments on explicit criteria** during the rebuild. Avoid fine-grained point scoring by non-experts (Falchikov & Goldfinch). **STRONG** evidence / **PARTIAL** transfer.
- **[T] SHOULD** allow **interim practice under oversight** with a **verification deadline**. The model is Joint Commission disaster privileges: verify ≤72 h, oversee each act. Habitat version: an interim practitioner works only with a second person observing, until the cadre check is done (CU-20). **PARTIAL**.
- **Upgrade of prior default:** the previous "two-person interim sign-off" (MAY, **SPECULATIVE**, [`phase3-deepen-training-drills.md`](../../06-project-log/research-log/phase3-deepen-training-drills.md)) is now **SHOULD, PARTIAL**. It is supported by the initial-cadre, peer-assessment and disaster-privileges evidence above. Prior text is kept in that file.
- **Not settled:** no study measures how long a lost practical skill takes to rebuild from records alone. **Not settled** (no number given).

---
<!-- /src -->

### From [`phase5-gap-outcomes.md`](../../06-project-log/research-log/phase5-gap-outcomes.md)

<!-- src: phase5-gap-outcomes.md L25 | applies: Prep 22; Crisis 6; Crisis 22 | skip: 0 -->
<a id="src-phase5-gap-outcomes-l25"></a>

###### 1.2 Drills, exercises, after-action (Crisis 22, Prep 22; PPE practice for Crisis 6)

- **GO-10** Cook 2011 (meta-analysis, 609 studies, 35,226 trainees): vs no intervention, effect sizes "1.20 … for knowledge", "1.09 … for process skills", "0.50 … for direct effects on patients". → keep drilling (Crisis 22, Prep 22) — STRONG.
- **GO-11** Cook 2013 (meta-analysis, 289 studies, 208 RCTs): skills effect "0.66 for distributed practice", "0.68 for range of difficulty", "0.44 for feedback". → spread practice out; vary difficulty (Crisis 22, Prep 22) — STRONG.
- **GO-12** Sutton 2011 (RCT, 89 providers; 2-min boosters at 0/1/3/6 months): "Retention of CPR skills was 2.3 times … more likely after 2 trainings and 2.9 times … after 3 trainings"; instructor-led beat feedback-only "odds ratio: 0.41". → short frequent boosters between quarterly drills (Crisis 22, Prep 22, Crisis 5) — STRONG.
- **GO-13** Mileder 2023 (in-situ neonatal drills, 13 trainings, 8 years): "identifying 67 LSTs"; "Sixty-one (91.0%) … could be rectified by the next training"; LSTs fell with more trainings "r= -0,684". → run drills in the real module; log latent threats; fix by next drill (Crisis 22) — PARTIAL (single centre).
- **GO-14** Tomas 2015 (PPE removal, 435 simulations + intervention): contamination "in 200 (46.0%)"; training with fluorescent feedback cut it "60.0% before … vs 18.9% after", "sustained after 1 and 3 months (12.0% …)". → practise doffing with visual feedback (Crisis 6, Crisis 19, Crisis 22) — PARTIAL (quasi-experimental).
- **GO-15** Rose 2002 (Cochrane, psychological debriefing): "Single session individual debriefing did not reduce psychological distress nor prevent the onset of … PTSD"; one trial at one year "odds ratio 2.88"; "Compulsory debriefing of victims of trauma should cease." → hotwash = operational review only; no compulsory psychological debrief (Crisis 22, Crisis 10) — STRONG.
- **GO-16** Tuckey & Scott 2014 (RCT, 67 firefighters, group CISD): "less alcohol use" and better quality of life vs some arms, but "no significant effects on post-traumatic stress or psychological distress". → group debrief optional, not a PTSD preventive (Crisis 22, Crisis 10) — PARTIAL.
- **GO-48** von der Forst 2026 (Heidelberg MCI exercise; 91 simulated casualties, geotracked): "Overall triage accuracy was 75.4%. Undertriage occurred in 11.6% of category I". → exercises expose triage error rates; measure them (Crisis 22, Crisis 5) — PARTIAL (single exercise, benchmark).
<!-- /src -->

### From [`daily-living-sections-2026-10-09.md`](../../06-project-log/research-log/daily-living-sections-2026-10-09.md)

<!-- src: daily-living-sections-2026-10-09.md L649 | applies: Prep 22 | skip: 0 -->
<a id="src-daily-living-sections-2026-10-09-l649"></a>

##### Prep 22 §22.7 — First aid and CPR for everyone [E/T] (P0-30)

###### Evidence

- **DL-73** Hasselqvist-Ax et al. 2015 (Swedish registry, 30,381 arrests): "The 30-day survival rate was 10.5% when CPR was performed before EMS arrival versus 4.0% when CPR was not performed before EMS arrival"; adjusted "odds ratio, 2.15" → every resident is the first responder — STRONG
- **DL-12** Van de Velde et al. 2009 (systematic review): first-aid training "improved the quality of help for a bleeding emergency (relative risk 25.94"; programmes that also train helping behaviour raise helping rates — PARTIAL
- **DL-74** Onbasilar et al. 2025 (systematic review, 18 studies, school CPR): "a notable decline in skill retention was observed over time, with a particularly marked reduction in chest compression quality within 6 to 8 months post-training" — PARTIAL
- **DL-75** Lee 2026 (systematic review, 20 studies): "spaced training was generally associated with improved skill retention compared with single-session training"; feedback devices improved compression performance — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 22.7-1 | **MUST** train every able resident from school age in CPR and basic first aid, including how to overcome reluctance to help | DL-73, DL-12 | STRONG |
| 22.7-2 | **MUST** refresh CPR and first-aid skills at ≤6-month intervals in short spaced sessions with feedback manikins | DL-74, DL-75 | PARTIAL |
| 22.7-3 | **SHOULD** keep a first-aid kit in every household and work zone — **MISSION TIEBREAK** | tiebreak | SPECULATIVE |

###### Materials

- CPR manikins with feedback (adult, child, infant); AED trainers + AEDs.
- First-aid kits per household and work zone; training cards (print).

---
<!-- /src -->

