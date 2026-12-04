# 3.5 Emergency checklists and quick-reference cards
- Already in the wiki: read-do checklists cut missed steps 23% → 6% (GO-04); Crisis 0 rule 0b.
- Stress narrows attention: "When experiencing stress, human attention narrows—a phenomenon referred to as tunneling"; "under stress a pilot may focus on a single cockpit indicator and not notice other indications" (EC-29).
- "Many non-normal situations involve a single, well-isolated malfunction. However, even these situations often go beyond the scope of published procedures and checklists" (EC-29).
- US Airways 1549 (EC-30): "The ENG DUAL FAILURE checklist that US Airways procedures required pilots to use was long and complicated and not designed for a low-altitude emergency"; "the pilots only completed the first nine of fifteen steps from Part 1, and none of Parts 2 and 3 of the checklist." Its ditching guidance "was not consistent with a separate, stand-alone ditching checklist".
- Apollo 1 (EC-14): "No procedures for this type of emergency had been established either for the crew or for the spacecraft pad work team."

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-23 | **MUST** write each emergency card for the **shortest** time the emergency allows; put the life-saving steps first; split long procedures into *first minute* and *after stable* | EC-30, EC-29 | PARTIAL |
| C-DP-24 | **MUST** keep ≤3 memory items for everyone [E] (§4 card); everything else is read-do | EC-29; GO-04 | PARTIAL |
| C-DP-25 | **MUST** keep one source per procedure; when two cards cover the same event they must say the same thing (version stamp) | EC-30 | PARTIAL |
| C-DP-26 | **MUST** time every card in drills; a card that cannot be finished inside its emergency's reserve time is rewritten | EC-30 | PARTIAL ; MISSION TIEBREAK (method) |
| C-DP-27 | **MUST** write a card for every hazardous test or unusual operation before it starts, including how people get out and who stands by | EC-14 | PARTIAL (case) |
| C-DP-28 | **SHOULD** end every card with *if this card does not fit: protect breath, buy time, gather, re-assess* | EC-29 | SPECULATIVE |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L220 | applies: Prep 22 | skip: 0 -->
<a id="src-ec-3-6"></a>

##### 3.6 Stress effects on performance
- "Even quite mild acute uncontrollable stress can cause a rapid and dramatic loss of prefrontal cognitive abilities" (EC-31) — **STRONG** (neuroscience review; mechanism).
- Freezing (EC-33): "'Freezing' causes evacuation delays which increase the danger, establishing a closed loop process"; "Cognitive limitations help to explain why survival training works".
- Stress inoculation training meta-analysis (EC-32): 37 studies, 1,837 participants — "an effective means for reducing performance anxiety, reducing state anxiety, and enhancing performance under stress" — **STRONG** (meta-analysis).
- Expert decisions under time pressure (EC-36): "In over 80% of the decision points" commanders recognised the situation as a known prototype; "In less than 12% of them was there any evidence of simultaneous comparisons" — **PARTIAL** (26 commanders; interview study).
- CRM (EC-34): positive reactions, but learning and behaviour results "mixed", and "we cannot ascertain whether CRM has had an impact on the organization's bottom line (i.e., safety)" — **PARTIAL**. United 232/811 (EC-35): "In both cases the Captain stated that training in CRM contributed significantly to the overall effectiveness of the crews." — PARTIAL (case self-report).
- Mir fire (EC-20): "Any crew working together will be better equipped to deal with anomalies if all the team is equally qualified on systems and emergency response procedures."

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-29 | **MUST** train first actions by repetition until automatic, under realistic stress (noise, smoke simulant, dark, time pressure) | EC-32, EC-33, EC-31 | STRONG (SIT) / PARTIAL |
| C-DP-30 | **MUST** train every adult [E] in the same emergency basics as responders (masks, doors, extinguisher on small fires, roll call), not only a response team | EC-20; DL-13 | PARTIAL |
| C-DP-31 | **SHOULD** build recognition: drill many varied scenarios rather than one script (link Crisis 22, vary scenarios) | EC-36 | PARTIAL |
| C-DP-32 | **SHOULD** teach crew-coordination behaviours (closed-loop calls, speaking up, task assignment) — reinforces Crisis 0 rule 0a | EC-34, EC-35; EB-23, GO-02 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L240 | applies: Crisis 22 | skip: 0 -->
<a id="src-ec-3-7"></a>

