# Prevention & drills — emergencies research (P0-32) (2)
#### From [`emergencies-B-biomedical-2026-10-09-part1-infection.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part1-infection.md)

<!-- src: emergencies-B-biomedical-2026-10-09-part1-infection.md L143 | applies: Prep 7; Prep 12; Prep 23; Crisis 22 | skip: 0 -->
<a id="src-eb-b1-7"></a>

##### B1.7 Prevention and preparedness — infectious outbreak (shared air)

- **Prep counterpart:** Prep 7 (air: HEPA on main loop, isolation-room exhaust, UV), Prep 10 (hygiene), Prep 12 (isolation room, PPE), Prep 23 (PPE stock), Prep 25 (quarantine module).
- **Design (Prep 7) MISSION TIEBREAK:** each air zone able to run on its own filtration; a dedicated isolation room with HEPA exhaust returning to the main loop; upper-room UV in clinic, isolation room, galley and sleeping corridors; spare portable HEPA units = 1 per 10 people + 2 (cautious).
- **Drills:** existing quarterly quarantine drill (P0-20c) + practise building an expedient isolation zone in ≤ 3 h (EB2-07 benchmark) once a year; tissue test for airflow direction at every drill.
- **Supply list (no costs):** fitted respirators (disposable + elastomeric with spare filters), fit-test kit, surgical masks, gloves (2 sizes per person), washable gowns + disposable gowns, eye protection, portable HEPA units + spare filters, upper-room UV fixtures + spare lamps + UV meter, clear plastic sheeting + tape + zip doors, tissue/smoke test sticks, thermometers (non-contact + clinical), pulse oximeters, soap, hand rub (existing Prep 32), bleach for outbreak cleaning only, infectious-waste bags, line-list forms and epidemic-curve sheets (printed).
<!-- /src -->

#### From [`emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md`](../../06-project-log/research-log/emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md)

<!-- src: emergencies-B-biomedical-2026-10-09-part3-poison-psych-medic.md L80 | applies: Prep 7; Prep 12; Prep 35; Crisis 22 | skip: 0 -->
<a id="src-eb-b6-6"></a>

##### B6.6 Prevention and preparedness — poisoning

- **Prep counterpart:** Prep 7 (gas monitoring), Prep 12/32 (antidotes, oxygen), Prep 35 (cleaning products, daily living), Prep 25/fermentation chapters (methanol).
- **Design:** CO alarms in every sleeping area and every space with an electrical or heat hazard, separate from the life-support sensors (independent alarm; MISSION TIEBREAK — cautious, EB2-62 shows deaths cluster in sleep).
- **Cleaning chemistry rule:** one approved cleaning product list; bleach and ammonia-containing products never stored together; mixing banned and taught (EB2-67, EB2-68).
- **Supplies:** CO alarms + spares + batteries, CO-oximeter [T/S] (MISSION TIEBREAK), oxygen and masks, fomepizole (and pharmaceutical ethanol as backup) for methanol, activated charcoal (limited, [S] use only), eye-wash stations at chemical stores, chemical spill kits, safety data sheets printed.
- **Drill:** CO alarm drill at night (yearly) with head count.
<!-- /src -->

#### From [`emergencies-C-framework-human-2026-10-09.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md)

<!-- src: emergencies-C-framework-human-2026-10-09.md L112 | applies: Prep 4; Prep 7 | skip: 0 -->
<a id="src-ec-3-1"></a>

##### 3.1 Compartmentalization and zoning
**What happens.** Smoke, toxic gas, pressure loss and fire spread through open paths in seconds to minutes; in a closed habitat fans speed it.
- Mir 1997 fire: "this smoke 'was a magnitude about 10 times faster than I would expect a fire to spread on a space station" (Linenger, EC-18); fans "continually circulate the air" (EC-18).
- Closed doors (UL FSRI full-scale): open bedroom 260 °C (500 °F), 6,000 ppm CO, "Fatal within 10-15 minutes"; closed bedroom 38 °C (100 °F), 600 ppm CO, "Fatal within 2-3 hours"; hallway 10,000 ppm CO, "Fatal within 1-3 minutes" (EC-37; numbers read from the same table). Earlier tests: closed-door rooms "had average temperatures of less than 100 degrees Fahrenheit versus 1000+ degrees in the open-door rooms" (EC-38). → **STRONG** (controlled full-scale tests).
- Mir 1997 collision: to seal the holed Spektr module the crew met "masses of tubes and cables that had been routed through the hatch"; "all the covers had been tied out of the way"; they "wasted about a minute" on one cover (EC-19). → **PARTIAL** (single case; clear mechanism).
- ISS: grew to "over a dozen isolatable segments" (EC-24); crews never close "a hatch between themselves and their return vehicle", because "hatch mechanisms can fail shut" (EC-24).

