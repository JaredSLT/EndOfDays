# Emergencies track A — PRESSURE LOSS, LEAK, ENVELOPE AND STRUCTURAL FAILURE (Crisis 30 priority) (2026-10-09)

*Jot notes. Part of track A (physical and environmental emergencies). Index, reading key, hazard-priority table, bibliography rows and placement: [`emergencies-A-physical-2026-10-09.md`](emergencies-A-physical-2026-10-09.md). Companions: [`-fire`](emergencies-A-physical-2026-10-09-fire.md), [`-toxic-atmos`](emergencies-A-physical-2026-10-09-toxic-atmos.md), [`-water-thermal-power`](emergencies-A-physical-2026-10-09-water-thermal-power.md). Existing rules linked, not repeated: Crisis 30 C30-1..C30-4 and P0-31 daily pressure / make-up log; Prep 7 §7.G (LW-01 nominal leak 0.02 kg/day/module; LG-09 leaks grow with age); Prep 33 (ageing seals).*

*Scope: any sealed habitat. Two physical cases behave differently and are kept apart throughout:*
- *Case P (pressure-differential habitat): inside pressure differs from outside by tens of kPa or more (space, high altitude, underwater, any vessel with a hostile low-pressure outside). A hole drains the breathing gas. Time-to-harm can be seconds to days.*
- *Case G (ground habitat at near-ambient pressure): inside and outside differ by a few Pa to a few kPa (bunker, dome, building). A hole exchanges air. Harm comes from what comes in (outside air, smoke, agent, dust, water), from loss of gas held at over-pressure, and from pressure loading on a rigid shell.*

---

<!-- src: emergencies-A-physical-2026-10-09-breach.md L14 | applies: Crisis 30 | skip: 0 -->
<a id="src-ea-breach-what"></a>

##### Crisis 30 §30.A — What happens: mechanism, warning signs, time-to-hazard [E/T]

###### Evidence — how a hole behaves (Case P)

- **EA-20** ISS daily summary 30 Aug 2018: "Last night, the ISS cabin pressure started dropping at the rate of one mmHg/hr." and "Further investigation with the Ultrasonic Leak Detector (ULD) revealed a 2 mm hole behind a panel in the Soyuz Toilet" → a 2 mm (0.08 in) hole in a station of ~1,000 m³ gives ~0.13 kPa/h (1 mmHg/h): a slow, days-long problem — PARTIAL (single event; real data)
- **EA-32** NASA ISS facts: "Pressurized Volume: 35,491 cubic feet (1,005 cubic meters)" — PARTIAL (reference value)
- Physics (choked flow through a sharp-edged hole; standard gas dynamics): for air at ~22 °C the outflow is proportional to cabin pressure, so pressure falls exponentially with time constant τ = V ÷ (Cd · A · 0.579 · 344 m/s), Cd ≈ 0.6 → check against EA-20: V = 1,005 m³, d = 2 mm gives τ ≈ 743 h and an initial fall of 1.02 mmHg/h (0.136 kPa/h); reported 1 mmHg/h → the formula reproduces the real event within a few percent — STRONG (textbook physics, validated on EA-20/EA-32 data)
- **EA-06** Tobias & McMillan 2020 (NASA JSC; ISS emergency response): "TRes: the time to reach a designated minimum pressure value. On ISS that designated minimum pressure level is 490 mmHg (9.5 psia)"; "TRes = Pcurrent  1/(dP/dt)  ln(Pminimum / Pcurrent)" (sign as printed in source; use the magnitude) → time remaining can be worked out from a pressure gauge and a watch alone, without knowing hole size — STRONG (20+ years of repeated ISS crew practice)
- **EA-06**: "they will use a manual pressure gauge, watch, and nomographs to calculate their TRes"; crew are "thoroughly trained on calculating their TRes" by hand because a computer may not be available — STRONG
- **EA-06**: "What would take 6.5 hours on ISS to do would take less than 10 minutes on Orion" (Orion ≈ 2% of ISS volume) → same hole, time-to-hazard scales with free volume; ratio checks with the formula (6.5 h × 0.02 ≈ 8 min) — STRONG (physics + NASA design statement)
- **EA-30** NASA History (Soyuz 11, 1971): a valve opened to vacuum and "the capsule’s air escaped in less than one minute. There’s evidence the cosmonauts tried to respond to the emergency by manually closing the valve, a process that took several minutes." → isolation that takes longer than the time-to-hazard is no isolation — PARTIAL (single event)
- **EA-31** NASA OCHMO-TB-038: "The rapid depress led to loss of consciousness of the crew despite attempts by one of the crew to block the leakage of air from the vehicle."; "Any valve that vents air out of the vehicle should have automatic fail-safes as well as manual shutoffs." — PARTIAL
- **EA-56** Izraeli et al. 1988 (altitude chamber, n=17, 7,620 m / 25,000 ft): "Median values of TUC were 267.5 seconds (s) in the first exposure and 240 s in the second." — PARTIAL (small; altitude ≠ cabin, but same physiology at the same O2 partial pressure)
- **EA-57** Busby et al. 1976 (rapid decompression to 10,400 m / 34,000 ft, n=20): "The average TUC for the males decreased from 54 s (omega 7.1) at rest to 34 s (omega 4.4) while performing work." → people working (e.g., fighting a leak) lose useful consciousness ~40% sooner — PARTIAL
- **LA-08** (existing) hypoxia meta-analysis: cognition worse under normobaric hypoxia — STRONG

