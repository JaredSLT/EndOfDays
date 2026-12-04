# Research jot notes (3)
### Build before sealing — life-support research (P0-31)

#### From [`life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md)

<!-- src: life-support-power-2026-10-09.md L500 | applies: Prep 6; Prep 22 | skip: 0 -->
<a id="src-lp-6-5"></a>

##### 6.5 Training and roles (skills matrix)
| Role | Depth | Must be able to | Evidence |
|---|---|---|---|
| Everyone | [E] | Read the alarm panel; shed loads by tier; isolate power to an area; never open panels; respond to battery-gas or smoke alarm (leave, close door) | Existing Prep 6 drills; LP-46 |
| Power watchkeeper (≥3 people) | [T] | Daily readings; output vs expected (C29-2); swap fuses, breakers and modules; LOTO; test-before-touch; thermal scan | LP-33 (trained operators), LP-50 |
| Electrical technician (≥2) | [T]/[S] | Inverter/controller board swap; battery string isolation; IR testing; crimp/termination; genset service | LP-05, LP-08 |
| Battery/controls specialist (≥1 + understudy) | [S] | BMS configuration; capacity tests; firmware restore; propagation-safe module replacement | LP-17, LP-19 |
| Rotating machines (≥1 + understudy) | [S] | Bearing replacement; rewinding to good practice; induction-generator capacitor sizing | LP-30, LP-31 |
| Fuel/biogas operator (≥2) | [T] | Fuel testing and water draining; digester cleaning; H₂S safety | LP-34, LP-36, LP-39 |
- Operator departure is a known failure shock (LP-33) → [T] **MUST** have ≥2 trained people per role, and an understudy for every specialist role — PARTIAL.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L671 | applies: Prep 6; Prep 22 | skip: 0 -->
<a id="src-lp-8-1"></a>

##### 8.1 Evidence
- **LP-45** Bulzacchelli et al. 2007 (interrupted time series): "There is no evidence that the lockout/tagout standard decreased fatality rates relative to other trends" → the **rule on paper** didn't move population fatality rates — PARTIAL.
- **LP-46** Bulzacchelli et al. 2008: "Lockout procedures were not even attempted in the majority (at least 58.8%) of fatal incidents reviewed." → actually doing lockout is the protective behaviour — PARTIAL (case review).
- **LP-47** Parker et al. 2016 (160 businesses): the intervention raised LOTO procedure and programme scores → training and audits improve practice — PARTIAL (process outcome, not injury outcome).
- **LP-48** McCann et al. 2003: "Arc flash or blast caused 31% of electrical injuries among construction workers, but less than 2% of electrical deaths." → arc flash maims, shock kills — STRONG (large dataset).
- **LP-49** Arnoldo et al. 2004 (700 burn-centre admissions): mortality 5.3% high-voltage, 2.8% low-voltage, 1.1% arc flash — PARTIAL.
- **LP-50** Campbell & Dini 2015 (FPRF):
  - "nearly 6,000 fatal electrical injuries to workers in the U.S. between 1992 and 2013";
  - "work inappropriately performed on energized equipment is associated with a substantial share of electrical injuries";
  - "Many workers who experience electrical injury have insufficient training".
  - → STRONG (national data synthesis).
- **LP-51** Taylor et al. 2002 (occupational electrocutions): training is needed, including for non-electrical workers → PARTIAL.
- **LP-52** Kowalski-Trakofler & Barrett 2007 (MSHA arc reports): behavioural and organisational factors contribute → PARTIAL.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L689 | applies: Prep 6; Prep 22 | skip: 0 -->
<a id="src-lp-8-2"></a>

