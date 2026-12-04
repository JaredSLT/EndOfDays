# From [`emergencies-C-framework-human-2026-10-09.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md)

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

