# From [`life-support-power-2026-10-09.md`](../../06-project-log/research-log/life-support-power-2026-10-09.md) (3)
##### 3.2 Evidence (quotes)
- **PV fleet field data**
  - **LP-05** Golnas & Voss (SunEdison), 3,600 tickets across 450 systems in 27 months:
    - inverters show the "Highest frequency of issues" and "Largest share of energy loss";
    - "50% of energy loss caused by 5% of incidents";
    - "Largest losses represent long outages";
    - "Identified module failures represent a very small fraction".
    - → Spares and skills go to inverters — PARTIAL (one operator, commercial fleet).
  - **LP-06** IEA-PVPS T13-01:2014:
    - "Due to transportation damages 5% of all failure cases occur. The most important failures in the field are j-box failure, glass breakage, defective cell interconnect, loose frame, and delamination."
    - "Two percent of the PV modules are predicted not meet the manufacturer's warranty after 11-12 years".
    - → Inspect on arrival; hold spare modules ≥2–5% — STRONG (multi-fleet review).
  - **LP-07** IEA-PVPS T13-09:2017 (paraphrase, not quoted): failures accumulate in early years; bypass-diode defects spread over roughly the first 10 years; PID can cause very fast degradation → burn-in before sealing — STRONG.
  - **LP-08** Laukamp et al. 2013 (Fraunhofer ISE, ~180 PV fire/heat cases):
    - "Installation faults and product defects ... caused roughly 35 % of damages, each".
    - Aged DC switches: "testing of aged DC switches found increased resistance ... Operating the switches several times reduced the resistance markedly".
    - → Commissioning quality and exercising DC switches — PARTIAL.
- **Wind (polar analog)**
  - **LP-24** Lucci, Alegre, Vigna 2022 (Antarctic Science):
    - "only one permanent and four summer stations use renewables to meet more than 50% of their energy needs";
    - "vibrations and fractures of the rotor blades have been some of the key technical issues";
    - "At Princess Elisabeth Station, three turbines broke";
    - "only four of the initial eight turbines remained fully operational";
    - direct drive "with no gearbox and no lubricant fluids, which reduces maintenance";
    - "wind power is the only source of energy at Princess Elisabeth Station during the dark winter months".
    - → Expect turbine attrition; keep dissimilar backup — STRONG (multi-station review).
  - **LP-25** AAD Mawson wind page: "In 2017, one of the turbines suffered a critical failure and is no longer operational." → One of two turbines lost after ~14 yr — STRONG (single operator, primary).
  - **LP-26** AAD 2004 magazine (first year at Mawson): "typically providing 60 percent of the station load"; "At times, the penetration has reached 80 percent." → Wind–diesel hybrid, not wind only — STRONG.
  - **LP-27** Waterhouse (AAD electrical engineer):
    - direct-drive turbines chosen because of gearbox problems at Casey;
    - "one 128 kilowatt diesel genset is run at all times to provide spinning reserve, typically at a minimum load of 50 kilowatts".
    - → Hybrid systems keep a grid-forming source online — PARTIAL.
  - **LP-28** Sumanik-Leary et al. 2013: locally manufactured turbines built "with basic hand tools"; "20% lower net present cost" where maintenance services exist → feasible to build, but they need maintenance — PARTIAL.
  - **LP-29** Neves et al. 2015 (blueEnergy, Nicaragua): corrosion, guy-wire failures ("one of them less than a year after installation"), magnet corrosion → stator failure, lightning — PARTIAL.
- **Micro-hydro**
  - **LP-33** Butchers et al. 2020 (24 Nepal sites): "trained operators delivered a higher standard of maintenance, however, technical issues were identified that arise during the design, manufacture and installation phases"; shocks include "departure of trained operators" → train ≥2 operators per site — PARTIAL.
  - **LP-31** Smith, *Motors as Generators for Micro-hydro Power*: "a guide to the use of induction motors for electricity generation in remote locations" → STRONG precedent for the technique (practitioner manual).
  - **LP-32** Kathamba, Kenya: "An IP55 1.5 kW 3phase induction motor ... was selected for use as the generator" → PARTIAL (single site).
- **Biogas**
  - **LP-34** Lohani et al. 2025 (2,559 Nepal households): "54% of biogas plants had been abandoned, primarily due to a malfunctioning mixer, the main valve or the gas pipe" → spares and cleaning — PARTIAL.
  - **LP-35** ABC Kenya 2022: functionality raised "from 60 to 81%" with programme support; survey: "82% of all available biodigesters were functional" → support systems matter — PARTIAL.
  - **LP-36** Vranová et al. 2026 (H₂S): "rapid loss of consciousness"; "sudden loss of the ability to detect the gas by smell" → never rely on smell; fixed H₂S detection — STRONG (toxicology).