##### 8.2 Defaults — maintainer safety
| # | Default | Evidence | Label |
|---|---|---|---|
| E-1 | [T] **MUST** isolate, lock, tag and **test before touch** (with a proved tester) before any work beyond plug-in devices | LP-46, LP-50 | PARTIAL |
| E-2 | [T] **MUST NOT** work on energised conductors; live work is limited to measurement with rated meters and PPE | LP-50, LP-48 | STRONG |
| E-3 | [T] **MUST** use two-person work for battery strings, panels above 50 V DC/AC, and any switching on the critical bus | No outcome study; **MISSION TIEBREAK** | SPECULATIVE |
| E-4 | [E] **MUST** train every resident in basic electrical hazard recognition (don't open panels; isolate; call for help; shock first aid) | LP-51, LP-50 | PARTIAL |
| E-5 | [T] **MUST** audit LOTO practice (not just the written rule) quarterly | LP-45, LP-47; interval **MISSION TIEBREAK** | PARTIAL / SPECULATIVE (interval) |
| E-6 | [T] **MUST** wear arc-rated PPE, face shield and insulating gloves when operating or testing battery and main-bus equipment | LP-48, LP-49 | PARTIAL |
| E-7 | [E] Existing age gate: 18+ for hazardous voltage (Prep 6) | (existing) | (existing) |
<!-- /src -->

### Operate & fix — emergencies research (P0-32)

#### From [`emergencies-B-biomedical-2026-10-09-part2-mci-medical.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part2-mci-medical.md)

<!-- src: emergencies-B-biomedical-2026-10-09-part2-mci-medical.md L267 | applies: Crisis 5; Prep 12; Prep 22 | skip: 0 -->
<a id="src-eb-b5-11"></a>

##### B5.11 Defaults (proposed) — medical emergency, no doctor

| # | Default | Evidence | Label |
|---|---|---|---|
| B5-1 | **MUST** plan medical capacity for ≈4 recorded conditions per person per year, most of them injuries | EB2-55 (derived) | PARTIAL |
| B5-2 | **MUST** train every able adult in bleeding control, choking response and AED use, with skill refreshers every 90 days (*P0-32f 2026-10-09: adopted; Prep 22 rule 22.7-2 ≤6-month full refresher stays as the floor*) | EB2-36, EB2-32, EB2-61, EB2-38 | STRONG (bleeding/AED); PARTIAL (interval) |
| B5-3 | **MUST** place AEDs so any point can be reached and returned from in ≤2 min, plus a spare | EB2-32 | STRONG (AED benefit); placement MISSION TIEBREAK — SPECULATIVE |
| B5-4 | **MUST** stock tourniquets at 1 per 2 people + 1 at every bunk/work area and the MCI cache; apply before shock | EB2-33, EB2-35 | STRONG; count MISSION TIEBREAK — SPECULATIVE |
| B5-5 | **SHOULD** give TXA early for significant trauma bleeding per [T/S] protocol | EB2-37 | STRONG |
| B5-6 | **MUST** teach packing and pressure for trunk/junctional bleeding (tourniquets cannot help most survivable bleeding deaths) | EB2-34 | STRONG |
| B5-7 | **SHOULD** stock supraglottic airways and train [T] in them rather than relying on intubation | EB2-39 | STRONG |
| B5-8 | **MUST NOT** use blind finger sweeps for choking | EB2-38 | PARTIAL |
| B5-9 | **MUST** give 20 min of cool running water within 3 h for burns and never ration burn-cooling water | EB2-40, EB2-41 | STRONG |
| B5-10 | **MUST** give antibiotics for open fractures | EB2-42 | STRONG; timing PARTIAL (EB2-43) |
| B5-11 | **MUST** stock adrenaline auto-injectors at every zone point, clinic and galley; **MUST NOT** give IV adrenaline except [S] | EB2-44 | STRONG; counts MISSION TIEBREAK — SPECULATIVE |
| B5-12 | **MUST** give the first antibiotic dose within 1 h of suspected sepsis | EB2-45 | STRONG |
| B5-13 | **MUST** run organised stroke care (positioning, swallow screen, early rehab) from day 1; aspirin is an [S] decision without imaging | EB2-46, EB2-48, EB2-47 | STRONG / PARTIAL; aspirin rule MISSION TIEBREAK — SPECULATIVE |
| B5-14 | **SHOULD** use antibiotics-first for suspected appendicitis where surgery is unavailable, expecting ~1 in 3 to fail or recur | EB2-50, EB2-51 | STRONG (diagnosis by CT in trials → PARTIAL transfer) |
| B5-15 | **MUST** treat dental abscess by drainage or extraction first; antibiotics only for spreading or systemic infection | EB2-53 | PARTIAL |
| B5-16 | **SHOULD** give aspirin for suspected heart attack per stocked protocol | EB2-49 | STRONG |
| B5-17 | Prophylactic appendectomy before sealing → *decided P0-32k 2026-10-09: not for the general population; ≥2 surgical-capable people; role-holder rule — add-on `research/emergencies-B-appendectomy-2026-10-09.md`* | EB2-52, EB2-54 | **OPEN — user decision** |
<!-- /src -->

#### From [`emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md)

<!-- src: emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md L312 | applies: Crisis 5; Prep 3; Prep 22 | skip: 0 -->
<a id="src-eb-b8-8"></a>

##### B8.8 Defaults (proposed) — loss of the medic

| # | Default | Evidence | Label |
|---|---|---|---|
| B8-1 | **MUST** name a medical succession list ≥3 deep for each critical skill | EB2-54, EB2-57 | MISSION TIEBREAK — SPECULATIVE |
| B8-2 | **MUST** split medical-skilled people across air zones and shifts | EB2-57; B1-10 | MISSION TIEBREAK — SPECULATIVE |
| B8-3 | **MUST** keep printed, indexed protocols and paper medical records at each zone | — | MISSION TIEBREAK — SPECULATIVE |
| B8-4 | **MUST** refresh perishable skills every 90 days and verify certificates at sealing | EB2-61, EB2-58 | PARTIAL |
| B8-5 | **MUST** train every able adult in bleeding control, airway, CPR and AED | EB2-36 | STRONG |
| B8-6 | **SHOULD** reassign the medic's non-clinical duties to named deputies in advance | EB2-57 | PARTIAL |
<!-- /src -->

