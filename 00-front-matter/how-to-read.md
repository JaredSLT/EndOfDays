# How to read this book

### 1.1 Depth tags (all ranks)

| Tag | Meaning |
|---|---|
| **[E]** | Everyone — untrained occupants, children through elders; civic literacy and muscle-memory drills |
| **[T]** | Trained — watchstanders, apprentices, drill leads; operate under supervision |
| **[S]** | Specialist — design authority, deep repair, clinical/force policy enforcement |

Cover three skill-start conditions at cut-off: untrained majority, mixed skills, trained-cadre. Literacy is not permission. Competence gates control unsupervised action.

### 1.2 Bindingness keywords (locked — ADP 1-01 style)

| Keyword | Meaning |
|---|---|
| **MUST** | Non-negotiable for survival, safety, quarantine, or force-use baseline of the local charter |
| **SHOULD** | Strong default; deviate only with recorded justification |
| **MAY** | Technique menu; choose by competence and local conditions |

Doctrine informs. Competent authority decides under local conditions. This open-license handbook cannot invent jurisdiction; binding force is charter-local (**PARTIAL** legal force).

### 1.3 Analog strength

| Tag | Meaning |
|---|---|
| **STRONG** | Repeated outcome data from closed, isolated, or austere operations |
| **PARTIAL** | One study at best; or a real analog whose scale, gravity, ecology, or politics differ materially |
| **SPECULATIVE** | Reasoned extrapolation; treat as hypothesis until Research Appendix validates |

One study is PARTIAL at best. A standard number, statute, treaty, or agency rule is a locator or precedent, not a grade and not the basis of a MUST. Do not invent citations. NASA-STD-3001 and ISO 9706/11108 are locators only. Prefer those locators, and ASHRAE 55, ADP 1-01, and MIL-PRF-121, over fragile URLs.

### 1.4 Units, clock, materials

- **Metric primary**; imperial in parentheses.
- **Earth calendar + 24-hour clock** (habitat local time aligned to Earth 24 h).
- **Materials lists only** — no costs, prices, or market assumptions.
- Print-first; digital secondary.

### 1.5 Evidence rule, precedent rule and MISSION TIEBREAK

*Copied from the register preamble (locked outline §2):*

Compact register of product locks and accepted Phase 0 defaults. Source: **Lock** = user product lock; **P0** = Phase 0 accepted default. **ER** = evidence-based revision (user instruction 2026-10-07: decisions settled from research, not opinion); prior state noted in the row. *2026-10-09 standing rule (user):* laws, treaties, regulations, court rulings, codes, agency rules and religious-authority rulings are **precedent only** ("what was tried"), never a basis. Every MUST/SHOULD/MAY rests on outcome evidence (trials, cohorts, meta-analyses, physiology, engineering test data, documented cases). Where evidence cannot decide, the rule is a **MISSION TIEBREAK** (survival + the health and wellbeing that serve it), labelled SPECULATIVE. Re-base: [`research/phase5-evidence-rebase.md`](../06-project-log/research-log/phase5-evidence-rebase.md); L-rows are user product locks (exempt).

- **Precedent rule (2026-10-09):** laws, treaties, rulings, codes, agency rules and religious-authority rulings = "what was tried" only; see [precedent annex](../03-research-appendix/precedent-annex.md).
- **MISSION TIEBREAK:** used where outcome evidence cannot decide; always labelled and carries SPECULATIVE; all listed in [tiebreaks](../04-decisions/tiebreaks.md).
- **Readiness ratings** (READY TO DRAFT / THIN / GAP): see [audit](../06-project-log/audits/phase4-consistency-audit.md) §9–§10 and the [readiness script](../06-project-log/tools/readiness.py).

### 1.6 User decisions 2026-10-09 (cleanup pass)

