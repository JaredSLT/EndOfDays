# Crisis 30 §30.2–30.4 — Find, patch, verify, return to normal [T/S]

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
| C30-C4 | **MUST** read oxygen before drilling or patching. Make-up gas is not pure oxygen enrichment. Then drill crack-stop holes at both ends of any crack before sealing a metal wall [S] | EA-26 | PARTIAL |
| C30-C5 | **MUST** verify every repair with an isolated pressure-decay test (≥ 24 h — **MISSION TIEBREAK**) before declaring the zone normal | EA-27; tiebreak on duration | PARTIAL / SPECULATIVE |
| C30-C6 | **SHOULD** treat any repaired leak as likely to recur: re-check the repair weekly for 3 months (tiebreak) | LG-09 | PARTIAL / SPECULATIVE |
| C30-C7 | **SHOULD** install leak-detection channels or test ports under buried liners and behind permanent cladding before sealing (Prep) | EA-33 | PARTIAL |
<!-- /src -->