**Immediate actions.** [E] close the door behind you as you leave · [E] never close a door between yourself and your refuge / exit · [T] stop ventilation to and from the affected zone (fan/damper isolation) · [T] isolate power and feeds into the zone from outside it.

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-1 | **MUST** divide the habitat into compartments that can each be closed smoke-tight and (where the hull allows) pressure-tight in ≤10 s by one untrained person, from both sides | EC-37, EC-38 (doors); EC-19, EC-24 | STRONG (doors vs smoke/heat) / PARTIAL (pressure) ; 10 s = MISSION TIEBREAK |
| C-DP-2 | **MUST NOT** route permanent cables, hoses or ducts through compartment doors / hatches; use bulkhead pass-throughs or quick-disconnects at the door | EC-19 | PARTIAL (case) |
| C-DP-3 | **MUST** keep every hatch cover / door free to close (no tie-backs that need tools) and test closure monthly in the Crisis 22 drill (*P0-32e 2026-10-09: monthly hatch-closure test added to the Crisis 22 monthly drill; Prep 22 every-3-months refuge-equipment operation kept*) | EC-19 | PARTIAL ; monthly = MISSION TIEBREAK |
| C-DP-4 | **MUST** give every occupied compartment two independent routes to two different refuges | EC-18 (fire blocked one escape path; "a way of escape for only three of the six men"); EC-24 | PARTIAL |
| C-DP-5 | **MUST** be able to shut ventilation fans and dampers per zone, locally and remotely | EC-18 | PARTIAL |
| C-DP-6 | **SHOULD** teach *close the door behind you* [E] from early childhood and sleep with bedroom doors closed | EC-37, EC-38 | STRONG |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L135 | applies: Prep 4; Prep 7; Crisis 30 | skip: 0 -->
<a id="src-ec-3-2"></a>

##### 3.2 Safe havens and refuges
**What happens.** People gather where they feel safe. If that place is not built and tested as a refuge, it can become the place they die.
- Piper Alpha (EC-11): "a large number of men congregated near the galley on the top level of the accommodation. Conditions there were tolerable at first but deteriorated greatly owing to the entry of smoke." "At no stage was there 3 [sic] systematic attempt to lead men to escape from the accommodation. To remain in the accommodation meant certain death." Of 226 aboard, 165 died (plus 2 rescuers).
- Cullen's response (EC-11): "there should be a temporary safe refuge for personnel which should be a central feature of the Safety Case"; it "should be able to provide temporary protection for personnel while" the emergency is "being assessed"; "the acceptance standards for the endurance time and the risk of failure should be specified" (OCR text; see §12 for typo handling).
- ISS (EC-23): "A safe haven is anyplace on board the ISS with appropriate communication and computing resources, access to protective equipment, and has a clear path to the escape vehicle".
- Apollo 13 (EC-12): it was "necessary to use the LM as a 'lifeboat'"; consumables "appeared to be extremely marginal", but "once the LM was powered down to conserve electric power and to generate less heat and thus use less water, the situation improved greatly."
- Mir fire (EC-17): the flame "cut off access to one of the two Soyuz escape vehicles".

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-7 | **MUST** designate ≥2 refuges in different compartments, each with its own air (O₂ + CO₂ removal independent of main power), water, light, communications, first-aid kit, emergency cards and a stated **endurance time** | EC-11, EC-23, EC-12 | PARTIAL ; ≥2 = MISSION TIEBREAK |
| C-DP-8 | **MUST** size refuge endurance for the full population for ≥72 h at full load without outside help. The scrubber, not the room volume, buys that time. The older ≥24 h figure is not the operative endurance. Prove it by a timed full-population occupancy test before sealing and yearly (*P0-32d 2026-10-09*) | EC-11 ("endurance time" must be specified) | MISSION TIEBREAK (number) |
| C-DP-9 | **MUST** post written **refuge-abandonment criteria** inside every refuge (smoke entering, O₂ / CO₂ / CO past the posted limits, heat, pressure falling) and the route to the second refuge | EC-11 | PARTIAL (case) |
| C-DP-10 | **MUST** keep refuges smoke-tight (positive pressure or sealed) and test smoke ingress yearly | EC-11 | PARTIAL |
| C-DP-11 | **SHOULD** keep a powered-down "lifeboat" mode for each life-support loop: the minimum load that keeps people alive, pre-written as a card | EC-12 | PARTIAL |
<!-- /src -->


