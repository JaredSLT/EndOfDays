# PART 1 — Prep 22. Training path: facility + tabletop + certification
<!-- /src -->

<!-- src: phase3-deepen-training-drills.md L26 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-deepen-training-drills-l26"></a>

##### 1.1 Skill decay: what the evidence says [T/S]

| Finding | Number (as published) | Source | Strength |
|---|---|---|---|
| Skill loss grows with non-use | d **−0.01** immediately after training → d **−1.4** after **>365 days** of non-use | Arthur et al. 1998 meta-analysis (TD-01) | **STRONG** |
| Which skills decay faster | Physical, natural, speed-based tasks decay **less**; cognitive and accuracy-based tasks decay **more**. Overlearning moderates decay | TD-01 | **STRONG** |
| Size of that meta-analysis | Abstract: 189 data points from **53** articles. Body text: **52**. **Cite as "52–53 articles"** | TD-01 | Note (internal inconsistency in source) |
| CPR / BLS decay | Skills decay "as early as **3 months**" after training. AHA recommends **booster training** and **spaced** learning | AHA 2020 education science (TD-02, TD-03, TD-04) | **STRONG** |
| Resuscitation knowledge vs skill | Knowledge and skills decay within **3–12 months**. Neonatal booster training should be **more often than every 2 years** | AHA 2020 highlights (TD-03) | **STRONG** |
| Advanced life support | Deterioration reported from **6 weeks to 2 years**. Most decay by **6–12 months**. **Skills decay faster than knowledge** | Yang et al. 2012 systematic review (TD-05) | **STRONG** |

**Plain take:** for perishable hands-on emergency skills, a booster every 1–3 months is evidence-aligned. A yearly check alone is too sparse for those skills. It is fine as an outer formal check.
<!-- /src -->

<!-- src: phase3-deepen-training-drills.md L39 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-deepen-training-drills-l39"></a>

##### 1.2 Recurrency models from regulated fields [T]

| Model | Rule (text read) | Source | What it teaches |
|---|---|---|---|
| Pilot recent experience | **3** takeoffs + **3** landings within preceding **90 days** to carry passengers. Instrument currency within **6 calendar months** | 14 CFR 61.57 (TD-06) | **Currency** = recent *use*, separate from *certification* |
| Pilot flight review | Flight review since the beginning of the **24th** calendar month before | 14 CFR 61.56 (TD-07) | Outer periodic check |
| Airline recurrent | Recurrent ground + flight training within **12 calendar months**. PIC recurrent flight training within **6 months** for some roles | 14 CFR 121.433 (TD-08) | Higher-stakes roles → shorter interval |
| Seafarer basic safety | Certificate of Safety Training revalidated every **5 years**. Refresher if sea service qualifies, full course otherwise | AMSA (STCW implementation) (TD-12) | Outer revalidation + "use it or redo it" |
| Hospital emergency program | Training + exercises reviewed; exercises **twice per year** | 42 CFR 482.15 (DR-02) | Floor for whole-program exercise |

**Pattern across all of them (STRONG):** a three-layer structure:
1. **Currency**: recent practice, short window (90 days–6 months).
2. **Recurrent check**: about 12 months.
3. **Full revalidation**: 2–5 years.
<!-- /src -->

<!-- src: phase3-deepen-training-drills.md L54 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-deepen-training-drills-l54"></a>

##### 1.3 Competence-based sign-off: how mature systems do it [T/S]

| System | Mechanism (text read) | Source |
|---|---|---|
| **US Navy PQS** | "PQS delineates the **minimum** knowledge, skills and abilities that an individual must **demonstrate** before standing watches." JQRs fill gaps where no PQS exists. Model managers keep PQS to the "minimum knowledge and skills necessary" | OPNAVINST 3500.34H, 1 Nov 2021 (TD-09) |
| **NWCG Position Task Books** | Trainee must have prerequisite experience **before** a PTB opens. **Evaluator** must be qualified in the position or supervise the trainee. **Final Evaluator** must be qualified in the position. **Only the home-unit Certifying Official certifies.** PTB valid **3 years**. Ratings: N/O, D, M, E, and **every task needs M or E**. Rare-event tasks (**R**) are assessed by **interview**. Simulation-allowed tasks are coded **S**. Experience ≥3 years old fails currency | NWCG "About PTBs" (TD-10, TD-11) |
| **STCW** | Revalidation tied to recent sea service or full re-course | TD-12 |
| **Aviation** | Currency (61.57) is separate from the certificate and the periodic review (61.56) | TD-06, TD-07 |

**Design take (STRONG for structure; PARTIAL for transfer to a sealed band):**
- Separate the roles: **trainer → evaluator → certifier**. The certifier must not be the person who trained you.
- Gate = **written + practical**, both observed, both recorded.
- Rare / catastrophic tasks (e.g., hull breach, mass casualty) cannot be "seen on the job". Use **simulation (S)** or **structured interview (R)** sign-off, as NWCG does.
- Tasks are rated, not hours counted.
<!-- /src -->

<!-- src: phase3-deepen-training-drills.md L69 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-deepen-training-drills-l69"></a>