- **Fuel cells and diesel**
  - **LP-37** Kurtz, Saur, Sprik (NREL/TP-5400-60730): "The start reliability of the analyzed systems was 99.5%"; "continuous run time of 65 hours" → good backup start reliability — PARTIAL (telecom).
  - **LP-39** CRC Report 667 (2014): "As diesel fuel ages, it can degrade via thermal and oxidative processes to form polymers and acids" — promoted by heat, oxygen, acids and "certain metals such as copper and zinc"; water at tank bottoms promotes microbes → STRONG (mechanism). **No storage-life months figure verified**; the 6–12-month claim seen in search came from a vendor blog → SPECULATIVE.
- **Heat pumps**
  - **LP-38** Bradford (EST) 2013: "the mean SPF was 2.2 for air source heat pumps and 2.3 for ground source heat pumps" → about 2× resistance heat (SPF 1.0) on average; poor installs drop to 1.3 — PARTIAL.
- **Nuclear (conceptual and operational-safety only)**
  - **LP-22** Gibson et al. 2018 (KRUSTY):
    - "core temperature varied less than 4 percent off its nominal operating setpoint of 800 °C during thermal load variations of over 175 percent" → self-regulating behaviour in a test;
    - "an array of 250-We engines could produce a maximum power level of 2 kWe but still be able to produce the required 1 kWe if half of the engines or heat pipes failed" → redundancy-by-array idea — PARTIAL (28-h ground test, TRL 5; not a fielded product).
  - **LP-23** NASA MMRTG fact sheet: 110 W electric; "Operating Life At least 14 yrs" → too small for a habitat; at most a sensor or beacon backup — PARTIAL.
  - → **No crew-built or crew-maintained fission. No design detail recorded (out of scope by rule).**
- **Flywheels**
  - **LP-15** Amiryar & Pullen 2017: "high cycle life (hundreds of thousands), long calendar life (more than 20 years)"; "flywheel self-discharge at a much higher rate than other storage mediums and flywheel rotors can be hazardous" — PARTIAL.
  - **LP-16** Amiryar & Pullen 2020: "25% discharge at 0.01 Pa" over 24 h → minutes-to-hours buffering only — PARTIAL.
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L237 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-3-3"></a>

##### 3.3 Defaults — generation
| # | Default | Evidence | Label |
|---|---|---|---|
| G-1 | [E] **MUST NOT** run any combustion engine, burner or biogas engine on habitat air or exhaust it into habitat air. Combustion air intake and exhaust go fully outside the sealed envelope; if that can't be guaranteed, no combustion generation | §2.2 arithmetic (≈257 person-equivalents of O₂ per 10 kWe); DL-15/16 | STRONG (stoichiometry) |
| G-2 | [S] **MUST** have ≥2 dissimilar generation types able to carry keep-alive | Existing Prep 6; LP-24 (turbine attrition, diesel retained), LP-25 | STRONG |
| G-3 | [S] **SHOULD** prefer direct-drive (gearless) wind turbines | LP-27, LP-24 | PARTIAL |
| G-4 | [T] **SHOULD** treat the inverter as the most likely PV outage; keep spare inverter(s), boards and fans; restore long outages first | LP-05 | PARTIAL |
| G-5 | [T] **MUST** inspect PV modules on arrival and hold ≥5% spare modules (cautious end) | LP-06; **MISSION TIEBREAK** | SPECULATIVE |
| G-6 | [T] **MAY** use biogas only with ≥2 trained operators, spare mixer, valves and pipe, a routine cleaning schedule, and fixed H₂S plus CH₄ detection | LP-34, LP-35, LP-36 | PARTIAL |
| G-7 | [T] **SHOULD** use micro-hydro where a protected flow exists, with ≥2 trained operators | LP-33, LP-31 | PARTIAL |
| G-8 | [T] **SHOULD** store fuel cool, dry, water-drained, away from copper and zinc fittings; test fuel every 6 months before relying on it | LP-39; interval **MISSION TIEBREAK** | PARTIAL / SPECULATIVE (interval) |
| G-9 | [S] **SHOULD** keep a grid-forming source online in hybrid systems (battery inverter or minimum-loaded genset) | LP-27 | PARTIAL |
| G-10 | [T] **SHOULD** heat with heat pumps rather than resistance where hardware allows; commission and verify SPF | LP-38 | PARTIAL |
| G-11 | [S] **MAY** use H₂ fuel cells as backup only if H₂ is stored outside the envelope or under two-stage H₂ detection: alarm at ≤0.4% vol (10% LFL, matching the SMAC hydrogen value in the air track), isolate and ventilate at ≤1% vol (25% LFL) (*revised P0-31g 2026-10-09*) | LP-37, LP-53; alarm level **MISSION TIEBREAK** | PARTIAL / SPECULATIVE (alarm level) |
| G-12 | [E] **MUST NOT** plan on fission or RTG power unless supplied and maintained by a specialist programme; no crew design work | LP-22, LP-23 | SPECULATIVE (habitat) |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L261 | applies: Prep 6 | skip: 0 -->
<a id="src-lp-4-1"></a>

