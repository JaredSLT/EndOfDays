# Emergencies track A — FIRE IN A CLOSED ATMOSPHERE (2026-10-09)

*Jot notes. Part of track A. Index, reading key, hazard table, bibliography, placement: [`emergencies-A-physical-2026-10-09.md`](../emergencies-A-physical-2026-10-09.md). Existing material linked, not repeated: Crisis 2 (galley oil fire, battery gas FT-3 with LP-10 HF yield, breathing apparatus at every bunk LA-17, dissimilar suppression, scrub smoke/CO without opening the envelope, O2-candle rules LA-16/18/20, hotwash); Crisis 29 (power); Prep 7 §7.F (fire and O2-generator hazards: materials, O2/H2 siting, breathing sets, smoke scrubbing); Prep 35.1-9 (galley fire blanket/extinguisher, tiebreak). This file adds: fire timeline in sealed volumes, agent toxicity numbers, ISS fire doctrine, post-fire cleanup, detection evidence, and the case studies.*

---

<!-- src: emergencies-A-physical-2026-10-09-fire.md L10 | applies: Crisis 2 | skip: 0 -->
<a id="src-ea-fire-what"></a>

##### Crisis 2 §2.F1 — What happens: fire timeline in a closed volume [E/T]

###### Evidence

- **EA-01** Apollo 204 Review Board (1967): "Death of the crew was from asphyxia due to inhalation of toxic gases due to fire. A contributory cause of death was thermal burns."; "It is estimated that consciousness was lost between 15 and 30 seconds after the first suit failed. Chances of resuscitation decreased rapidly thereafter and were irrevocably lost within 4 minutes." — PARTIAL (one event; 100% O2 atmosphere)
- **EA-02** NASA OSMA: "Their burns were likely survivable." → gas, not flame, kills in a sealed fire — PARTIAL
- **EA-01**: first crew fire report 23:31:04.7 GMT; "The cabin ruptured at a time of about 23:31:19 GMT and at a pressure of at least 29 psia." → in pure O2 at 16.7 psia the closed cabin went from first call to rupture at ≥ 200 kPa (29 psia) in ~15 s — PARTIAL (extreme atmosphere; shows sealed-volume pressure rise)
- **EA-17** BBC 2019 (Losharik submarine): "it was a fire in the battery compartment, and then it spread"; the 14 "died of smoke inhalation" — PARTIAL
- **EA-08** Urban et al. 2024 (Saffire VI, large fires in an uncrewed spacecraft): "Overall, the temperature and pressure rise in the spacecraft were found to be less significant than the increase in carbon dioxide and carbon monoxide." — PARTIAL (real burns in a real closed vehicle, normal air)
- **EA-07** Kerber 2012 (UL side-by-side rooms): "The modern room flashed over in 3:30 to 4:45 and the legacy room flashed over in 29:30 to 34:15" → modern synthetic furnishings take a room to flashover in under 5 minutes — STRONG (repeated full-scale tests)
- **EA-12** FSRI Close Before You Doze: in tests the closed bedroom stayed near 100 °F (38 °C) and 600 ppm CO while the open room reached 500 °F (260 °C) and 6,000 ppm — STRONG (repeated full-scale tests)
- **EA-39 / LX-08** (oxygen-displacing gases; see toxic-atmos file): a closed volume made O2-poor by fire products or agents gives no warning — STRONG
- **LP-10** (existing): Li-ion fires release HF 20–200 mg/Wh — PARTIAL
- **EA-43** McMicken (battery room, below): gases "Hydrogen ... Ethylene, Methane, Carbon Monoxide, Carbon Dioxide" accumulate if a battery runs away without flame → explosion risk on door opening — PARTIAL

###### Timeline (cautious end of the evidence; normal-air habitat)

