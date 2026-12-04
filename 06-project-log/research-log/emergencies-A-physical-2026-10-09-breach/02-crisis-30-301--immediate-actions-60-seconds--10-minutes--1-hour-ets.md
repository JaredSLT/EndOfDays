# Crisis 30 §30.1 — Immediate actions: 60 seconds / 10 minutes / 1 hour [E/T/S]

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