- **MISSION TIEBREAK purpose:** every tiebreak serves survival plus health and wellbeing ([P0-29](../04-decisions/register.md#p0-29)).
- **Cautious end:** where evidence gives a range, tiebreaks take the cautious end ([P0-29a](../04-decisions/register.md#p0-29a)). Existing tiebreaks re-checked; revisions [P0-29e](../04-decisions/register.md#p0-29e)..[P0-29j](../04-decisions/register.md#p0-29j).
- **Survival core:** the survival core may be drafted while other chapters are THIN. The core is the emergency card, the day-one sheet, and the air, water, food, power, heat, leak, fire, and accountability procedures. Any other chapter stays in research notes until that chapter's own rating is READY TO DRAFT ([P0-29b](../04-decisions/register.md#p0-29b)). Operator pages state the current action. The register holds the lock. Research logs are not copied into operator pages. Evidence labels stay as they are.
- **Holistic security chapters:** prevention of conflict, de-escalation, community safety, custody, fair process, rehabilitation and reintegration, weapons storage, post-incident recovery; no weapons-use or tactics detail ([P0-29c](../04-decisions/register.md#p0-29c); missing sub-areas in [open gaps §7](../04-decisions/open-gaps.md#security-holistic)).
- **Children born inside:** full truth about the mission and the outside world, disclosed gradually by age, starting before age 3 ([P0-29d](../04-decisions/register.md#p0-29d); Prep 1.6).

### 1.7 Emergency priority order and hazard ranking (P0-32, 2026-10-09)

- **Priority order among simultaneous emergencies** — copied word for word from [Track C §3.9](../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md#src-ec-3-9); it orders the work *inside* Crisis 0 step 3 (*life-support status*); the P0-12 rule order 1–8 is unchanged ([P0-32b](../04-decisions/register.md#p0-32b)):

1. **BREATH, by reserve time** — anything that can take away breathable air in seconds–minutes: **pressure loss · fire/smoke · toxic release** (incl. battery HF, Crisis 2 FT-3). Within this tier work the **shortest reserve time first** (ISS TRes logic, EC-24).
   - Fire sits inside "breath" because it kills by smoke (EC-11, EC-14, EC-37), and it grows, so it usually outranks a steady leak of the same reserve time.
   - Violence in progress and massive bleeding are also minute-scale killers: they stay in Crisis 0 step 1 (*stop the killing hazard*) and Crisis 5 triage — unchanged.
2. **BREATH, slow** — loss of O₂ supply / CO₂ removal with the atmosphere still good: hours–days in a large volume (§3.8). Start dissimilar backup, power-down to lifeboat mode, then fix.
3. **HEAT / COLD** — individual heat stroke: tens of minutes once collapsed (EC-62); habitat-wide: hours–days (SPECULATIVE). Protect the heat-rejection path of the air and power loops first.
4. **WATER** — days (EC-59).
5. **FOOD** — weeks (EC-60, EC-61).
- **Power is not a tier — it is a carrier.** Rank a power failure by what it will stop first (usually breath-slow via fans/scrubbers, then heat, then water). Load-shed in that order (consistent with Crisis 29).
- **Label:** the tier order is **PARTIAL**. It compares separate clocks: breath and smoke on a scale of minutes, a heat-stroke cooling window of about half an hour after collapse, water on a scale of days in severe heat, and food over many weeks. No single study measured those harms in one group, so the order is not repeated outcome data. Applying a spacecraft reserve-time rule to a habitat stays **PARTIAL**. A tier boundary in a given habitat is local arithmetic (**SPECULATIVE** until measured).

- **Hazard ranking:** one method for the book — Likelihood, Consequence, and Time-to-harm, each 1–5, kept as separate judgements. Multiplying those ordinal scores does not set a drill MUST. The product is structured judgement, not measured risk. Every Consequence-5 hazard gets a barrier review whatever its score ([hazard register](../04-decisions/hazard-register.md), MISSION TIEBREAK — SPECULATIVE; [P0-32a](../04-decisions/register.md#p0-32a)).
- **Universal emergency card:** front of the [Crisis volume](../02-crisis-volume/crisis-00-day-one-page-and-first-24.md); stand-alone [template](../05-tools-templates/universal-emergency-card.md).