| Time from ignition | What happens | Source / label |
|---|---|---|
| 0–2 min | Smouldering or small flame; smoke layer forms; detector should alarm | EA-10 — STRONG |
| 2–5 min | Modern-furnished room can flash over; untenable heat/CO in the room of origin | EA-07 — STRONG |
| 3–10 min | Smoke/CO spread through open doors and shared ventilation; closed doors hold rooms tenable | EA-12 — STRONG |
| 10 min – hours | Sealed volume: CO and CO2 rise, O2 falls, HF/HCl from cables and batteries; no outside air to dilute | EA-08, LP-10 — PARTIAL |
| Hours – days | Smouldering re-ignition; residue corrosion; off-gas from cleanup | EA-06, EA-14 — PARTIAL |
<!-- /src -->

<!-- src: emergencies-A-physical-2026-10-09-fire.md L39 | applies: Crisis 2 | skip: 0 -->
<a id="src-ea-fire-actions"></a>

##### Crisis 2 §2.F2 — Immediate actions; ISS fire doctrine [E/T/S]

###### Evidence

- **EA-06**: automatic vehicle response on a fire alarm: "Intramodular and intermodular fans are deactivated, gas introduction is terminated, oxygen generation systems are deactivated, and location specific fans are deactivated, all performed in order to stop flowing air/oxygen towards the combustion event." — STRONG (operational practice, 20 years)
- **EA-06**: crew "will proceed to unpower the equipment behind the panel ... If that does not extinguish the fire, they will utilize a fire extinguisher"; "If the fire extinguisher fails to stop the event, crew will proceed to a partial powerdown of the entire module they are located in, followed by a full powerdown and evacuation of the module. These last steps have significant repercussions and thus is the last resort." — STRONG
- **EA-06**: the crew "will constantly monitor air quality using hand-held combustion product analyzers to ensure their gathering point remains a safe haven with a clean atmosphere." — STRONG
- **EA-06**: fireport = "a specially designed and labeled hole allowing access to the closed volumes without requiring the time or effort to remove panels"; a sampling probe locates the fire behind panels — PARTIAL
- **EA-06** (masks): PBA is "perfect suited to protect the crew during initial egress from a contaminated volume" but "A positive pressure oxygen masks that releases oxygen into the surrounding cabin and creating an oxygen bubble around the crew’s face, is far from ideal when they are near a combustion event"; the filter respirator "cannot filter out carbon dioxide (CO2)", so crew must "be on a PBA when discharging a CO2 extinguisher" — STRONG
- **EA-05** Graf (NASA, ISS fire-response equipment): "the Portable Breathing Apparatus offers no more than 15 minutes of capability, and continued use of hose based supplied oxygen systems increases the oxygen content in a fire situation"; the filtering respirator cartridge is "qualified to provide up to 90 minutes of capability, and because it is a filtering respirator it does not add oxygen to the environment." → supplied-air set for escape and CO2 discharge, filter respirator for search and cleanup in a habitat with normal O2; know which you hold — PARTIAL
- **EA-05**: "Fine Water Mist extinguishes a fire without creating a large volume of air with reduced oxygen and elevated CO2." — PARTIAL
- **EA-01** Apollo 1: "With a slightly higher pressure inside the Command Module than outside, opening the inner hatch is impossible because of the resulting force on the hatch." → fire raises pressure; inward-opening doors can be pinned — PARTIAL
- **EA-01**: hatches were opened about 5 minutes after the first report; "The doctors were not equipped with breathing apparatus" — PARTIAL
- **EA-18** RCI 2019 (Kommersant reconstruction, Losharik): the crew "could easily have evacuated" to the safer section; "Instead, they all fought to extinguish the fire." ; each breathing set gave ≥ 20 min and they were used up — PARTIAL (press reconstruction of a classified event; label as reported)
- **EA-14** Portland Press Herald (USS Miami fire 2012, Navy report): there were "two hour-long periods in which no water was put on the flames" while command and firefighting were reorganised — PARTIAL
- **EA-15** RGO (Vostok station fire, 1982): mechanic Karpenko died in the burning diesel power plant after de-energising wiring per the instructions; crew fought with snow; the roof was failing within ~20 min — PARTIAL (Russian-language source; first-person history)
- **EA-16** BBC (Comandante Ferraz, 2012): "Officials said the fire started in a machine room housing energy generators"; two died fighting it — PARTIAL