##### 1.4 Instructor chain when teachers die (train-the-trainer) [T/S]

| Finding | Source | Strength |
|---|---|---|
| Train-the-trainer review: **18** studies; **13** showed positive effects (knowledge, behaviour or patient outcomes). Best = **blended, interactive, multifaceted** with support materials. Heterogeneity prevented meta-analysis; optimal blend unknown | Pearce et al. 2012 (TD-13) | **PARTIAL** |
| PQS / PTB: evaluator must hold the qualification. Certifying official is separate | TD-09, TD-10 | **STRONG** (practice) |
| P0-1: MVP needs **≥2 deep backups per critical skill** | Locked register P0-1 | Lock (existing) |

**Defaults:**
- **MUST** hold **≥2 qualified evaluators** for every critical skill. This applies P0-1's ≥2 backups to the *evaluator* role, not only the doer. Without it, the sign-off chain breaks at one death (TD-10 structure; **STRONG** logic from P0-1 + PTB rules).
- **MUST** keep written task books + rating records in the print cache (Prep 0 / P0-4). Then a new evaluator can be grown from the record if all qualified evaluators are lost (TD-09, TD-10; **PARTIAL**: no study of total evaluator loss found).
- **SHOULD** run train-the-trainer as blended + interactive (practice + feedback + printed materials), not lecture only (TD-13; **PARTIAL**).
- **MAY**, if no qualified evaluator remains, use a **two-person interim sign-off** (two most-experienced practitioners + recorded simulation) until a full evaluator re-qualifies. **SPECULATIVE**: extrapolated from PTB "R/S" codes. Flag at review.
<!-- /src -->

<!-- src: phase3-deepen-training-drills.md L83 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-deepen-training-drills-l83"></a>

##### 1.5 Cross-training depth [T]

| Finding | Source | Strength |
|---|---|---|
| Cross-training (positional clarification / modelling / rotation) improved **shared mental models**; coordination mediated performance gains | Marks et al. 2002 (TD-14) | **PARTIAL** (lab teams) |
| How deep cross-training must go: **evidence inconsistent; not settled** | TD-14 | Gap |

**Defaults:**
- **SHOULD** cross-train every member to at least "understand + assist" in each neighbouring critical role. This builds shared mental models (TD-14; **PARTIAL**).
- Full "deep backup" depth = **P0-1 ≥2 per critical skill** (lock). No study sets a higher or lower number. **Not settled beyond the lock.**
<!-- /src -->

<!-- src: phase3-deepen-training-drills.md L94 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-deepen-training-drills-l94"></a>

##### 1.6 Competence gates: the corrected outline rule (22.4) [T/S]

Prior outline text: "MUST revalidate competence gates **annually**." Evidence-based revision (**P0-10a**, ER 2026-10-07):

| Layer | Default | Basis | Strength |
|---|---|---|---|
| Initial gate | **MUST** pass written + practical, observed by a qualified evaluator, and certified by a separate certifier. Every task rated "meets" or "exceeds" | PQS / PTB (TD-09, TD-10) | **STRONG** |
| Currency (perishable emergency skills: CPR, fire, breathing apparatus, pressure/atmosphere response) | **MUST** do hands-on practice at least every **3 months**. **SHOULD** do monthly booster for these skills | AHA decay from 3 months (TD-02..TD-04); 61.57 90-day logic (TD-06) | **STRONG** (decay) / **PARTIAL** (exact month) |
| Recurrent check | **MUST** do a formal check every **12 months** | 121.433 (TD-08); outline's prior "annual" kept as this layer | **STRONG** |
| Full revalidation | **SHOULD** re-sit the full gate **≤3–5 years**, or sooner after a lapse in currency | PTB 3-yr validity (TD-10); STCW 5-yr (TD-12) | **STRONG** practice / range |
| Lapsed currency | **MUST** do a refresher + re-check before the person stands the role again | 61.57; STCW refresher-vs-full rule (TD-06, TD-12) | **STRONG** |
| Rare tasks | **MUST** sign off by simulation or structured interview | PTB codes S/R (TD-10) | **STRONG** |
<!-- /src -->

<!-- src: phase3-deepen-training-drills.md L107 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-deepen-training-drills-l107"></a>

##### 1.7 Facility vs tabletop (22.1–22.3) [E/T]

- HSEEP 2020 splits exercises into two groups (TD-15):
  - **discussion-based**: seminar, workshop, tabletop, game;
  - **operations-based**: drill, functional, full-scale.
- HSEEP recommends a **progressive** approach: from simple to complex.
- P0-10 (facility **and** tabletop both before closure certification) is **consistent** with HSEEP's two families. **Kept** (STRONG).
- Closure certification checklist (22.6) **SHOULD** require all of the following. Each step maps to an HSEEP exercise type (TD-15; **STRONG** structure):
  1. tabletop;
  2. single-function drills;
  3. ≥1 functional exercise;
  4. ≥1 full-scale exercise, with an AAR / Improvement Plan closed out.
<!-- /src -->

<!-- src: phase3-deepen-training-drills.md L120 | applies: Prep 22 | skip: 0 -->
<a id="src-phase3-deepen-training-drills-l120"></a>

