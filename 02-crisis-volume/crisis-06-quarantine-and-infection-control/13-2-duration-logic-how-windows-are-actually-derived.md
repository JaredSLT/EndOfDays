# 2. Duration logic: how windows are actually derived
<!-- /src -->

<!-- src: phase3-gapfill-pathogen-quarantine-ethics.md L32 | applies: Crisis 6 | skip: 0 -->
<a id="src-phase3-gapfill-pathogen-quarantine-ethics-l32"></a>

###### 2.1 Incubation-distribution method: STRONG (method), pathogen-specific (numbers)

- Classic finding: incubation periods follow a **right-skewed (often lognormal) distribution**. Sartwell 1950, *Am J Epidemiol* 51:310 (QE-07). Jot: the tail is what matters for release decisions.
- **Method** (Nishiura smallpox reanalysis, reported in *Theor Biol Med Model* 2008; 5:20, QE-08): fit a distribution to cases with a known single-day exposure, then pick a percentile.
  - Data reported there: smallpox n = 131, mean 12.5 d (SD 2.2); 99th percentile 18.6 d (95% CI 16.8–22.2), which gives a "~23 d" quarantine for >99% assurance. Historical practice had been 14–16 d "based on professional experience … not on an explicit statistical analysis."
  - **Use in handbook:** this is a **worked example of the method only**. Smallpox numbers MUST NOT become a default.
- **Residual-risk framing** (Lauer et al. 2020, *Ann Intern Med* 172:577, PMC7081172, QE-11):
  - SARS-CoV-2: median incubation 5.1 d; 97.5% of symptomatic cases show symptoms within 11.5 d. Under conservative assumptions, about **101 per 10 000** symptomatic cases would show symptoms *after* a 14 d quarantine (482 per 10 000 at the 99th-percentile estimate).
  - Authors' point (paraphrase): whether that leak rate is acceptable depends on the infection risk in the monitored group and on the cost of missing cases. **That choice is a value judgment. The data do not make it.**
  - Jot: **every quarantine window = percentile × acceptable leak rate.** The charter must name who sets the acceptable leak rate.
- **Spread across pathogens is large** (Lessler et al. 2009, *Lancet Infect Dis* 9:291, QE-10). Median incubation estimates for respiratory viruses ranged from under 1 d (influenza B) to about 12.5 d (measles). Jot: one fixed window is either wastefully long or dangerously short for most agents.
- **Small samples make tail estimates unstable.** Farewell et al. 2005, *Stat Med* 24:3431, "SARS incubation and quarantine times: when is an exposed individual known to be disease free?" (QE-09). Djaafara et al. 2021 (QE-13) also note that maximum-incubation estimates usually rest on limited samples. Jot: report CI, not just a point.
  - *ER 2026-10-07 (QE-09 abstract read, browser):* the "small samples" point is QE-13's; QE-09's abstract says "a wide class of models for incubation times should be considered" because a likelihood's apparent informativeness "depends on the choice and generalizability of a model", and "There will usually remain a probability of releasing from quarantine some infected individuals" (impact depends on epidemic size). Jot: model choice is a second source of tail uncertainty; zero-leak release is not achievable.
<!-- /src -->

<!-- src: phase3-gapfill-pathogen-quarantine-ethics.md L46 | applies: Crisis 6 | skip: 0 -->
<a id="src-phase3-gapfill-pathogen-quarantine-ethics-l46"></a>

###### 2.2 Why universal fixed durations are not defensible

| Reason | Evidence | Grade |
|---|---|---|
| Incubation differs by pathogen by more than an order of magnitude | Lessler 2009 (QE-10) | STRONG |
| Tail percentile ≠ maximum; any window leaks some cases | Lauer 2020 (QE-11); Nishiura (QE-08) | STRONG |
| Some agents have very long or variable latency; symptom-watch cannot clear them in practical time | WHO rabies fact sheet: incubation "typically 2–3 months but may vary from one week to one year" (QE-15). WHO TB fact sheet: about a quarter of people globally infected, about 5–10% eventually develop disease (QE-16) | STRONG (that long-latency agents exist) |
| Asymptomatic / pre-symptomatic spread and under-reporting weaken symptom-based release | Djaafara 2021 cites under-reporting and asymptomatic cases as "invisible transmission sources" (QE-13) | STRONG–PARTIAL |
| Even famous fixed windows were analogy-based heuristics | Apollo 21 d crew quarantine: ICBC chose "at least 21 days" because "most terrestrial disease agents" produce symptoms within 21 d (Johnston et al., NASA SP-368, NTRS 19760005600, PP-03) | STRONG (history) |
| Unknown biology: no credible universal test | COSPAR 2024 note: "universal biohazard testing, proven sterilization processes or general risk management measures might not be credible without evaluating evidence of extinct or extant life" (PP-01) | STRONG (that it is unknown) → **durations SPECULATIVE** |
<!-- /src -->

