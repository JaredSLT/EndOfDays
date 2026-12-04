# Phase 3 Gap-Fill — Stockpile BOM × MTBF Method (U3 / P0-11)

| Field | Value |
|---|---|
| **Project** | Closed Habitat Survival Bible |
| **Document** | Phase 3 gap-fill jot — method notes for BOM × failure/repair → E90 / C12 bridges |
| **Date** | 2026-10-06 (America/Toronto, EDT) |
| **Mode** | **JOT / TABLE ONLY** — no handbook prose; no universal spare counts |
| **Authority** | Phase 0 P0-11 / Uncertainty #3; [`phase1-bom-starters.md`](../../05-tools-templates/bom-starters.md); III.4 stockpile worksheet stub; Prep 5/23/28; Crisis 3 |
| **Judgment** | ≥90-day total-loss + ≥1-year consumable bridge = **PARTIAL** engineering judgment — validate per habitat; **do not claim universal numbers** |
| **Units** | Metric primary |

---
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L15 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l15"></a>

##### 0. One-line thesis

Turn local **BOM × failure rates × repair times × risk target** into spare/consumable depth for **E90** (≥90-day total-loss) and **C12** (≥1-year bridge) — method + fields only; Ready.gov short kits are **insufficient alone**; ISS ECLSS spare philosophy is an **analog**, not a copy-paste BOM.

---
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L21 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l21"></a>

##### 1. Locked floors (do not invent new doctrine)

| Floor | Meaning | Strength |
|---|---|---|
| **E90** | ≥90-day **total-loss emergency** — rations + water-process spares + critical LS consumables while loops repaired | MUST plan; quantities **PARTIAL** |
| **C12** | ≥1-year **consumable bridge** — filters, reagents, critical meds, seed, seals, lubricants, scrubber media as applicable | MUST plan; quantities **PARTIAL** |
| Civic 3–14 d kits | Open-world baseline only | **STRONG** for open world; **insufficient alone** for closed ecology |

Sources: Phase 0 §10–11; Phase 1 BOM scope lock; Ready.gov Food (ST-01) — “several-day” non-perishable framing; CDC emergency water topic (ST-02). *ER 2026-10-07 (CDC page read):* "Store at least **1 gallon** of water per person, per day for **3 days**" (≈3.8 L/person/day); "Try to store a **2-week supply** if possible"; "replace the water every **6 months**". **STRONG** for the open-world short kit only; it is far below Sphere's 15 L/person/day planning floor (ES-17) and does not replace E90/C12.

---
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L33 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l33"></a>

##### 2. Analog limits (honesty)
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L35 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l35"></a>

###### 2.1 Ready.gov / civic kits — STRONG short, wrong scale

- Ready.gov Food (fetched 2026-10-06 EDT): store **at least a several-day** supply of non-perishables; power-out fridge guidance (hours, not months).
- **Transfer:** hygiene, rotation, “foods you will eat,” manual can opener — **YES**.
- **Does NOT transfer:** closed-loop filter/media/reagent burn-down; ECLSS ORU spares; multi-month total-loss rations sized to metabolism × repair time; seed/germplasm strategic depth.
- **Flag:** citing Ready.gov as proof of “12 months stockpile” = misuse.
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L42 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l42"></a>

###### 2.2 ISS / NASA ECLSS spare philosophy — PARTIAL analog

Real themes from NASA / supportability literature (not habitat universal counts):

| Theme | Jot | Strength |
|---|---|---|
| ORU remove-and-replace | Spares at replaceable-unit level; redundancy vs component spares trade mass | PARTIAL |
| Failure rate λ = 1/MTBF | Spares depth from endurance τ, λ, and risk target (e.g. Probability of Sufficiency / POS) | PARTIAL (method) |
| Flight MTBF often **worse** than preflight estimate | Underestimated λ → insufficient spares; update with ops data | STRONG caution |
| Uncertainty in λ drives extra mass | Bayesian / gamma–negative-binomial style treatments in literature; point MTBF alone naïve | PARTIAL |
| Loop closure vs maintenance mass | Regenerative ECLSS saves consumable mass but **increases** spares + crew time | PARTIAL |
| Beyond-LEO | No frequent resupply / abort → POS spares critical; data often still sparse | PARTIAL–STRONG need |

Example primaries (method inspiration — **do not copy ISS SKU counts into handbook**):

- Owens / supportability & POS breakeven plots including maintenance logistics mass (ISS ECLS architectures; endurance 10–1500 d class studies).
- NTRS 20190027319 — Jones 2019, “High Reliability Requires More than Providing Spares” — spares math assumes constant known failure rates, independent failures, and successful repair; abstract: “These assumptions are not usually justified.” *(Gloss corrected 2026-10-07; earlier wording misdescribed this paper.)*
- NTRS 20205001029 — “More Data Needed for Failure Rate Estimation…” — uncertainty remains after years of ISS ops.
- NTRS 20240005642 — Modeling Logistics and Supportability for Crewed Missions (ICES 2024) — reliability, duty cycle, commonality, level of repair.

**Handbook rule:** Steal **method structure** (λ, τ, repair time, POS/risk, consumable burn). Do **not** publish ISS spare tallies as ed.1 defaults.
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L64 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l64"></a>

###### 2.3 Bio2 / closed ecology — PARTIAL strain signal

- Multi-year stress, food ~80% self-sufficiency class, O₂ crisis — shows **buffers matter** and short kits fail (cross-link Bio2 O₂ gap-fill).
- Does **not** yield universal MTBF tables.

---
<!-- /src -->

<!-- src: phase3-gapfill-stockpile-mtbf.md L71 | applies: Prep 23 | skip: 0 -->
<a id="src-phase3-gapfill-stockpile-mtbf-l71"></a>