###### Worked time-to-hazard table (Case P; from 101.3 kPa / 760 mmHg to 65.3 kPa / 490 mmHg; formula above, Cd 0.6, 22 °C)

| Free volume | 1 mm (0.04 in) | 5 mm (0.2 in) | 1 cm (0.4 in) | 5 cm (2 in) | 10 cm (4 in) |
|---|---|---|---|---|---|
| 30 m³ (1,060 ft³) — one small module/refuge | ~39 h | ~94 min | ~23 min | ~55 s | ~13 s |
| 100 m³ (3,530 ft³) | ~5.4 days | ~5.2 h | ~78 min | ~3.1 min | ~47 s |
| 1,000 m³ (35,300 ft³) | ~54 days | ~52 h | ~13 h | ~31 min | ~7.8 min |

- Reading (arithmetic on the STRONG formula): holes up to ~1 cm in a large volume are a repair job measured in hours to days; holes of several cm in a small volume leave seconds to minutes → the first decision is isolate-and-retreat, not find-and-fix — STRONG (physics)
- 490 mmHg is the ISS retreat line, not a survival limit; it is used here as the stop-working-and-go-to-the-refuge line (EA-06 precedent) — PRECEDENT

###### Evidence — how a leak behaves (Case G)

- **EA-34** Dempster 1994 (Biosphere 2): "Atmospheric leakage between a CELSS and its surround is driven by the differential pressure between the two."; drivers are "thermal expansion/contraction, transition of water between liquid and vapor phases, and external barometric pressure variations"; "The resultant may typically be on the order of 5000 pascals." — PARTIAL (one facility, measured)
- **EA-33** Dempster 1999: if rigid, "These are far greater pressures than the structure could withstand. Furthermore, even if Biosphere 2 were built strong enough not to explode or implode, the leak rate would be greatly increased as the substantial pressure variations alternately drove air in and out through any small holes." — PARTIAL
- **EA-33**: forced leakage at ~150 Pa (0.02 psi) over-pressure measured at "65% year − 1"; at near-zero differential "about 10%/year" → leakage depends on ΔP, so ΔP control is the leak control — PARTIAL
- **EA-34**: "By providing a flexible expansion chamber, the differential pressure range can be reduced two, or even three, orders of magnitude, which correspondingly reduces the leakage." — PARTIAL
- **CE-07 / LG-03** (existing): Bio2 O2 fell 21% → ~14% over 16 months — the tightness that made this visible also means slow sinks are not diluted away (Prep 7) — PARTIAL
- Worked exchange arithmetic (orifice equation, ρ 1.2 kg/m³, Cd 0.6): at ΔP = 8 Pa a 1 cm hole exchanges ~15 m³/day (1.5%/day of a 1,000 m³ habitat); at 150 Pa ~64 m³/day (6.4%/day); a 5 cm hole at 150 Pa ~1,600 m³/day (the whole habitat in under a day) — SPECULATIVE (arithmetic; real holes and cracks differ)
- → Case G harm timeline is set by what is outside: clean outside air = an inventory and humidity problem (days); smoke, agent, ash or fallout outside = the leak is a toxic-ingress emergency with the same urgency as Crisis 2 §2.3 (minutes to hours) — SPECULATIVE (reasoning)

