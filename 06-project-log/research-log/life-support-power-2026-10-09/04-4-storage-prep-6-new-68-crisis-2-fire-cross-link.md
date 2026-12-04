# 4. Storage (Prep 6 new §6.8; Crisis 2 fire cross-link)

<!-- src: life-support-power-2026-10-09.md L261 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-4-1"></a>

##### 4.1 Comparison table
| Chemistry / type | Cycle life | Calendar life & temperature | Closed-atmosphere hazard | Notes | Label |
|---|---|---|---|---|---|
| Li-ion LFP | 4,800 cycles at 80% DOD (LP-13); longest-lived in Sandia test (LP-12) | 16 yr (LP-13); temperature-sensitive (LP-12) | Onset 195 °C; least gas (50 mmol); CO 4% (LP-09); vent gas 0.02 mol/Ah, max 446 °C (LP-11); HF 20–200 mg/Wh across types (LP-10) | Best Li-ion safety choice | STRONG (lab) |
| Li-ion NMC | 3,040 cycles (LP-13) | 13 yr (LP-13) | 0.07 mol/Ah vent gas, CO 36%, vent gas to 1,050 °C (LP-11); CO 13% (LP-09) | Avoid inside the envelope | STRONG (lab) |
| Sodium-ion (NVPF) | — | — | 0.05 mol/Ah; vent gas max 265 °C (LP-11) | Little field data (gap) | PARTIAL |
| Lead-acid | 3–4 yr at 1 cycle/day (LP-13); field MTTF 5.5 yr (LP-20) | 14 yr on float at 25 °C; 5 yr in UPS conditions (LP-13) | H₂ when charging (LFL 4%, LP-53); acid | Desulfation doesn't save badly sulfated cells (LP-21) | STRONG |
| Nickel-iron | Very long | "up to 25 years" (LP-14) | H₂ evolution during charge (LP-14) | Abuse-tolerant; low energy, 19–55 Wh/kg | PARTIAL |
| Vanadium/redox flow | Stack ~10–12 yr; pumps MTBF 12–13 yr (LP-13) | Electrolyte "essentially does not degrade" (LP-54) | Aqueous, non-flammable electrolyte, but corrosive | Many pumps and seals to maintain | PARTIAL |
| Pumped hydro | — | 60 yr; RTE 80% (LP-13) | None | Needs elevation and water mass | PARTIAL |
| Hydrogen (electrolyser + fuel cell) | — | Stacks modelled 30 yr (LP-13) | H₂ LFL 4% | RTE 34% | PARTIAL |
| Thermal storage (hot/cold mass) | — | — | — | Use directly for thermal loads; gap: no closed-habitat data | SPECULATIVE |
| Flywheel | 100,000s of cycles (LP-15) | >20 yr (LP-15) | Rotor burst | 25–55%/day self-discharge (LP-16) | PARTIAL |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L279 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-4-2"></a>

##### 4.2 Evidence (quotes)
- **LP-09** Golubkov et al. 2014: "the cell containing LFP showed the best safety characteristics. The LFP cell had the highest onset temperature (195 °C), the smallest temperature increase during the thermal runaway (210 °C), the lowest amount of produced gas (50 mmol) and the lowest percentage of toxic CO in the gas (4%)" → STRONG (controlled lab). Also: "Batteries with higher energy content (5.7 W h and 9.9 W h) performed worse in safety tests."
- **LP-11** Ferdigg et al. 2025: "LFP releases the least amount of vent gas at 0.02 mol/Ah (41% H2, 27% CO2, 8% CO), followed by NVPF at 0.05 mol/Ah" → STRONG (lab).
- **LP-10** Larsson et al. 2017:
  - "large amounts of hydrogen fluoride (HF) may be generated, ranging between 20 and 200 mg/Wh";
  - "The immediate dangerous to life or health (IDLH) level for HF is 0.025 g/m 3 (30 ppm)";
  - "an even greater risk in confined or semi-confined spaces".
  - → STRONG (lab, multiple cell types).
  - **Arithmetic:** 10 kWh bank → 0.2–2 kg HF. In 1,000 m³ (35,300 ft³) → 200–2,000 mg/m³ = **8–80× IDLH**. In a 200 m³ (7,060 ft³) module → 40–400× — SPECULATIVE (assumes full release and even mixing; directionally STRONG).
