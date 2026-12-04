# 2. Hazard-priority table (MISSION TIEBREAK on scores; SPECULATIVE)

**Rule.** Score = **L × C × T**, each scored 1–5.
- **L** (likelihood over 10 years, 50–150 people): 5 = yearly or more · 4 = expected once in 10 years · 3 = plausible · 2 = unlikely · 1 = rare.
- **C** (worst credible consequence): 5 = several deaths or loss of the habitat · 4 = one death or loss of a life-support system · 3 = serious injury or major outage · 2 = minor injury or short outage · 1 = nuisance.
- **T** (time from first sign to harm): 5 = < 10 min · 4 = 10–60 min · 3 = 1–24 h · 2 = days · 1 = weeks+.
- **Tier 1** (score ≥ 50 **or** T = 5): first actions memorised by every [E]; equipment at point of use; all-hands drill quarterly.
- **Tier 2** (25–49): [T] team drill every 6 months; [E] know the alarm and muster.
- **Tier 3** (< 25): annual tabletop.
- Chronic, invisible hazards (radon, slow O2 decline, slow leak) are handled by **monitoring and trend review**, not drills.
- Re-score yearly and after any incident (Crisis 22). Track B uses a different 1–3 scale (L × S × Speed × Reach); the parent should pick one method for the book.

| Hazard | L | C | T | Score | Tier | Basis | File |
|---|---|---|---|---|---|---|---|
| Fire / smoke (any zone) | 5 | 5 | 5 | 125 | 1 | EA-13, EA-07, EA-01, EA-17 | fire |
| Battery runaway / off-gas (H2, CO, HF) | 3 | 5 | 5 | 75 | 1 | EA-43, LP-10 | fire, toxic |
| H2S / waste gas in tanks, pits | 3 | 5 | 5 | 75 | 1 | EA-39 (confined space), Crisis 3 waste tree | toxic |
| CO (combustion, smoulder) | 4 | 5 | 3 | 60 | 1 | EA-42, EA-41 | toxic |
| Rapid depressurisation (Case P only) | 2 | 5 | 5 | 50 | 1 | EA-30, EA-31, EA-06 | breach |
| Inert-gas / CO2 asphyxiation (purge, wrong gas, dry ice, agent) | 2 | 5 | 5 | 50 | 1 | EA-39, EA-03 | toxic |
| Slow leak, outside air toxic (Case G) | 2 | 5 | 4 | 40 | 2 | EA-33, arithmetic | breach |
| Internal flood / burst line | 4 | 3 | 3 | 36 | 2 | EA-54, arithmetic | water |
| NH3 / refrigerant release | 2 | 4 | 4 | 32 | 2 | EA-06, EA-38, EA-04 | toxic |
| Chemical mixing / spill | 4 | 2 | 4 | 32 | 2 | EA-45, EA-46 | toxic |
| CO2 build-up from scrubber failure | 4 | 4 | 2 | 32 | 2 | LA-24, arithmetic, EA-51 | toxic |
| Total blackout | 5 | 3 | 2 | 30 | 2 | LA-24, EA-15, EA-54 | water-thermal-power |
| Suppression discharge into occupied space | 1 | 5 | 5 | 25 | 1 (T = 5) | EA-03, EA-04 | fire |
| Overheat / cooling loss | 3 | 4 | 2 | 24 | 3 | EA-47, EA-49, EA-37 | water-thermal-power |
| O2 enrichment (> 23.5%) | 2 | 4 | 3 | 24 | 3 | EA-01, LA-16/18 | toxic |
| Freeze / heating loss | 2 | 4 | 2 | 16 | 3 | EA-15, EA-52 | water-thermal-power |
| Outside contamination ingress (smoke, ash, fallout) | 2 | 4 | 2 | 16 | 3 | Crisis 2 §2.3 (existing) | breach, toxic |
| Structural collapse / distress | 1 | 5 | 3 | 15 | 3 + any-person evacuation rule | EA-62, EA-63 | breach |
| Slow O2 decline | 3 | 4 | 1 | 12 | monitor | CE-07 | toxic |
| Radon (soil-contact habitats) | 3 | 4 | 1 | 12 | monitor | EA-59, EA-60, arithmetic | toxic |
| Slow leak, outside benign (Case P small hole / Case G) | 5 | 2 | 1 | 10 | monitor | EA-20, EA-22, LW-01 | breach |

- Reading: fire tops the list on every axis; the three gas hazards that need no flame (battery gas, waste gas, CO) come next; fast depressurisation is tier 1 only where a pressure difference exists. This agrees with Track C's "breath tier ordered by reserve time" — SPECULATIVE (scoring) / PARTIAL (inputs).

## 3. Cross-cutting doctrine (applies to every card in this track)

