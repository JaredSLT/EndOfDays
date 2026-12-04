# Evidence

- **EA-06**: "The concept of a safe haven is fundamental to emergency response"; a volume qualifies "as long it provides the crew unimpeded access to their return vehicle(s), and breathable atmosphere. Ideally, in the safe haven the crew should also have access to emergency" equipment — STRONG
- **EA-06**: the crew "first perform a leak check on their return vehicles"; later "the philosophy was adjusted to first check the combined volume of the return vehicle and adjacent module" so the refuge is bigger and has communications → refuge = tight + big enough + equipped — STRONG
- **EA-06** (Orion, single volume): the vehicle feeds the leak to hold 8 psia "for up to one hour", giving time to suit up → where no second volume exists, buy time with make-up gas — PARTIAL (design, not yet flown in an emergency)
- **LG-09** NASA OIG 2024 (existing ID; new quote): NASA and Roscosmos "close the hatch to the Service Module when access is not required, sealing the module to minimize air loss while isolating the leak." → a chronically leaking zone can be lived around by keeping it shut — PARTIAL
- Arithmetic (refuge sizing; uses CO2 1.085 kg/CM-d from LW-01): in a sealed refuge with NO CO2 removal, CO2 rises ~0.05%/h per person per 50 m³ (1,770 ft³); 10 m³ (350 ft³) per person reaches 1% in ~4 h and 3% in ~12 h — STRONG (stoichiometry; inputs PARTIAL); detail in [`-toxic-atmos`](../emergencies-A-physical-2026-10-09-toxic-atmos.md#src-ea-atmos-timing)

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

