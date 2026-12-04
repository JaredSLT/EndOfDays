# From [`life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md) (5)
##### 4.4 Defaults — storage
| # | Default | Evidence | Label |
|---|---|---|---|
| S-1 | [S] **MUST** use LFP (or a demonstrably less flammable chemistry) for any Li-ion bank; **MUST NOT** use NMC/NCA bulk storage inside, or sharing air with, the habitat | LP-09, LP-11, LP-12 | STRONG (lab) |
| S-2 | [S] **MUST** house every battery bank in a compartment that can be isolated from habitat air, vented to outside or to a sealed sacrificial volume, with fire-rated walls and sealed penetrations | LP-10 + §4.2 arithmetic; LP-53 | PARTIAL |
| S-3 | [S] **MUST** build packs so one cell's thermal runaway does not propagate (spacing, heat barriers, flame-trap vents), and prove it by a single-cell trigger test on one module before sealing | LP-17 | STRONG (ISS) |
| S-4 | [T] **MUST** monitor H₂, CO and HF in the battery compartment, with a repeater alarm in the habitat. The 0.4 percent and 1 percent figures are a labelled tiebreak, not an unlabelled MUST: H₂ alarm ≤0.4% vol (10% LFL; SMAC hydrogen value, air track), isolate + ventilate ≤1% vol (25% LFL); HF and CO at or below occupational short-term limits (*revised P0-31g 2026-10-09; prior: H₂ ≤1% vol*) | LP-10, LP-53, LA-13; set points **MISSION TIEBREAK** | SPECULATIVE |
| S-5 | [T] **SHOULD** charge Li-ion below maximum voltage (precedent: ISS 3.95 V/cell), hold cells cool (≤25 °C target, ≤35 °C hard limit) and part-charged when idle | LP-17, LP-18, LP-12, existing 6.5-3 (NX-14/15) | PARTIAL |
| S-6 | [S] **SHOULD** hold ≥2 dissimilar storage types (e.g., LFP plus lead-acid or NiFe) or ≥2 physically separated strings | Dissimilar redundancy (existing P0-19); **MISSION TIEBREAK** | SPECULATIVE |
| S-7 | [S] **MUST** size lead-acid/NiFe ventilation by Faraday arithmetic at maximum charge current. The 0.4 percent and 1 percent figures are a labelled tiebreak, not an unlabelled MUST, and neither is a new setpoint | §4.2 arithmetic, LP-53, LP-14 | STRONG (physics) |
| S-8 | [T] **SHOULD** plan lead-acid replacement at ~5 yr (field MTTF) and stock accordingly; keep using degraded banks for partial loads | LP-20, LP-13 | STRONG |
| S-9 | [T] **SHOULD NOT** rely on pulse desulfation to recover badly sulfated lead-acid; **MAY** try it on batteries in fair condition | LP-21 | PARTIAL |
| S-10 | [S] **MAY** use flow batteries; stock spare stacks or membranes, pumps and seals for the 10–12 yr renewals | LP-13, LP-54 | PARTIAL |
| S-11 | [S] **MAY** use NiFe where weight doesn't matter and long life does | LP-14 | PARTIAL |
| S-12 | [S] **MAY** use flywheels only as seconds-to-hours buffers | LP-15, LP-16 | PARTIAL |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L355 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-5-1"></a>

##### 5.1 Evidence
- **LP-40** Gerber, Vossos et al. 2018 (LBNL): "a medium sized office building using DC distribution has an expected baseline of 12% savings, but may also save up to 18%"; "DC is most advantageous in buildings with large solar capacity, large battery capacity, and high voltage distribution" → PARTIAL (simulation).
- **LP-41** NFPA Home Electrical Fires (2020–2024 US):
  - "arcing from operating equipment was the source in 64 percent of fires";
  - "Cable wire or cable insulation was the item first ignited in the largest share of home electrical fires (36 percent)".
  - → Arcing in wiring and connections is the dominant mode — STRONG (national data; houses, not habitats).