###### Warning signs (all cases) — what people notice

| Sign | Who sees it | Evidence |
|---|---|---|
| Pressure trend down / make-up gas use up | [T] daily log (existing P0-31) | EA-22: ISS saw "indications of a slight increase above the standard cabin air leak rate" months before locating it — PARTIAL |
| Hissing / whistling; draught at a seam; dust or tissue moving | [E] | EA-25 TASS 2020: crew traced the leak "with the help of a tea bag" — PARTIAL |
| Ears popping; door/hatch suddenly hard to open or slamming | [E] | EA-06: ΔP across a closed hatch "can build up quickly enough that the crew cannot physically overcome the resulting force" — STRONG |
| Fog/condensation at a point (Case P, cooling gas) | [E] | SPECULATIVE (physics; not in sources read) |
| Growing cracks, sagging ceiling or floor, cracking noises (structure) | [E] | EA-62 (Sampoong, below) — PARTIAL |
| Lung (expansion chamber) creeping to a stop; trace-gas dilution faster than normal (Case G) | [T] | EA-33/EA-34 — PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-breach.md L66 | applies: Crisis 30 | skip: 0 -->
<a id="src-ea-breach-actions"></a>

##### Crisis 30 §30.1 — Immediate actions: 60 seconds / 10 minutes / 1 hour [E/T/S]

###### Evidence — the ISS doctrine and what it was built on

- **EA-06**: "the crew’s procedures are broken down into three fundamental steps: Warn, Gather, Work." ; Gather: "After annunciating the alarm, all the crew make their way to a designated point"; Work: "After accounting for all crewmembers, they perform the response procedures." — STRONG (operational practice, 20+ years)
- **EA-06**: "The crew is taught to memorize their initial actions particularly in cases when any delay in initial response could dramatically increase their safety risk." — STRONG
- **EA-06**: "Some locations onboard ISS may be far enough away from speaker units that the alarms may not be heard." → somebody checks dead zones by voice — STRONG
- **EA-06**: "If at any point the TRes reaches ten minute or less, the crew stops performing their pinpoint and isolating procedures, and closes off the last known volume that will place them in a stable pressure environment."; "Ten minutes was chosen to ensure sufficient time is provided to perform this retreat to a safe environment." — STRONG
- **EA-06**: crew "never close a hatch between themselves and their vehicle", because a hatch "can fail shut" and ΔP can make it impossible to reopen; "Even with equalization valves across the hatches, the leak may very well be large enough that the flow rate through the equalization valve is not sufficient to reduce the needed force to reopen a hatch." — STRONG
- **EA-06**: interim "tap technique": close the hatch "for a very brief time and reopen it" to "feel which way the pressure build-up acted on the hatch"; replaced by a collapsible "Hatch Depress Indicator tool" placed over the hatch seals → leak-direction test without risk of a stuck hatch — PARTIAL (one programme)
- **EA-28 / EA-29** Mir 1997 (Spektr collision; NOVA): to close the hatch "first, they had to cut all the power cables from Spektr's solar panels which run through the hatchway"; Foale: "Sascha had to go and get one from the kitchen table and we brought back a kitchen knife and started sawing on it. And we got sparks coming out of it."; "It was hidden under a mass of other cables. We found that and disconnected it" → anything routed through a hatchway defeats isolation and costs minutes — PARTIAL (single event, first-hand account)
- **EA-29** NOVA: sealing Spektr kept "the rest of the station from losing air but cutting off the power cables that supplied electricity to the rest of the station from Spektr's solar panels" → isolation itself can cause a power casualty (go to Crisis 29) — PARTIAL
- **EA-19 / EA-20** ISS 2018: leak found while crew slept; "Flight controllers determined there was no immediate danger to the crew overnight."; next morning "the crew performed leak isolation steps via a series of hatch closures" → first decision is the time-to-hazard number, which can justify waiting — PARTIAL

