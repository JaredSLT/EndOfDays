# Hazard register — one ranking method for the whole book

| Field | Value |
|---|---|
| **Status** | Jot notes · decision record · created 2026-10-09 (register [P0-32a](register.md#p0-32a)) |
| **Method label** | **MISSION TIEBREAK** — SPECULATIVE (scores are judgement anchored in cited evidence; no outcome study compares hazard-ranking schemes, TB-C1) |
| **Sources** | Track A [§2 hazard table](../06-project-log/research-log/emergencies-A-physical-2026-10-09.md) · Track B [§2 ranking](../06-project-log/research-log/emergencies-B-biomedical-2026-10-09.md) · Track C [§2 methods](../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md#src-ec-2-1) and [Part 2 §5](../06-project-log/research-log/emergencies-C-framework-human-2026-10-09-human-cases.md) |
| **Re-score** | Yearly, after any incident or near miss (Crisis 22 hotwash), after any major change (C-HA-1), and every 5 years for the age shift (Track B: cardiac arrest and stroke rise with age, Prep 34) |

# 1. Method (adopted: Track A L × C × T, scored 1–5)

- **Score = L × C × T**, each 1–5 (range 1–125).
  - **L** (likelihood over 10 years, 50–150 people): 5 = yearly or more · 4 = expected once in 10 years · 3 = plausible · 2 = unlikely · 1 = rare.
  - **C** (worst credible consequence): 5 = several deaths or loss of the habitat · 4 = one death or loss of a life-support system · 3 = serious injury or major outage · 2 = minor injury or short outage · 1 = nuisance.
  - **T** (time from first sign to harm): 5 = < 10 min · 4 = 10–60 min · 3 = 1–24 h · 2 = days · 1 = weeks or more.
- **Drill tiers** (Track A labels, tied in the register to the Crisis 22 cadence by [P0-32e](register.md#p0-32e)). These labels are structured judgement. Multiplying the ordinal scores does not set a drill MUST.
  - **Tier 1** = score ≥ 50 **or** T = 5 → first actions memorised by every [E]; equipment at point of use; each Tier 1 hazard drilled all-hands at least once a quarter inside the existing monthly drill rotation (Crisis 22 rule 1).
  - **Tier 2** = 25–49 → [T] team drill every 6 months; [E] know the alarm and muster.
  - **Tier 3** = < 25 → annual tabletop (existing Crisis 22 rule).
  - **Monitor** = T = 1 (chronic, invisible: radon, slow O₂ decline, slow benign leak, knowledge loss) → trend review weekly (C-CF-6), not drills.
  - Structural collapse keeps Track A's extra rule: anyone may clear a zone on visible distress (C30-D1).
- **Ties:** higher C first, then higher T (Track B tie rule: severity first).
- **What the score may and may not decide** (Track C C-HA-2: "MUST NOT rank hazards by multiplied ordinal scores (RPN)"; EC-02 and EC-03 — multiplying ordinal scales is mathematically flawed, PARTIAL):
  - Multiplying ordinal Likelihood × Consequence × Time-to-harm does **not** set a drill MUST. The product is **structured judgement**, not measured risk, and it is not a ranking of what to fix.
  - It **never** decides whether a hazard gets fixed or which barrier to buy. Every hazard with **C = 5**, and every single-point or shared-cause failure found by the hazard review (C-HA-4), gets a fault-tree / FMEA and bow-tie barrier review (Prep 28) whatever its score.

# 2. How Track B hazards were converted (exact rule)

Track B scored L × Severity × Speed × Reach, each 1–3, × 1.5 if the event can disable the medic team or life-support crews. Converted to the 1–5 scale as follows (MISSION TIEBREAK — SPECULATIVE; each step takes the cautious end, P0-29a):

| Track B input | → | Book scale | Why |
|---|---|---|---|
| Likelihood 3 (expected ≥ once in 10 y) / 2 (plausible) / 1 (rare, < 10 %) | → | L 4 / 3 / 2 | Same definitions; B's "rare (< 10 %)" sits at A's "unlikely" (cautious end) |
| Severity 3 (death or permanent disability likely) / 2 (serious, recoverable) / 1 (minor) | → | base C 4 / 3 / 2 | A's C4 = one death; C3 = serious injury; C2 = minor |
| **Reach 3** (whole habitat or a whole air / water loop) | → | **C + 1** (cap 5) | Many people affected at once turns "one death" into "several deaths" (A's C5) |
| Reach 2 or 1 (a group / one person) | → | no change | Already inside the base severity |
| **Can take out the medic or life-support crew** (B's × 1.5) | → | **C + 1** (cap 5) | Losing the responders turns a single casualty event into a habitat-wide one (B8; Rogozov EB2-54) |
| Speed 3 (minutes) / 2 (hours) / 1 (days+) | → | T 5 / 3 / 2 | "Minutes" read as < 10 min (cautious end); "hours" = 1–24 h |

- Both C uplifts can apply (airborne outbreak: base 3 + reach 1 + medic 1 = 5).
- **Same hazard in two tracks** (CO; chemical / cleaner-gas mixing): take the cautious (higher) end of each of L, C and T (P0-29a), and record both source scores.
- **Track C human hazards** (marked C*) were not scored by Track C; they were scored at integration with the same scale from the evidence in Track C Part 2 — MISSION TIEBREAK — SPECULATIVE.

# 3. Master register (53 hazards; rows 1–50 sorted by score, then C, then T)

Rows 51–53 were added 2026-10-29 ([P0-33](register.md#p0-33)) and appended so the existing numbers do not move. Their scores are **MISSION TIEBREAK — SPECULATIVE**.

| # | Hazard | L | C | T | Score | Drill tier | Track | Basis | Home chapter |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fire / smoke (any zone) | 5 | 5 | 5 | 125 | 1 | A | EA-13, EA-07, EA-01, EA-17 | Crisis 2; Prep 7 |
| 2 | CO / toxic gas in shared air (A "CO" 4/5/3 = 60 + B6 1/3/3/3 ×1.5 → 2/5/5 = 50) | 4 | 5 | 5 | 100 | 1 | A+B | EA-42, EA-41, EB2-62, EB2-67 | Crisis 2; Crisis 5 |
| 3 | Water contamination (B2) [B 3/2/3/3] | 4 | 4 | 5 | 80 | 1 | B | EB2-20, EB2-21 | Crisis 3; Crisis 6 |
| 4 | Foodborne outbreak (B3) [B 3/2/3/3] | 4 | 4 | 5 | 80 | 1 | B | EB2-24 | Crisis 6 |
| 5 | Severe bleeding (B5.3) [B 3/3/3/1] | 4 | 4 | 5 | 80 | 1 | B | EB2-34, EB2-55 | Crisis 5 |
| 6 | Battery runaway / off-gas (H2, CO, HF) | 3 | 5 | 5 | 75 | 1 | A | EA-43, LP-10 | Crisis 2; Prep 6 |
| 7 | H2S / waste gas in tanks, pits | 3 | 5 | 5 | 75 | 1 | A | EA-39 | Crisis 2; Crisis 3 |
| 8 | Airborne respiratory outbreak (B1) [B 3/2/2/3 ×1.5] | 4 | 5 | 3 | 60 | 1 | B | EB2-11, EB2-12, EB2-03 | Crisis 6 |
| 9 | Cardiac arrest / heart attack (B5.2) [B 2/3/3/1] | 3 | 4 | 5 | 60 | 1 | B | EB2-32 | Crisis 5 |
| 10 | Anaphylaxis (B5.6) [B 2/3/3/1] | 3 | 4 | 5 | 60 | 1 | B | EB2-44 | Crisis 5 |
| 11 | Airway / choking (B5.1) [B 2/3/3/1] | 3 | 4 | 5 | 60 | 1 | B | EB2-38 | Crisis 5 |
| 12 | Suicide (B7) [B 2/3/3/1] | 3 | 4 | 5 | 60 | 1 | B | EB2-75 | Crisis 10 |
| 13 | Violent incident in progress (C §5.2) | 3 | 4 | 5 | 60 | 1 | C* | EB-07, EC-65 | Crisis 8 |
| 14 | Chemical / cleaner-gas mixing or spill (A 4/2/4 = 32 + B6 minor 2/1/3/3 → 3/3/5 = 45) | 4 | 3 | 5 | 60 | 1 | A+B | EA-45, EA-46, EB2-67 | Crisis 2; Prep 35 |
| 15 | Burns (B5.4) [B 3/2/3/1] | 4 | 3 | 5 | 60 | 1 | B | EB2-40 | Crisis 5 |
| 16 | Rapid depressurisation (Case P only) | 2 | 5 | 5 | 50 | 1 | A | EA-30, EA-31, EA-06; a high-speed particle strike is one cause (EV-07, hazard 51) | Crisis 30 |
| 17 | Inert-gas / CO2 asphyxiation (purge, wrong gas, dry ice, agent) | 2 | 5 | 5 | 50 | 1 | A | EA-39, EA-03 | Crisis 2; Crisis 3 |
| 18 | Mass casualty event (B4) [B 1/3/3/3 ×1.5] | 2 | 5 | 5 | 50 | 1 | B | EB2-31 | Crisis 5 |
| 19 | Incident lead incapacitated / command point lost (C §5.4) | 3 | 4 | 4 | 48 | 2 | C* | EC-11 | Crisis 1 |
| 20 | Sepsis (B5.7) [B 3/3/2/1] | 4 | 4 | 3 | 48 | 2 | B | EB2-45 | Crisis 5 |
| 21 | Open fracture (B5.5) [B 2/2/3/1] | 3 | 3 | 5 | 45 | 1 | B | EB2-42 | Crisis 5 |
| 22 | Slow leak, outside air toxic (Case G) | 2 | 5 | 4 | 40 | 2 | A | EA-33 | Crisis 30 |
| 23 | Sabotage / insider action on life support (C §5.1) | 2 | 5 | 4 | 40 | 2 | C* | EC-42 | Crisis 9; Prep 16 |
| 24 | Mass panic (B7) [B 1/2/3/3] | 2 | 4 | 5 | 40 | 1 | B | EB2-74, EC-39 | Crisis 14 |
| 25 | Appendicitis (B5.9) [B 2/3/2/1] | 3 | 4 | 3 | 36 | 2 | B | EB2-52, EB2-91 | Crisis 5 |
| 26 | Stroke (B5.8) [B 2/3/2/1] | 3 | 4 | 3 | 36 | 2 | B | EB2-46 | Crisis 5 |
| 27 | Internal flood / burst line | 4 | 3 | 3 | 36 | 2 | A | EA-54 | Crisis 3; Crisis 29 |
| 28 | Loss of communications or records (C §5.7) | 4 | 3 | 3 | 36 | 2 | C* | EC-50, EC-51 | Crisis 26 |
| 29 | NH3 / refrigerant release | 2 | 4 | 4 | 32 | 2 | A | EA-06, EA-38, EA-04; suspected ingress: isolate, masks, test, then re-enter (EV-02, a false alarm). A docked craft’s external loop is a separate leak (EV-04); do not go out into it | Crisis 2 |
| 30 | Hostage / barricade (C §5.3) | 2 | 4 | 4 | 32 | 2 | C* | EC-44, EC-45 | Crisis 8 |
| 31 | CO2 build-up from scrubber failure | 4 | 4 | 2 | 32 | 2 | A | LA-24, EA-51 | Crisis 3 |
| 32 | Mould / allergen bloom (B9) [B 3/2/1/3] | 4 | 4 | 2 | 32 | 2 | B | EB2-76 | Crisis 3 |
| 33 | Pests in food stores (B10) [B 3/2/1/3] | 4 | 4 | 2 | 32 | 2 | B | EB2-80 | Crisis 7 |
| 34 | Methanol cluster (B6) [B 1/3/2/3] | 2 | 5 | 3 | 30 | 2 | B | EB2-64 | Crisis 5 |
| 35 | Loss of the medic (B8) [B 2/3/1/3 ×1.5] | 3 | 5 | 2 | 30 | 2 | B | EB2-54, EB2-57 | Crisis 5 |
| 36 | Total blackout | 5 | 3 | 2 | 30 | 2 | A | LA-24, EA-15, EA-54 | Crisis 29 |
| 37 | Acute psychosis / agitation (B7) [B 2/2/2/1] | 3 | 3 | 3 | 27 | 2 | B | EB2-72 | Crisis 10 |
| 38 | Suppression discharge into occupied space | 1 | 5 | 5 | 25 | 1 | A | EA-03, EA-04 | Crisis 2 |
| 39 | O2 enrichment (> 23 %; P0-31e alarm) | 2 | 4 | 3 | 24 | 3 | A | EA-01, LA-16, LA-18 | Crisis 3 |
| 40 | Overheat / cooling loss | 3 | 4 | 2 | 24 | 3 | A | EA-47, EA-49, EA-37; EV-05: from 13–16 °C mine air, mid-height air rose 7.7–12.6 °C and wet-test humidity approached 88–95 % over 96 h. Score unchanged (the rise is over days) | Crisis 3 |
| 41 | Factional breakdown / refusal of orders (C §5.6) | 3 | 4 | 2 | 24 | 3 | C* | EC-47, EC-48, EC-49 | Prep 24; Crisis 1 |
| 42 | Dental abscess (B5.10) [B 3/1/2/1] | 4 | 2 | 3 | 24 | 3 | B | EB2-55 | Crisis 5 |
| 43 | Closed fracture (B5.5) [B 3/1/2/1] | 4 | 2 | 3 | 24 | 3 | B | EB2-55 | Crisis 5 |
| 44 | Freeze / heating loss | 2 | 4 | 2 | 16 | 3 | A | EA-15, EA-52 | Crisis 3 |
| 45 | Outside contamination ingress (smoke, ash, fallout) | 2 | 4 | 2 | 16 | 3 | A | Crisis 2 §2.3; smoke reaches inside air (EV-11). Early-fallout external gamma is not answered by a mask: shelter and re-measure (EV-06). Score unchanged | Crisis 2 |
| 46 | Critical-knowledge loss after a death (C §5.8) | 4 | 4 | 1 | 16 | monitor | C* | EC-52 | Prep 3 |
| 47 | Structural collapse / distress | 1 | 5 | 3 | 15 | 3 + any-person evacuation rule | A | EA-62, EA-63 | Crisis 30 |

# 3. Master register (53 hazards; rows 1–50 sorted by score, then C, then T) (2)
| # | Hazard | L | C | T | Score | Drill tier | Track | Basis | Home chapter |
|---|---|---|---|---|---|---|---|---|---|
| 48 | Slow O2 decline | 3 | 4 | 1 | 12 | monitor | A | CE-07 | Crisis 3 |
| 49 | Radon (soil-contact habitats) | 3 | 4 | 1 | 12 | monitor | A | EA-59, EA-60 | Prep 4 |
| 50 | Slow leak, outside benign | 5 | 2 | 1 | 10 | monitor | A | EA-20, EA-22, LW-01 | Crisis 30 |
| 51 | High-speed particle strike on the shell or an external loop | 2 | 5 | 5 | 50 | 1 | A | EV-07 — PARTIAL (shuttle radiator, window, wing edge). L = 2 because not every habitat is in that regime. Score MISSION TIEBREAK — SPECULATIVE | Crisis 30; Prep 4 |
| 52 | Inundation from outside water (groundwater or old workings) | 2 | 5 | 3 | 30 | 2 | A | EV-12 — STRONG for one mine, PARTIAL transfer. Exit can close in hours; the nine trapped people lived. Score MISSION TIEBREAK — SPECULATIVE | Crisis 3; Prep 4 |
| 53 | Loss of the only way out (blocked hatch, shaft, or crush at one door) | 3 | 5 | 5 | 75 | 1 | A | EV-03 — STRONG (95 of 100; crush before 90 s). L = 3 is the cautious end of “plausible.” Score MISSION TIEBREAK — SPECULATIVE | Prep 4; Crisis 30 |

*Track: A = Track A score kept; B = Track B converted by §2; A+B = merged (cautious end of each component); C\* = scored at integration. Rows 51–53 scored at the 2026-10-29 envelope pass.*

# 4. Top 15 (jot)

1. Fire / smoke (any zone) — 125 (L5 C5 T5; Tier 1)
2. CO / toxic gas in shared air — 100 (L4 C5 T5; Tier 1)
3. Water contamination (B2) — 80 (L4 C4 T5; Tier 1)
4. Foodborne outbreak (B3) — 80 (L4 C4 T5; Tier 1)
5. Severe bleeding (B5.3) — 80 (L4 C4 T5; Tier 1)
6. Battery runaway / off-gas (H2, CO, HF) — 75 (L3 C5 T5; Tier 1)
7. H2S / waste gas in tanks, pits — 75 (L3 C5 T5; Tier 1)
8. Airborne respiratory outbreak (B1) — 60 (L4 C5 T3; Tier 1)
9. Cardiac arrest / heart attack (B5.2) — 60 (L3 C4 T5; Tier 1)
10. Anaphylaxis (B5.6) — 60 (L3 C4 T5; Tier 1)
11. Airway / choking (B5.1) — 60 (L3 C4 T5; Tier 1)
12. Suicide (B7) — 60 (L3 C4 T5; Tier 1)
13. Violent incident in progress (C §5.2) — 60 (L3 C4 T5; Tier 1)
14. Chemical / cleaner-gas mixing or spill — 60 (L4 C3 T5; Tier 1)
15. Burns (B5.4) — 60 (L4 C3 T5; Tier 1)

- Tier counts: Tier 1 = 23; Tier 2 = 18; Tier 3 = 8; monitor = 4. (2026-10-29: hazard 51 and hazard 53 added to Tier 1; hazard 52 added to Tier 2. Rows 1–50 unchanged.)
- Hazard 53 scores 75 and hazard 51 scores 50. They are not renumbered into the top 15, so the list below keeps the original numbers.
- The T = 5 clause puts every fast single-person medical emergency into Tier 1; the practical effect is that the universal card plus the bleeding / choking / CPR-AED skills (Prep 22, 90-day refreshers, [P0-32f](register.md#p0-32f)) are the Tier 1 drill content for those rows, not a separate drill each.

# 5. Change log

- 2026-10-09 — created (P0-32a). Prior state: two incompatible schemes (Track A 1–5 L × C × T; Track B 1–3 L × S × Speed × Reach × 1.5); no book-wide register.
