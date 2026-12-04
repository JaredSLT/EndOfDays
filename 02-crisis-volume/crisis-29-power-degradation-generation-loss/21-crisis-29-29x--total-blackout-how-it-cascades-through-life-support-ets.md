# Crisis 29 §29.X — Total blackout: how it cascades through life support [E/T/S]

###### Evidence

- **EA-15** Vostok 1982: mechanic Karpenko ran to the switchboard to de-energise the wiring because "Так поступить предписывала инструкция" (our translation: the instructions required this); "Но, выключив свет, сам Карпенко оказался в ловушке. В темноте и в едком дыму" (our translation: but having switched off the light, Karpenko himself was trapped, in darkness and in acrid smoke) — he died near the exit → de-energising can kill the person doing it if lighting goes too — PARTIAL (single event, careful reconstruction)
- **EA-15**: an old, forgotten engine "в восемь часов Борис Моисеев запустил" (was started at eight o'clock) and gave radio power by evening → keep a dissimilar, simple standby that someone can start by hand — PARTIAL
- **EA-29** Mir Spektr: sealing the damaged module cut solar power to the rest of the station — PARTIAL
- **EA-54** NYU: distribution in the basement defeated rooftop generators; automatic safety shut-off of fuel pumps cut supply for ~1 h — PARTIAL
- **EA-37 / EA-36** ISS 2015: protective shutdown of a cooling loop forced equipment powerdowns → protective trips cascade — PARTIAL
- **EA-53** Apollo 13: powered-down cold vehicle; power-up risk from condensation — PARTIAL
- **LA-24** (existing): life-support systems fail on average every ~42 days → blackouts are expected events, not rare ones — PARTIAL

###### Blackout cascade (text fault tree; times from the arithmetic in toxic-atmos and this file; cautious end)

```
TOTAL POWER LOSS
├─ 0 s     Lights out → falls, panic, can't find kit   → emergency lights (own batteries) + glow markings
├─ 0 s     Fans stop → local stagnant air; scrubber/filters stop
│           └─ CO2 backup absorbent + battery fan. The ~4 h and ~12 h figures used the mean rate and are not the procedure clock
├─ 0 s     Alarms/detectors → on own batteries? if not, fire/CO/gas detection lost → set fire/CO watch
├─ 0 s     Pumps stop → water supply, cooling loops, sump pumps; flood if sump-dependent
├─ minutes Comms down unless on UPS
├─ hours   Heating/cooling lost → freeze or heat path (this file)
├─ hours   Refrigerated food/medicines warm (Prep 8 / Crisis 12)
├─ hours–days O2 falls (slower than CO2 rises), bioreactors/plants stressed
└─ on restart: condensation shorts, inrush, start-order mistakes → staged restart checklist
```

###### Action card — TOTAL BLACKOUT

| Time | Action | Tag |
|---|---|---|
| 0–60 s | Stay still until emergency lights/torches come on; call out names; Gather at nearest muster point by glow markings | [E] |
| 1–10 min | Count; watch [T] checks: is it a fire/flood-caused trip? (do not reset into a fault); start backup CO2 absorbent + battery fans in occupied zone; set a human fire/CO watch if detectors are off | [T] |
| 1–10 min | Shed all loads at the panels before restoring (prevents overload and identifies faults) | [T] |
| 10–60 min | Start the standby source only if combustion intake and exhaust are both outside the shell. Restore in one order: breath (fans and scrubber), then heat rejection (not comfort HVAC), then water, then everything else. Crop lights come after those three | [T/S] |
| > 1 h | If no restoration: consolidate everyone into one zone; ration activity; begin thermal and water protection cards | [S] |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C29-X1 | **MUST** fit emergency lighting on its own batteries in every room and route, independent of the circuits people may switch off in an emergency; personal torch at every bunk | EA-15 | PARTIAL |
| C29-X2 | **MUST** keep fire, CO and gas detection and the alarm system on their own batteries (≥ 72 h — **MISSION TIEBREAK**) | EA-15, EA-42, EA-10 | PARTIAL / SPECULATIVE |
| C29-X3 | **MUST** keep a dissimilar, hand-startable standby whose combustion intake and exhaust are both outside the shell. A separate fire zone is not the breathing volume. If either path is inside, do not start it | EA-15, EA-16 | PARTIAL |
| C29-X4 | **MUST** restore in one order: breath (fans and scrubber), then heat rejection (not comfort HVAC), then water, then everything else. Crop lights come after those three | arithmetic (CO2 binding) | STRONG |
| C29-X5 | **MUST NOT** reset a protective trip until the cause (fire, flood, gas) is excluded | EA-54, EA-36 | PARTIAL |
| C29-X6 | **SHOULD** list which protective trips (gas, flood, coolant) cut which loads, and plan for each | EA-37, EA-54 | PARTIAL |
<!-- /src -->