<!-- src: phase3-gapfill-pathogen-quarantine-ethics.md L57 | applies: Crisis 6 | skip: 0 -->
<a id="src-phase3-gapfill-pathogen-quarantine-ethics-l57"></a>

###### 2.3 Observation-period design (process: STRONG)

- **Clock start:** last credible exposure, not arrival time, unless arrival time is the last exposure. If someone in the cohort turns positive, the clock resets for the others in that cohort (charter blank: reset rule).
- **Cohort size:** small cohorts limit how many people a reset affects (Crisis 6.2 cohorting).
- **Active monitoring:** scheduled symptom and temperature logs on the 24 h Earth clock (P0-18). Privacy-gated chart; the public board shows cohort status only (P0-14).
- **Release:** (a) window elapsed with no signs, **and** (b) test criteria met if a validated test exists, **and** (c) the clearance authority signs.
- **Extension triggers:** cohort case; new exposure; test positive or equivocal; new information about the agent.
- **Review cadence:** fixed review interval (charter blank). The hold MUST NOT run open-ended without a recorded review.
<!-- /src -->

<!-- src: phase3-gapfill-pathogen-quarantine-ethics.md L66 | applies: Crisis 6 | skip: 0 -->
<a id="src-phase3-gapfill-pathogen-quarantine-ethics-l66"></a>

###### 2.4 Testing where available: STRONG (logic); habitat-dependent (capacity)

- A negative test ≠ cleared. Test sensitivity, timing relative to exposure, and specimen type all matter. Use **serial** testing where the SOP has one.
- **Unknown agent ⇒ no validated test.** Fall back to observation, clinical surveillance, and environmental monitoring. Flag SPECULATIVE.
- Apollo analog (PARTIAL; ethics-gated): the Lunar Receiving Laboratory exposed **test plant and animal species** to lunar material as part of the sample release decision (PP-03). For the habitat: MAY consider biological sentinel methods only with animal-welfare review (Prep 18) and only as supplementary evidence.
<!-- /src -->

<!-- src: phase3-gapfill-pathogen-quarantine-ethics.md L72 | applies: Crisis 6; Crisis 24 | skip: 0 -->
<a id="src-phase3-gapfill-pathogen-quarantine-ethics-l72"></a>

###### 2.5 Declaring an internal outbreak "over" (Crisis 6 / Crisis 24 interface)

- Common heuristic: no new cases for **2× the longest incubation period**. Example: WHO Ebola criterion of 42 d (2 × 21 d) after the last case's outcome, followed by enhanced surveillance (QE-12).
- Critique (Djaafara et al. 2021, *Am J Epidemiol*, PMC8024054, QE-13):
  - Under the WHO 42-day criterion, confidence that the outbreak was over was low (<46%) in most simulated scenarios.
  - Recrudescence happened in the field: 3 premature end declarations in Liberia 2015–16.
  - Proposed alternative: a probabilistic confidence threshold that accounts for reporting rate, reproduction number, and the delay from onset to outcome.
- Jot: the "2× max incubation" rule is a **PARTIAL heuristic**. The handbook SHOULD pair any declaration with an enhanced-surveillance period, and SHOULD use a probabilistic method when an [S] epidemiology-competent member exists.
<!-- /src -->

<!-- src: phase3-gapfill-pathogen-quarantine-ethics.md L104 | applies: Crisis 6 | skip: 0 -->
<a id="src-phase3-gapfill-pathogen-quarantine-ethics-l104"></a>

