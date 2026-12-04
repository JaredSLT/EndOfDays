# Emergencies track A — PRESSURE LOSS, LEAK, ENVELOPE AND STRUCTURAL FAILURE (Crisis 30 priority) (2026-10-09)

*Jot notes. Part of track A (physical and environmental emergencies). Index, reading key, hazard-priority table, bibliography rows and placement: [`emergencies-A-physical-2026-10-09.md`](../emergencies-A-physical-2026-10-09.md). Companions: [`-fire`](../emergencies-A-physical-2026-10-09-fire.md), [`-toxic-atmos`](../emergencies-A-physical-2026-10-09-toxic-atmos.md), [`-water-thermal-power`](../emergencies-A-physical-2026-10-09-water-thermal-power.md). Existing rules linked, not repeated: Crisis 30 C30-1..C30-4 and P0-31 daily pressure / make-up log; Prep 7 §7.G (LW-01 nominal leak 0.02 kg/day/module; LG-09 leaks grow with age); Prep 33 (ageing seals).*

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