- **Warn → Gather → Count → Work** (EA-06) — STRONG. Shout the hazard and place; muster on the safe side of a closed door; head-count (Crisis 4); then the [T] response.
- **Compute the clock before you fight** (TRes for leaks; CO2 hours for scrubber loss; flashover minutes for fire) — STRONG (EA-06 + physics).
- **Isolate first** (doors, valves, power, fans) — STRONG (EA-06 fire, toxic, leak responses all start with isolation).
- **Never close a door between people and their refuge; refuges equipped and tested** (EA-06) — STRONG.
- **No unprotected rescue** (EA-39, LX-08) — STRONG.
- **Measure before you unmask or re-enter** (EA-35, EA-06) — STRONG.
- **The response causes the next casualty**: isolating Spektr cut power (EA-29); isolating an NH3 loop halved cooling (EA-37); de-energising at Vostok left a man in the dark (EA-15); protective trips cut fuel at NYU (EA-54) → every card lists what its isolation step will break — PARTIAL.
- **Never normalise an anomaly** (EVA 23, EA-55; Sampoong, EA-62; Miami "Complacency had set in", EA-14) — PARTIAL.
- **Memorise first actions; drill again and again** (EA-06; EA-37 "the importance of training for emergencies over and over again") — STRONG.

## 4. Proposed placement

| Item (anchor) | Target chapter / section | Action |
|---|---|---|
| `src-ea-breach-what` | Crisis 30 §30.A (new) | Add; replaces SPECULATIVE time-to-hazard lines |
| `src-ea-breach-actions` | Crisis 30 §30.1 | Add action cards + C30-A1..A10; C30-1 (move out and close) now evidenced by EA-06 |
| `src-ea-breach-contain` | Crisis 30 §30.B (new); Crisis 4 cross-ref | Add refuge checklist + C30-B1..B4 |
| `src-ea-breach-fix` | Crisis 30 §30.2–30.4 | Add; C30-2 (find and patch), C30-3 (log leak rate), C30-4 (inspect siblings) now evidenced (EA-20/22/23/26/27, LG-09) |
| `src-ea-breach-structure` | Crisis 30 §30.D (new); Prep 4; Prep 33 | Add |
| `src-ea-breach-prep` | Prep 7 §7.G (defaults 2–3 now evidenced); Prep 4; Prep 33; Crisis 22 (drills) | Add |
| `src-ea-fire-what` | Crisis 2 §2.F1 (new) | Add |
| `src-ea-fire-actions` | Crisis 2 §2.F2 (new); Crisis 25 tear-out card | Add |
| `src-ea-fire-agents` | Crisis 2 §2.F3; Prep 7 §7.F | Add; links existing "dissimilar suppression" |
| `src-ea-fire-detect` | Prep 7 §7.F; Prep 4; Prep 6 (battery/generator rooms) | Add |
| `src-ea-fire-cleanup` | Crisis 2 §2.F4; Crisis 3 | Add |
| `src-ea-fire-cases` | Crisis 2 case box; Crisis 22 | Add |
| `src-ea-toxic-generic` | Crisis 2 §2.T1 (new); Crisis 25 card | Add |
| `src-ea-toxic-nh3` | Crisis 2 §2.T2; Prep 7 / Prep 11 (cooling loops) | Add |
| `src-ea-toxic-gases` | Crisis 2 §2.T3; Prep 6 (battery rooms); Prep 7 (sensors) | Add |
| `src-ea-toxic-chem` | Crisis 2 §2.T4; Crisis 5 (decon); Prep 35 (cleaning chemicals) | Add |
| `src-ea-atmos-timing` | Crisis 3 §3.A (new, beside CO2/O2 trees); Prep 7 | Add |
| `src-ea-radon` | Prep 4 (site/structure); Crisis 3 §3.R; Prep 7 sensors | Add |
| `src-ea-toxic-cases` | Crisis 2 case box; Crisis 22 | Add |
| `src-ea-flood` | Crisis 3 §3.W (new); Crisis 29; Prep 8; Prep 4; Prep 11 | Add |
| `src-ea-heat` | Crisis 3 §3.H; Crisis 5 (heat stroke); Crisis 12 (welfare checks); Prep 11 | Add |
| `src-ea-cold` | Crisis 3 §3.C; Crisis 5; Prep 11 | Add |
| `src-ea-blackout` | Crisis 29 §29.X (new); Crisis 3; Prep 6 | Add |
| `src-ea-wtp-cases` | Crisis 22; case boxes | Add |
| Hazard-priority table (§2) | Prep 2 (threat classes) + Crisis 22 (drill cadence) | Add; reconcile with Track B/C scales |
| Cross-cutting doctrine (§3) | Crisis 0 margin / Crisis 25 universal card (merge with Track C §4) | Merge |
| Tiebreaks (C30-B2, C30-C5/C6, C30-D4, C2-F10, C2-T15, C3-A1, C3-A3, C3-H1, C3-C2, C29-X2, P4-R3, drill frequencies) | `04-decisions/tiebreaks.md` | Parent to log |