###### Action card — PRESSURE FALLING / LEAK ALARM (Case P)

| Time | Action | Tag |
|---|---|---|
| 0–60 s | **WARN**: shout "LEAK", hit the alarm. If you can hear/see the hole and can cover it with a hand, pad or tape in one movement, do it — otherwise do not stop | [E] |
| 0–60 s | **GATHER** at the posted leak muster point on the refuge side; never shut a door between yourself and the refuge | [E] |
| 0–60 s | Everyone not at muster: muster wardens sweep dead zones by voice | [E] |
| 1–10 min | **COUNT** heads (Crisis 4). Read pressure + watch twice, 1 min apart → TRes by card/nomograph | [T] |
| 1–10 min | If TRes ≤ 10 min (or unknown and falling fast): **RETREAT** into the refuge, close it, stop | [E/T] |
| 1–10 min | If TRes > 10 min: confirm the refuge holds (close its door briefly with an indicator panel, not people inside alone); then segment the habitat big-to-small, re-reading pressure after each closure | [T] |
| 1–10 min | Shut ventilation fans/dampers between zones; close any overboard valves | [T] |
| 10–60 min | When the leaking zone is found and TRes allows: [T] enters in pairs, with tether/standby at the hatch and an emergency breathing set, ultrasonic detector or tissue/smoke wand; temporary patch; re-check | [T] |
| 10–60 min | Start make-up gas only to hold the line, not to restore full pressure, until the leak is stopped (gas is finite) | [T/S] |
| 10–60 min | Log every pressure reading with time (C30-3) | [T] |
| > 1 h | [S] decides: permanent repair vs abandon the zone (Spektr was left sealed) | [S] |

###### Action card — ENVELOPE LEAK (Case G)

| Time | Action | Tag |
|---|---|---|
| 0–60 s | If outside is hazardous (smoke, agent, ash, fallout, flood): treat as toxic ingress (Crisis 2 §2.3): masks/hoods on, move upwind inside to the refuge | [E] |
| 0–60 s | If outside is benign: report; no rush | [E] |
| 1–10 min | Raise inside pressure slightly above outside if the system allows (outflow keeps outside air out; EA-33 used ~150 Pa) — at the cost of gas inventory | [T] |
| 1–10 min | Close zone doors/dampers to localise; read zone ΔP gauges | [T] |
| 10–60 min | Find with smoke wand, ultrasonic detector, thermal camera (temperature step at a crack), soap film; temporary patch; log ΔP and make-up | [T] |
| > 1 h | Air quality check (CO2/O2/particles/radiation as relevant) inside the zone that leaked before release | [T] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C30-A1 | **MUST** use Warn → Gather → Count → Work for every pressure or leak alarm; first actions memorised by all [E] | EA-06 | STRONG |
| C30-A2 | **MUST** compute time-to-hazard (TRes) from two pressure readings and a clock before deciding to fight or retreat; card and nomograph posted at every muster point; at least 2 people per watch trained to do it by hand | EA-06, EA-20 + physics | STRONG |
| C30-A3 | **MUST** stop leak-hunting and retreat into the refuge when TRes ≤ 10 min (Case P) | EA-06 | STRONG (operational practice; the 10-min figure is ISS precedent) |
| C30-A4 | **MUST NOT** close a door/hatch between any person and the designated refuge during a leak response; MUST NOT shut a person alone into a leaking zone | EA-06 | STRONG |
| C30-A5 | **MUST** keep every hatchway and zone door clear of cables, hoses and ducts, or route them through bulkhead pass-throughs with quick-disconnects on both sides; inspect monthly | EA-28, EA-29 | PARTIAL |
| C30-A6 | **MUST** fit every overboard or outside-venting valve with an automatic fail-safe close and a manual shut-off that closes in seconds, not minutes | EA-30, EA-31 | PARTIAL |
| C30-A7 | **SHOULD** use a collapsible leak-direction panel over a hatch seal instead of closing a hatch with people on the wrong side | EA-06 | PARTIAL |
| C30-A8 | **SHOULD** give work pairs entering a leaking zone emergency breathing sets; working people lose useful consciousness ~40% faster | EA-57, EA-56 | PARTIAL |
| C30-A9 | **MAY** delay the leak hunt (e.g., overnight) when TRes is days and the refuge is confirmed tight; record the decision | EA-19, EA-20 | PARTIAL |
| C30-A10 | Case G: **SHOULD** run slight over-pressure (order 10–150 Pa) when the outside is hazardous, sized to make-up gas stock | EA-33, EA-34 | PARTIAL (benefit) / SPECULATIVE (size) |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-breach.md L126 | applies: Crisis 30 | skip: 0 -->
<a id="src-ea-breach-contain"></a>

