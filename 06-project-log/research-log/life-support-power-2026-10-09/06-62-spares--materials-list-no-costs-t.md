# 6.2 Spares — materials list (no costs) [T]
| Item | Basis | Quantity rule (tiebreak unless noted) |
|---|---|---|
| Complete spare inverter per inverter type | LP-05 | ≥1 per type; ≥2 if a single type serves the critical bus |
| Inverter control boards, power boards, cooling fans, contactors | LP-05 ("control software", "various PCBs") | 2 sets per type |
| Charge controllers (MPPT) | LP-05 | 1 per 4 in service, minimum 1 |
| PV modules | LP-06 | ≥5% of installed |
| MC4-type connectors (one family) + crimp dies | LP-08 | ≥10% of installed count |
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
- Asset register with install date and expected life (existing 6.5-4).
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

---

## 7. Operate and fix when sealed (Crisis 29 expansion; Crisis 3 §3.3; Crisis 2)

<!-- src: life-support-power-2026-10-09.md L519 | applies: Crisis 29 | skip: 0 -->
<a id="src-lp-7-1"></a>

##### 7.1 Monitoring
- [E] **Daily:**
  - bus voltage;
  - state of charge per string;
  - generation by source;
  - battery-compartment temperature;
  - gas-alarm status (log on paper as well as electronically).
- [T] **Monthly:** actual vs expected output per source (existing C29-2, NX-12).
- [T] **Quarterly:**
  - thermal scan of all connections, breakers and inverter terminals under load;
  - sensor bump test;
  - generator full-load run.
- [S] **Annually:**
  - capacity test of each battery string (ISS tracked annual capacity, e.g., 113.1→111.0 Ah, LP-18);
  - IR test of feeders;
  - DC switch exercise (LP-08);
  - I-V curve of each PV string.
- **Intervals are MISSION TIEBREAKS** (no outcome study compares intervals) — SPECULATIVE.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L542 | applies: Crisis 29 | skip: 0 -->
<a id="src-lp-7-2"></a>

##### 7.2 Preventive-maintenance evidence summary
| Task | Evidence | Label |
|---|---|---|
| Exercise DC switches | LP-08: operating aged switches several times "reduced the resistance markedly" | PARTIAL |
| Clean and adjust lamps and reflectors | LP-01: "maintaining these high ratings over long time periods requires upkeep, such as periodic cleaning and adjustments to the lamp reflectors" | PARTIAL |
| Digester cleaning; mixer/valve upkeep | LP-34 (failure to clean was significant) | PARTIAL |
| Fuel water draining and testing | LP-39 | PARTIAL |
| Capacity tracking | LP-18 (annual capacity records) | PARTIAL |
| Cable condition monitoring | LP-44 | PARTIAL |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L556 | applies: Crisis 29; Crisis 3; Crisis 2 | skip: 0 -->
<a id="src-lp-7-3"></a>

