# Crisis 30 §30.B — Containment and refuges; keeping people safe [E/T]

###### Evidence

- **EA-06**: "The concept of a safe haven is fundamental to emergency response"; a volume qualifies "as long it provides the crew unimpeded access to their return vehicle(s), and breathable atmosphere. Ideally, in the safe haven the crew should also have access to emergency" equipment — STRONG
- **EA-06**: the crew "first perform a leak check on their return vehicles"; later "the philosophy was adjusted to first check the combined volume of the return vehicle and adjacent module" so the refuge is bigger and has communications → refuge = tight + big enough + equipped — STRONG
- **EA-06** (Orion, single volume): the vehicle feeds the leak to hold 8 psia "for up to one hour", giving time to suit up → where no second volume exists, buy time with make-up gas — PARTIAL (design, not yet flown in an emergency)
- **LG-09** NASA OIG 2024 (existing ID; new quote): NASA and Roscosmos "close the hatch to the Service Module when access is not required, sealing the module to minimize air loss while isolating the leak." → a chronically leaking zone can be lived around by keeping it shut — PARTIAL
- Arithmetic (refuge sizing; uses the mean CO2 1.085 kg/CM-d from LW-01): in a sealed refuge with NO CO2 removal, CO2 rises ~0.05%/h per person per 50 m³ (1,770 ft³); 10 m³ (350 ft³) per person reaches 1% in ~4 h and 3% in ~12 h. Those hours are not the procedure clock and are not the cautious end. The scrubber, not the room volume, buys the refuge time. Detail in [`-toxic-atmos`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-toxic-atmos.md#src-ea-atmos-timing)

###### Refuge (safe haven) checklist — every habitat zone must reach one without passing the likely leak

- Tight door with ΔP gauge and equalisation valve; own pressure reading
- ≥ 10 m³ (350 ft³) free volume per occupant (tiebreak, below)
- Independent CO2 removal (LiOH or lime canisters + a fan that moves air) and stored O2 for ≥ 72 h at full refuge load. The scrubber, not the room volume, buys that time. Candles are emergency-only. No live burn inside the habitat. The older 24 h figure is not the operative endurance.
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
| C30-B2 | **MUST** size refuges at ≥ 10 m³ (350 ft³) free volume per occupant and stock independent CO2 removal and stored O2 for ≥ 72 h at full load. The scrubber, not the room volume, buys that time. The ~4 h figure used the mean CO2 rate and is not the procedure clock. The older 24 h figure is not the operative endurance (*P0-32d 2026-10-09*) | arithmetic, LW-01 | SPECULATIVE |
| C30-B3 | **SHOULD** keep a known-leaking zone closed whenever nobody needs to be in it | LG-09 | PARTIAL |
| C30-B4 | **MUST NOT** search for a missing person inside a zone with TRes < 10 min without supplied breathing gas and a tethered standby | EA-06, EA-39, LX-08 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-breach.md L163 | applies: Crisis 30 | skip: 0 -->
<a id="src-ea-breach-fix"></a>