##### 3.7 Drills (link only)
- Cadence, AAR, no compulsory debrief, in-situ drills, boosters = **already in [Crisis 22](../../../02-crisis-volume/crisis-22-drill-and-after-action-while-in.md)** — not repeated.
- Additions from this track (proposed): timed card test (C-DP-26); full-population refuge occupancy test (C-DP-8); door / hatch closure test (C-DP-3); alarm end-to-end test (C-DP-21); **compound-failure drill** at least twice a year: two simultaneous top events + loss of the incident lead (§3.9, §5.4) — MISSION TIEBREAK.
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L248 | applies: Crisis 3; Crisis 29 | skip: 0 -->
<a id="src-ec-3-8"></a>

##### 3.8 Compound and cascading failures — how they happen
**What happens (mechanisms, jot):**
1. **Shared cause** — two "redundant" items fail together because they share a place, feed, crew, software or batch. Apollo 13: both O₂ tanks shared one shelf/bay; redesign added "a third tank in a different bay" (EC-13). Piper: control, fire-water and communications all lost "almost entirely" at once (EC-11).
2. **Functional chain** — power → fans/scrubbers → air; power → pumps → water / heat rejection; heat → people + equipment. Apollo 13 (EC-12): tank loss → fuel cells → power, water, CO₂ removal; survival came from moving into the LM and powering down.
3. **Hidden slow drift** — Biosphere 2: O₂ fell 21% → 14% over ~16 months from soil respiration and CO₂ uptake by concrete (CE-07, existing row). Nobody *sees* a slow cascade without trends.
4. **Response causes the next failure** — Perrow (EC-08): precautions add complexity. Thresher (EC-10): flooding → "Saltwater spray on electrical components caused short circuits, reactor shutdown", so the boat lost the means to recover.
5. **Organisational drift** — Texas City (EC-15): deviations "were common practices in 18 previous raffinate splitter tower startups"; operators "likely fatigued from working 12-hour shifts for 29 or more consecutive days"; "simulators were unavailable for operators to practice handling abnormal situations". Deepwater Horizon (EC-16): "the root causes are systemic"; mistakes "reveal such systematic failures in risk management". Columbia / Challenger: TD-27, TD-28 (existing).
6. **Escape path loss** — Mir fire (EC-17/18) and Piper (EC-11): the event removes the way out.

**Arithmetic: how fast air fails when revitalisation stops (closed volume, no leak, no plants)** — SPECULATIVE (arithmetic on LW-01 values)
- CO₂ out 1.31 kg/person/day (LW-01, 95th percentile) = 0.716 m³/person/day at 20 °C ≈ 29.8 L/h → rise ≈ **29,800 / V ppm per hour**, V = free volume per person (m³).
- O₂ use 1.08 kg/person/day (LW-01) = 0.812 m³/day ≈ 33.8 L/h.
- CO₂ IDLH = 40,000 ppm (NIOSH data, EC-63; precedent for limits, data for the value).

| Free volume per person | CO₂ rise | 2,000 → 5,000 ppm (current action level) | 2,000 → 40,000 ppm (IDLH) | O₂ 21.2 → 18.6 kPa (current alarm) |
|---|---|---|---|---|
| 10 m³ (353 ft³) | ≈2,980 ppm/h | ≈1.0 h | ≈13 h | ≈7.6 h |
| 50 m³ (1,766 ft³) | ≈600 ppm/h | ≈5 h | ≈64 h (≈2.7 d) | ≈38 h |
| 200 m³ (7,063 ft³) | ≈150 ppm/h | ≈20 h | ≈255 h (≈10.6 d) | ≈152 h |

- → **CO₂ reaches action levels long before O₂ falls** (CO₂ drives the air clock).
- → In a large habitat a total scrubber failure gives **hours to days**; a fire or a fast leak gives **seconds to minutes**. So a fire or pressure event outranks a scrubber failure, even though both are "air".
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L275 | applies: Crisis 0 | skip: 0 -->
<a id="src-ec-3-9"></a>