##### Crisis 30 §30.B — Containment and refuges; keeping people safe [E/T]

###### Evidence

- **EA-06**: "The concept of a safe haven is fundamental to emergency response"; a volume qualifies "as long it provides the crew unimpeded access to their return vehicle(s), and breathable atmosphere. Ideally, in the safe haven the crew should also have access to emergency" equipment — STRONG
- **EA-06**: the crew "first perform a leak check on their return vehicles"; later "the philosophy was adjusted to first check the combined volume of the return vehicle and adjacent module" so the refuge is bigger and has communications → refuge = tight + big enough + equipped — STRONG
- **EA-06** (Orion, single volume): the vehicle feeds the leak to hold 8 psia "for up to one hour", giving time to suit up → where no second volume exists, buy time with make-up gas — PARTIAL (design, not yet flown in an emergency)
- **LG-09** NASA OIG 2024 (existing ID; new quote): NASA and Roscosmos "close the hatch to the Service Module when access is not required, sealing the module to minimize air loss while isolating the leak." → a chronically leaking zone can be lived around by keeping it shut — PARTIAL
- Arithmetic (refuge sizing; uses CO2 1.085 kg/CM-d from LW-01): in a sealed refuge with NO CO2 removal, CO2 rises ~0.05%/h per person per 50 m³ (1,770 ft³); 10 m³ (350 ft³) per person reaches 1% in ~4 h and 3% in ~12 h — STRONG (stoichiometry; inputs PARTIAL); detail in [`-toxic-atmos`](emergencies-A-physical-2026-10-09-toxic-atmos.md#src-ea-atmos-timing)

###### Refuge (safe haven) checklist — every habitat zone must reach one without passing the likely leak

- Tight door with ΔP gauge and equalisation valve; own pressure reading
- ≥ 10 m³ (350 ft³) free volume per occupant (tiebreak, below)
- Independent CO2 removal (LiOH/lime canisters + battery fan) and O2 (stored O2 or candles in a vented holder, per existing P0-31f rules) for ≥ 72 h at full refuge load (tiebreak)
- Emergency breathing sets for all, first-aid kit, water 5.3 L/person/day × 3 days (existing P0-31a floor), lights, comms to the rest of the habitat, patch kit, pressure/CO2/O2 handheld meters, the leak and TRes cards, head-count board
- Toilet bags, blankets, children's kit; medicines for known dependants (Crisis 12)

###### People safety

- Accountability: head-count board at each muster point; missing person → do not search a zone whose TRes is < 10 min (Crisis 4 link) — STRONG (EA-06 Gather/Count logic)
- Triage after decompression: hypoxia symptoms, ear/sinus barotrauma, chest pain or breathlessness (possible lung over-pressure injury) → Crisis 5 — SPECULATIVE (clinical detail not researched in this track)
- PPE: emergency breathing set when entering any zone with uncertain atmosphere; tethered pair + standby at the door (rescuers die — LX-08, EA-39) — PARTIAL

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C30-B1 | **MUST** designate and equip a refuge reachable from every zone without crossing the most likely leak sources; leak-check it monthly | EA-06 | STRONG |
| C30-B2 | **MUST** size refuges at ≥ 10 m³ (350 ft³) free volume per occupant and stock independent CO2 removal and O2 for ≥ 72 h at full load — **MISSION TIEBREAK** (cautious end; arithmetic says 10 m³/person without scrubbing gives only ~4 h to 1% CO2) (*P0-32d 2026-10-09: adopted as the book refuge default; proved by the C-DP-8 occupancy test*) | arithmetic, LW-01 | SPECULATIVE |
| C30-B3 | **SHOULD** keep a known-leaking zone closed whenever nobody needs to be in it | LG-09 | PARTIAL |
| C30-B4 | **MUST NOT** search for a missing person inside a zone with TRes < 10 min without supplied breathing gas and a tethered standby | EA-06, EA-39, LX-08 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-breach.md L163 | applies: Crisis 30 | skip: 0 -->
<a id="src-ea-breach-fix"></a>

##### Crisis 30 §30.2–30.4 — Find, patch, verify, return to normal [T/S]

###### Evidence — finding

- **EA-20**: hatch-closure isolation, then "Further investigation with the Ultrasonic Leak Detector (ULD) revealed a 2 mm hole behind a panel" → segment first, then ultrasonic — STRONG (with EA-22..24 repeated practice)
- **EA-22** NASA 2020: "All the space station hatches will be closed this weekend so mission controllers can carefully monitor the air pressure in each module." — STRONG (repeated)
- **EA-23**: "One by one, the crew closed hatches between Zvezda’s aft and forward sections and Zvezda’s passageways to the Pirs Docking Compartment and the Poisk module while using an ultrasonic leak detector to collect data." — STRONG
- **EA-23**: an apparent jump in leak size "has since been attributed to a temporary temperature change aboard the station with the overall rate of leak remaining unchanged" → correct pressure readings for temperature before acting on a trend — PARTIAL
- **EA-22**: first indications Sept 2019; "it took time to gather enough data to characterize those measurements" (located late 2020) → a small leak can take a year to pin down; the daily log is what makes it findable — PARTIAL
- **EA-25** TASS 2020: crew traced the leak "with the help of a tea bag" — PARTIAL (cheap flow indicators work)
- **EA-33** Biosphere 2: "A system of leak detection channels was installed beneath the liner which served to locate and repair flaws in the welding before the initial closure"; trace-gas dilution as an independent leak measure (EA-34) — PARTIAL

###### Evidence — patching

- **EA-19**: "The rate of the leak was slowed this morning through the temporary application of Kapton tape at the leak site." — PARTIAL
- **EA-21**: commander "used epoxy on a gauze wipe to plug the hole identified as the leak source"; meanwhile controllers "performed a partial increase of the station’s atmosphere" — PARTIAL
- **EA-25** (2020, temporary): seal the crack "with a piece of polyurethane foam 5mm in diameter and tape" — PARTIAL
- **EA-26** CNET quoting Roscosmos (2021, permanent): "The edges of the cracks will be drilled with a 3 millimeter drill to limit possible crack growth."; "two types of sealing paste and sealing material are to be used" with a reinforced patch, then "a leak check" — PARTIAL (standard crack-stop practice; one event)
- **EA-27** NASA 2021: "applying a second layer of specialized paste"; then "hatches to the transfer chamber will be closed to enable Russian flight controllers to conduct pressure level checks to analyze the results of the sealing procedures." → verify each repair by isolated pressure-decay test — PARTIAL
- **LG-09** (existing): leak rate in April 2024 at "its highest level to date" despite repairs → patched cracks recur; repair is not the end — PARTIAL

###### Fault tree — PRESSURE FALLING / MAKE-UP RISING (text)

```
PRESSURE FALLING or MAKE-UP GAS USE RISING
├─ Real? → correct for temperature (EA-23) and barometer (Case G); 2nd gauge agrees?
│   └─ NO → sensor fault → swap/calibrate; keep manual gauge readings
├─ FAST (TRes ≤ 10 min) → RETREAT to refuge (C30-A3); stop
├─ MEDIUM (TRes 10 min – hours) → segment big→small (hatch/door closures, re-read each)
│   ├─ Leak follows a zone → enter in pairs with breathing sets → ultrasonic / tissue / smoke
│   │   ├─ Hole/crack in wall → temporary patch (tape, putty, foam + tape, plate + sealant)
│   │   ├─ Seal / gasket / hatch seal → clean, reseat, replace seal from spares
│   │   ├─ Penetration (cable/pipe gland) → re-pack gland; sealant
│   │   └─ Valve to outside → close manual shut-off; swap valve
│   └─ Leak does not follow any zone → suspect make-up gas lost INTERNALLY (O2/N2 line leak into a closed cupboard → O2-enriched or N2 pocket) → toxic-atmos card
└─ SLOW (TRes days+) → log, plan, may wait for a day shift (C30-A9); same tree
After any patch → isolate zone → pressure-decay test ≥ 24 h → log before/after rate (C30-3)
Permanent: crack-stop drill at ends → sealant → reinforced plate → second sealant layer → decay test (EA-26, EA-27)
```

###### Verify before re-entry / return to normal

- Zone holds pressure over ≥ 24 h decay test (temperature-corrected) — PARTIAL (EA-27 practice; 24 h is a tiebreak)
- Zone atmosphere checked (O2, CO2, and anything that may have entered in Case G) before people re-occupy — SPECULATIVE
- Re-pressurise slowly; record gas used (inventory) — SPECULATIVE
- Inspect sibling seams/seals of the same type within one week (existing C30-4) — LG-09 recurrence supports it — PARTIAL
- After-action review (Crisis 22) — existing rule

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C30-C1 | **MUST** locate leaks by isolating zones big-to-small with a pressure reading after each step, then pinpoint with ultrasonic detector and visual/flow indicators | EA-20, EA-22, EA-23 | STRONG |
| C30-C2 | **MUST** correct pressure trends for cabin temperature (and outside barometer in Case G) before acting on them | EA-23, EA-34 | PARTIAL |
| C30-C3 | **MUST** carry, per wall type, a temporary patch set (tape, putty/epoxy + gauze, foam, plates, clamps) and a permanent repair set (drill for crack-stop holes, two sealant types, reinforced patches) | EA-19, EA-21, EA-25, EA-26 | PARTIAL |
| C30-C4 | **MUST** drill crack-stop holes at both ends of any crack before sealing a metal wall [S] | EA-26 | PARTIAL |
| C30-C5 | **MUST** verify every repair with an isolated pressure-decay test (≥ 24 h — **MISSION TIEBREAK**) before declaring the zone normal | EA-27; tiebreak on duration | PARTIAL / SPECULATIVE |
| C30-C6 | **SHOULD** treat any repaired leak as likely to recur: re-check the repair weekly for 3 months (tiebreak) | LG-09 | PARTIAL / SPECULATIVE |
| C30-C7 | **SHOULD** install leak-detection channels or test ports under buried liners and behind permanent cladding before sealing (Prep) | EA-33 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-breach.md L227 | applies: Crisis 30; Prep 4; Prep 33 | skip: 0 -->
<a id="src-ea-breach-structure"></a>

##### Crisis 30 §30.D — Structural failure (collapse, cracking, overload) [E/T/S]

###### Evidence

- **EA-63** Park 2012 (forensic investigation, Sampoong store, Seoul 1995): "502 people died, 6 missing, and 937 sustained injuries"; causes: "flaws in design phase and mistakes in construction and management process were overlapped" — PARTIAL
- **EA-62** Korea Herald (2023 retrospective, updated 2025): "By April 1995, a large crack appeared on the roof of the fifth floor"; on the day, "People at the fifth floor of the south wing saw that the cracks were growing wider and the roof of the building beginning to cave in."; "The management decided to close the fifth floor, but did not announce evacuation orders."; "An emergency inspection and board meeting kicked off at around 3 p.m., only three hours before the collapse."; "At 5:50 p.m. when it became clear that something serious was going to happen, emergency alarms rang out. Employees started to evacuate shoppers. Two minutes later, the roof and the fifth floor of the south wing gave way" → visible distress gave hours of warning; the failure was the decision not to evacuate — PARTIAL (journalism citing court documents)
- **EA-33** Biosphere 2: a rigid sealed shell sees ~±5,000 Pa from temperature, humidity and weather unless an expansion volume absorbs it: "These are far greater pressures than the structure could withstand." — PARTIAL
- **LG-09** (existing): ISS module cracks grew over years — PARTIAL
- Reasoning: in a sealed habitat, evacuation means moving to another zone, not leaving; the evacuation trigger must therefore be set low and owned by anyone, not by a manager — SPECULATIVE

###### Action card — STRUCTURE DISTRESS

| Time | Action | Tag |
|---|---|---|
| 0–60 s | Any new or growing crack, sagging, popping/cracking noise, door suddenly binding: shout, move everyone out of the zone and the zone below/above | [E] |
| 0–10 min | Close the zone; Gather and Count; nobody re-enters to fetch belongings | [E] |
| 10–60 min | [T] remove loads from above the area if it can be done from outside the zone; mark crack ends and date them (pencil + photo) to see growth | [T] |
| > 1 h | [S] assess; shore (props, cribbing) before any re-entry; decide repair vs permanent abandonment of zone | [S] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C30-D1 | **MUST** give every person the authority and duty to clear a zone on visible structural distress, without waiting for approval | EA-62, EA-63 | PARTIAL |
| C30-D2 | **MUST NOT** re-occupy a distressed zone until [S] has assessed it and shoring is in place | EA-62 | PARTIAL |
| C30-D3 | **MUST** fit any rigid sealed shell on Earth with an expansion volume or pressure relief sized for temperature, humidity and barometric swings (Prep 4) | EA-33, EA-34 | PARTIAL |
| C30-D4 | **SHOULD** mark and date crack ends at first sighting and re-measure weekly (tiebreak interval) | EA-62; tiebreak | SPECULATIVE |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-breach.md L259 | applies: Crisis 30; Prep 4; Prep 7; Prep 33; Crisis 22 | skip: 0 -->
<a id="src-ea-breach-prep"></a>

##### Prep 4 / Prep 7 §7.G / Prep 33 — Leak and breach preparedness: build, drill, equipment [T/S]

###### Build before sealing

- Zone the habitat with closable, ΔP-rated doors/hatches, each with equalisation valve and ΔP gauge (existing Prep 7 §7.G default 3, now with evidence EA-06, EA-20, EA-22/23 — STRONG)
- Clear hatchways: bulkhead pass-throughs with quick-disconnects for every cable/pipe/duct that must cross a zone boundary (EA-28/29 — PARTIAL)
- Overboard valves: fail-safe auto-close + seconds-fast manual close (EA-30/31 — PARTIAL)
- Case G rigid shell: expansion volume ("lung") or relief, plus ΔP sensor; liner leak-test channels (EA-33/34 — PARTIAL)
- Pressure-decay and trace-gas leak test of the whole envelope and each zone before sealing; record baseline leak rate for later comparison (EA-33/34; C30-3 — PARTIAL)
- Refuges per C30-B1/B2

###### Drill

- Leak drill [E]: alarm → muster → head-count → TRes by hand → retreat decision; quarterly for everyone; monthly for watch [T] — **MISSION TIEBREAK** on frequency (EA-06 shows memorised first actions and regular refreshers; ISS interval not published in the source read) — SPECULATIVE
- Leak-hunt drill [T]: segment and pinpoint a planted leak (e.g., a calibrated orifice) — SPECULATIVE
- Structure-distress drill [E]: any-person zone clearance — SPECULATIVE

###### Equipment list (no costs)

- Manual pressure gauges (≥ 2 per zone + refuge), watch/clock, TRes card/nomograph
- Ultrasonic leak detector (×2), smoke wands / incense / tissue strips, thermal camera, soap-film bottles
- Patch sets per wall type (tape, epoxy + gauze, putty, foam, plates, clamps, gaskets), crack-stop drill bits, two sealant types, reinforced patches
- Hatch leak-direction panels (collapsible)
- Emergency breathing sets for leak teams; tethers
- Shoring props/cribbing; crack gauges
- Make-up gas reserve and regulator (inventory counted in the daily log)
<!-- /src -->