- **LP-43** CPSC (GFCI economics memo): "An earlier UL study found GFCI protection to be 81% to 95% effective in preventing electrocution deaths" → estimate from incident review → PARTIAL.
- **LP-42** CPSC (AFCI economics memo): AFCIs "could have prevented 50% or more of these fires" → **estimate, not an observed outcome** → PARTIAL.
- **LP-08** Laukamp 2013: aluminium cable mishandling and DC connectors caused fires; the inverter is a "hot-spot" → PARTIAL.
- **LP-44** Assink, Gillen, Bernstein 2005 (Sandia NEPO cable ageing): "curvature results in a lowering of the Arrhenius activation energy at lower temperatures implying that typical extrapolation of high temperature results over-estimates material lifetimes" → **don't trust 10 °C-rule-of-thumb lifetimes for cable; condition-monitor** — STRONG (lab, 5-yr programme).
- **Gaps:**
  - DC arc physics and DC arc detection outcomes: no source fetched.
  - Grounding/isolation-monitoring outcomes: no source fetched.
  - LSZH (low-smoke zero-halogen) cable outcome data: no source fetched.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L374 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-5-2"></a>

##### 5.2 Architecture sketch (diagram-as-text) [S]
```
 GEN A (PV)──MPPT──┐                       ┌──► CRITICAL DC BUS (fire det, fans,
 GEN B (wind/hydro)┼──► MAIN DC BUS ──┬────┤     scrubbers, water pump, med fridge,
 GEN C (fuel cell /│     (fused,      │    │     emergency light)  ← own fuse panel,
   outside genset)─┘     isolation    │    │     own battery string, manual bypass
                         monitor)     │    └──► ESSENTIAL (crop light, cooking)
 BATT A ──fuse/contactor──┤           │         ← load-shed contactors by tier
 BATT B ──fuse/contactor──┘           └──► INVERTER(S) → AC loads (≥2, one spare)
 Every feed: overcurrent device · lockable isolator · label · meter point
 Wet areas / hand-held tools: RCD/GFCI. Living/sleep circuits: AFCI where available.
```
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L391 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-5-3"></a>

##### 5.3 Defaults — distribution and protection
| # | Default | Evidence | Label |
|---|---|---|---|
| D-1 | [S] **SHOULD** use a DC backbone where PV and batteries dominate; **MAY** use AC where rotating generators dominate | LP-40 | PARTIAL |
| D-2 | [S] **MUST** give the critical bus its own protection, storage string and manual bypass, separate from essential and comfort loads | Existing degrade tiers; LP-05 (long outages cause most loss) | PARTIAL |
| D-3 | [S] **MUST** put overcurrent protection on every conductor and a lockable isolator on every source and feeder | Precedent (electrical codes) + LP-41 | PARTIAL |
| D-4 | [E] **MUST** fit residual-current (GFCI/RCD) protection on all wet-area, outdoor, workshop and hand-tool circuits | LP-43 | PARTIAL |
| D-5 | [S] **SHOULD** fit arc-fault protection on living and sleeping circuits | LP-42 (estimate), LP-41; **MISSION TIEBREAK** (cautious = fit) | SPECULATIVE |
| D-6 | [T] **MUST** use one DC connector family with matched crimp tools; never mix brands; torque every lug to spec and mark it | LP-08 | PARTIAL |
| D-7 | [T] **SHOULD** operate DC isolators and switches several times every 12 months, and thermally scan connections under load every 3 months | LP-08; intervals **MISSION TIEBREAK** | SPECULATIVE (interval) |
| D-8 | [S] **SHOULD** run cables cool, out of hot zones, and condition-monitor insulation (visual, bend, IR test) rather than trust rated life | LP-44 | PARTIAL |
| D-9 | [S] **SHOULD** use low-smoke, halogen-free cable inside the envelope | No outcome data; **MISSION TIEBREAK** | SPECULATIVE |
| D-10 | [S] **SHOULD** use an isolation monitor on ungrounded DC systems and a single documented earthing point | No outcome data; **MISSION TIEBREAK** | SPECULATIVE |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L413 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-6-1"></a>

##### 6.1 Design rules (jot)
- Burn-in:
  - 72% of BESS failures came in construction, commissioning or ≤2 yr (LP-19);
  - PV failures cluster early (LP-06, LP-07);
  - → [S] **MUST** run the complete plant in its final configuration, at realistic load, before sealing. Duration **MISSION TIEBREAK: ≥24 months** (cautious end of the LP-19 "first two years of operation" window) — SPECULATIVE.
- Fault-tolerant arrays: the KRUSTY concept of many small converters so half can fail (LP-22) → [S] **SHOULD** prefer several smaller inverters, chargers and generators over one large unit — PARTIAL.
- Commissioning quality (installation faults ≈ 35% of PV fire damage, LP-08) → [S] **MUST** have an independent second-person check of every termination against a written checklist — PARTIAL.
- Diesel or genset only outside the envelope (G-1).
- Batteries in their own compartment (S-2).
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L427 | applies: Prep 6; Prep 5 | skip: 0 -->
<a id="src-lp-6-2"></a>

