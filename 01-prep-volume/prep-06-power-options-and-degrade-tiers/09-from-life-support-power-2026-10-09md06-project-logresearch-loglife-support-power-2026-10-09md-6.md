# From [`life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md) (6)
##### 6.2 Spares — materials list (no costs) [T]
| Item | Basis | Speculative until a named failure and a count exist (not a build quantity) |
|---|---|---|
| Complete spare inverter per inverter type | LP-05 | ≥1 per type; ≥2 if a single type serves the critical bus |
| Inverter control boards, power boards, cooling fans, contactors | LP-05 ("control software", "various PCBs") | 2 sets per type |
| Charge controllers (MPPT) | LP-05 | 1 per 4 in service, minimum 1 |
| PV modules | LP-06 | ≥5% of installed |
| One DC connector family + crimp dies | LP-08 | speculative until a named failure and a count exist |
| DC/AC fuses, breakers, isolators of each rating | LP-41 | ≥2 of each rating, ≥10% of installed |
| LED drivers (grow and room lights) | LP-03 | ≥20% of installed drivers |
| LED boards/fixtures | LP-03 (L70 50,000 h ≈ 5.7 yr continuous) | Stock for one full relamp by age over the mission |
| Battery cells/modules (LFP) | LP-13, LP-12 | One string's worth, stored part-charged and cool (NX-14/15) |
| Lead-acid or NiFe | LP-20 | Lead-acid replacement set every ~5 yr |
| Wind: blade set, bearings, yaw/brake parts, slip rings | LP-24, LP-29 | 1 set per turbine |
| Micro-hydro: bearings, belts, runner, capacitors (induction generator), controller | LP-31, LP-33 | 2 sets |
| Genset: filters, belts, injectors, starter, alternator brushes, coolant hoses | LP-39 | Maker schedule × mission length |
| Fuel: biocide, water-absorbing filters, sample jars | LP-39 | Per tank |
| Biogas: mixer, main valve, gas pipe, H₂S scrubber media | LP-34 | 2 sets |
| Gas sensors (H₂, CO, HF, H₂S, CH₄) + calibration gas | LP-10, LP-36, LP-53 | Spare head per sensor; calibration gas for the mission |
| Motor rewinding: magnet wire (several gauges), slot insulation, varnish, bearings | LP-30 | For the 3 most critical motor sizes |
| Cable: each size used, plus lugs and heat-shrink | LP-44 | ≥10% of installed length |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L453 | applies: Prep 6; Prep 5 | skip: 0 -->
<a id="src-lp-6-3"></a>

##### 6.3 Tools and test equipment (no costs) [T]/[S]
- **[E]:**
  - non-contact voltage indicator (backup only);
  - torch;
  - insulated screwdrivers.
- **[T]:**
  - CAT III/IV true-RMS multimeter (×3);
  - DC clamp meter (×2);
  - voltage tester with proving unit, for test-before-touch;
  - insulation-resistance tester;
  - thermal imaging camera;
  - battery analyser / impedance tester;
  - hydrometer (lead-acid);
  - torque wrenches;
  - crimp tools with matched dies;
  - lockout kit (locks, hasps, tags) per person.
- **[S]:**
  - isolated oscilloscope;
  - PV I-V curve tracer;
  - power-quality logger;
  - earth/isolation tester;
  - coil-winding jig;
  - growler / surge tester for motors;
  - bearing pullers;
  - soldering/rework station;
  - spare laptop with inverter/BMS software and cables (inverter faults often sit in "the control software", LP-05).
- Gas: portable 4-gas meter plus HF tubes or sensor.
- Arc-flash PPE and insulating gloves (with glove tester), sized per maintainer.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L486 | applies: Prep 6; Prep 33 | skip: 0 -->
<a id="src-lp-6-4"></a>

##### 6.4 Documentation [T]
- Single-line diagram on paper, posted at each panel.
- Breaker/isolator schedule.
- Cable schedule.
- As-built photos.
- Maker manuals on paper plus offline copies.
- Firmware images and configuration backups for every inverter, BMS and controller.
- Commissioning baselines for fault-finding: IR values, string I-V curves, battery capacity, thermal images.
- Asset register operative columns: install date, last inspection, and leak trend. The expected-life column stays blank until a cited source exists.
<!-- /src -->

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

