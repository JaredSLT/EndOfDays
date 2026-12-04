# From [`emergencies-A-physical-2026-10-09-toxic-atmos.md`](../../06-project-log/research-log/emergencies-A-physical-2026-10-09-toxic-atmos.md)

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L50 | applies: Crisis 2; Prep 6; Prep 7 | skip: 0 -->
<a id="src-ea-toxic-nh3"></a>

##### Crisis 2 §2.T2 — Ammonia (cooling / refrigeration loops, waste) [E/T]

###### Evidence

- **EA-06**: "NH3 leaks top the list of deadly toxic spills that can occur onboard ISS."; a leak in the interface heat exchanger "could infiltrate the internal loops, over-pressurize them, and leak into the ISS cabin." → any heat exchanger between an NH3 loop and an inside water loop is a path into the habitat — STRONG
- **EA-06** memorised response: "don protective masks, evacuate from the USOS to the Russian Segment, and close the hatches to isolate the USOS. If they initially donned PBAs, they then switch to respirator masks equipped with cartridges to filter out NH3." — STRONG
- **EA-06**: mask-purging technique when swapping masks in a possibly contaminated room ("breathing in clean air through the inhalation filters, exhaling into the respirator hood, then sliding their hands over their head to push the air out of the hood") — PARTIAL
- **EA-06** (summary list): "The means to remove NH3 from the cabin atmosphere does not exist" on ISS at time of writing — STRONG (therefore prevention + isolation, not cleanup, is the plan)
- **EA-35** NASA 14 Jan 2015: crew "were directed to don protective masks and move into the Russian segment, closing hatches behind them"; cause "suspected to have been caused by a transient error message in one of the station’s computer relay systems"; crew re-entered "wearing the same protective masks they donned earlier today and will conduct measurements of the atmosphere" — PARTIAL (single real event; response matched the drilled doctrine)
- **EA-36** ISS Daily Summary: "It was determined that the event was triggered by an erroneous indication from the Node 2-2 Multiplexer/Demultiplexer (MDM)."; "Flight Control Teams are working towards recovering Loop B and activating equipment that was powered down as a result of the initial response." — PARTIAL
- **EA-37** ESA Outpost 42: "Yesterday the ammonia loop B was shut down meaning half the cooling performance of the Space Station was no longer available."; "this is a reminder to us all of the importance of training for emergencies over and over again" → the protective response itself causes a cooling (thermal) casualty; plan for it — PARTIAL
- **EA-38** US EPA AEGL ammonia (ppm; precedent values; AEGL-1 discomfort / AEGL-2 serious or lasting effects or impaired escape / AEGL-3 life-threatening):

| | 10 min | 30 min | 60 min | 4 h | 8 h |
|---|---|---|---|---|---|
| AEGL-1 | 30 | 30 | 30 | 30 | 30 |
| AEGL-2 | 220 | 220 | 160 | 110 | 110 |
| AEGL-3 | 2,700 | 1,600 | 1,100 | 550 | 390 |

  — PRECEDENT (agency limits; levels definitions from EPA AEGL program, not quoted here)
- Worked arithmetic: 1 kg (2.2 lb) of NH3 = ~1.42 m³ gas at 20 °C → evenly mixed into 1,000 m³ (35,300 ft³) = ~1,400 ppm (above the 60-min AEGL-3); into 100 m³ = ~14,000 ppm → a domestic-scale refrigeration charge leaking into a small sealed zone is lethal — STRONG (stoichiometry × precedent table)

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| C2-T6 | **MUST** memorise the NH3 response: mask → leave the zone → close it → switch to NH3-cartridge mask with purge technique → measure before unmasking | EA-06, EA-35 | STRONG |
| C2-T7 | **MUST** keep NH3 loops outside the sealed envelope, or prefer a non-toxic coolant; where an NH3 loop meets an inside loop, fit pressure relief on the inside loop that vents outside | EA-06; arithmetic | PARTIAL |
| C2-T8 | **MUST** re-enter after a toxic alarm only masked, measuring, even if the alarm is thought false | EA-35, EA-36, EA-06 | STRONG (doctrine) |
| C2-T9 | **SHOULD** pre-plan the cooling loss that follows isolating a coolant loop (loads to shed) | EA-37 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-toxic-atmos.md L85 | applies: Crisis 2; Prep 6; Prep 7 | skip: 0 -->
<a id="src-ea-toxic-gases"></a>