- **LP-12** Sandia (Preger group) 2026 poster: "This data represents the broadest, long-term public study of Li-ion cell performance and safety". Cells still "Above 80% capacity" after ~8 yr of cycling: LFP 9 of 33; NCA 0 of 31; NMC 0 of 32 (table values). "LFP and NMC cells exhibited an inverse dependence on temperature during cycling." → LFP lasts longest; temperature control matters — STRONG (long lab study).
- **LP-13** PNNL-33283 (2022): calendar life LFP 16 yr, NMC 13 yr; lead-acid "calendar life of a lead-acid battery kept on float at 25°C is estimated at 14 years"; flow battery "Pumps have a mean time before failure of 12–13 years" → PARTIAL (grid cost-model assumptions).
- **LP-14** Abarro et al. 2023 (NiFe): "can last up to 25 years without deterioration under overcharged or overdischarged conditions"; issues: "the passivation of the Fe electrode and the inherent hydrogen gas evolution during charging" → PARTIAL (review).
- **LP-17** ISS Li-ion thermal-runaway propagation test (NASA 2017): battery ORU of 30 cells, "3.95 V/cell End of Charge Voltage", "10 year (60,000 cycles) life"; result "No propagation of TR to adjacent cells"; design used flame-trap pressure relief, radiant heat barriers and cell spacing → a pack can be designed to contain one failing cell — STRONG (full-scale test, flight design).
- **LP-18** ISS Li-ion status (NASA 2018): "Batteries being operated at EOCV of 3.95V"; "Batteries are performing well after ~10,500 LEO cycles" → charge derating used operationally, with healthy capacity after ~10,500 cycles — STRONG (flight ops).
- **LP-19** EPRI 2024 (BESS failures):
  - "the majority (72%) of failures where the system age is known happen during construction, commissioning, or within the first two years of operation";
  - "Only 3 incidents, or 11% of classified incidents, are attributed directly to the cells";
  - "Between 2018 and 2023, the global grid-scale BESS failure rate has dropped 97%".
  - → STRONG (global incident database; small classified n = 26).
- **LP-20** Carrasco et al. 2014 (13,000+ Moroccan solar home systems): battery "MTTF was 5.5 years"; "batteries operate even when the remaining capacity is much lower than 80%" → plan lead-acid replacement at ~5 yr; degraded banks still give partial service — STRONG (large field programme).
- **LP-21** Cooper 2002 (WVU thesis): "pulse charging failed to improve the condition of sulfated batteries. Pulse charging did resulted in substantial improvements if the battery's condition was classified as fair." → PARTIAL.
- **LP-53** PubChem hydrogen: "Lower: 4.0%; upper: 75% (% by vol)" → STRONG.
- **Lead-acid H₂ arithmetic (Faraday):**
  - 1 Ah = 0.0373 mol e⁻ → 0.0187 mol H₂ per cell per Ah of overcharge ≈ 0.456 L at 25 °C.
  - 48 V bank (24 cells) equalising at 10 A → ≈ 4.5 mol/h ≈ 110 L/h H₂.
  - Sealed 20 m³ (706 ft³) room: 1% (25% LFL) in ≈ 1.8 h; 4% LFL in ≈ 7 h.
  - → Ventilation is non-negotiable — STRONG physics; numbers indicative.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L311 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-4-3"></a>

##### 4.3 Battery compartment concept (diagram-as-text) [S]
```
        HABITAT (sealed, crew)          │  BATTERY COMPARTMENT (isolatable)
  ┌────────────────────────────────┐    │  ┌──────────────────────────────┐
  │  DC critical bus ◄──fused feed─┼────┼──┤ LFP strings A | B (separate)  │
  │  gas alarm repeater (H2,CO,HF) │    │  │ cells spaced + heat barriers  │
  │  manual isolation handles      │    │  │ per-string fuse + contactor   │
  └────────────────────────────────┘    │  │ temp sensor per module (BMS)  │
          ▲ fire-rated wall + sealed     │  │ H2 / CO / HF sensors high+low │
          │ cable penetrations           │  │ dedicated vent → OUTSIDE or   │
          │ (no shared ductwork)         │  │   sealed sacrificial volume   │
                                         │  │ dampers close on alarm        │
                                         │  └──────────────────────────────┘
  Rule: a battery event must be survivable with the compartment written off.
```
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L331 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-4-4"></a>

