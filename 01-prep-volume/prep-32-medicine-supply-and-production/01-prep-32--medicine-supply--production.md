# Prep 32 — Medicine supply & production

| Field | Value |
|---|---|
| Volume | [Volume I — Prep (before cut-off only)](../_index.md) |
| Chapter | Prep 32 |
| Readiness (latest audit, §12 2026-10-09) | **READY** — evidence items 101 (STRONG 19 / PARTIAL 68 / SPECULATIVE 14; spec 14%); key rules: outcome 12, tiebreak 1 |
| Matching chapter(s) | [Crisis 31](../../02-crisis-volume/crisis-31-medicine-stock-out.md) |

## Purpose

**Purpose.** Keep critical medicines available after stock runs low or loses potency.

## Sections

- 32.1 Substitute plan for every critical medicine **[T]**
- 32.2 Potency checks, not label dates **[T/S]**
- 32.3 Cold-chain loss (insulin and others) **[E/T]**
- 32.4 What can be made or grown on site **[S]**
  - + Makeability table replaces the tiebreak ranking (32.6, P0-31j) (P0-31)
- 32.5 Penicillin feasibility verdict (research §32.A) **[T/S]** (P0-31)
- 32.6 Makeable medicines vs WHO EML 24 (§32.B) **[T/S]** (P0-31)
- 32.7 Fluids: ORS, saline, sterile water, subcutaneous route (§32.C) **[E/T]** (P0-31)
- 32.8 Antiseptics: alcohol hand rub, honey (§32.D) **[T]** (P0-31). Crude distillation is not an [E] task.
- 32.9 Plant-derived medicines (decision level) (§32.E) **[T/S]** (P0-31)
- 32.10 Insulin and vaccines: why not makeable (§32.F) **[E/T/S]** (P0-31)
- 32.11 Quality control without a lab (§32.G) **[T]** (P0-31)
- 32.12 Culture bank and backups (§32.H) **[T]** (P0-31)
- 32.13 Build before sealing: medicine BUILD checklist (§32.I) **[T]** (P0-31)
- 32.14 Operate & fix when sealed → Crisis 31 §31.5 (monitoring, batch fault table) **[E/T]** (P0-31)

## Current defaults (Key rules)

*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*

- MUST write and train a substitute plan for every critical medicine before stock runs out (NX-22 cohort: shortage mortality +3.7 % absolute — STRONG) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* STRONG
- MUST spot-check potency on a schedule rather than trust label dates (LG-11; NR-01 — PARTIAL) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* PARTIAL
- MUST keep insulin cool; if refrigeration fails, use clay-pot evaporative cooling and expect weeks to months of use at ≤37 °C (98.6 °F) (NX-21 Cochrane — PARTIAL) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* PARTIAL
- SHOULD rank essential medicines by on-site makeability and focus production there (**MISSION TIEBREAK** — SPECULATIVE) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* MISSION TIEBREAK; SPECULATIVE
  - ↻ *revised 2026-10-09 ([P0-31j](../../04-decisions/register.md#p0-31j)):* ranking now made — makeability table against WHO EML 24 (§32.6, LM-06); tiebreak kept only for the order inside a row
- MAY install a small continuous-flow synthesis unit if feedstocks and a chemist exist (LG-13 demonstration — PARTIAL) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* PARTIAL
- **MUST** make stockpiled antibiotics the primary plan: home penicillin is MODERATE for crude or topical use and INFEASIBLE-to-HARD for injection (LM-01, LM-02, LM-03 — PARTIAL; **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md#src-lsfm-med-penicillin)).
  - ↳ *register:* [P0-31j](../../04-decisions/register.md#p0-31j) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- No homemade injectable on a crew card (LM-14, LM-15 — STRONG; LM-21). The old permission — inject if a sterility hold, a pyrogen step and a potency test pass — is deleted, not replaced with another make-path (**P0-31 2026-10-09**, [`research/life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md#src-lsfm-med-penicillin)).
  - ↳ *register:* [P0-31j](../../04-decisions/register.md#p0-31j) · *strength:* STRONG
- **MUST** rank production by the makeability table against WHO EML 24 and make only EASY / MODERATE rows; stockpile the rest (LM-06 — STRONG; LM-23, LM-24, LM-25) (**P0-31 2026-10-09**, [`research/life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md#src-lsfm-med-eml)).
  - ↳ *register:* [P0-31j](../../04-decisions/register.md#p0-31j) · *strength:* STRONG
- **MUST** stock pre-weighed ORS sachets. [E] oral rehydration is pre-weighed sachets only, for people who can drink (LM-07, LM-08, LM-09 — STRONG) (**P0-31 2026-10-09**, [`research/life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md#src-lsfm-med-fluids)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* STRONG
- **MUST** measure alcohol strength for every hand-rub batch (LM-11, LM-12 — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md#src-lsfm-med-antiseptic)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* PARTIAL
- **MUST** keep a batch record and use chemical or biological indicators in every sterilising load (LM-21, LM-30 — STRONG; LM-29) (**P0-31 2026-10-09**, [`research/life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md#src-lsfm-med-qc)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* STRONG
- **MUST** keep each critical culture in ≥3 storage methods × ≥2 locations and revive-test yearly (LM-31, LM-33 — PARTIAL; **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md#src-lsfm-med-cultures)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE
- **MUST** tell candidates honestly before sealing that insulin cannot be made inside, and stock it for the horizon (LM-27, NX-21 — PARTIAL; **MISSION TIEBREAK** — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-food-medicine-2026-10-09-medicine.md`](../../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md#src-lsfm-med-insulin-vax)).
  - ↳ *register:* [P0-31](../../04-decisions/register.md#p0-31) · *strength:* MISSION TIEBREAK; PARTIAL; SPECULATIVE

## Outline notes

*(New chapter 2026-10-09, P0-28; Crisis counterpart: Crisis 31.)*
**Analog strength:** PARTIAL (shortage-mortality cohort = STRONG; stability data mostly lab).
**Source families:** NX-21, NX-22; LG-11..13; NR-01.
**Diagrams planned:** Substitute table template; potency-check calendar.
**Research Appendix hooks:** Appendix §AT (NX-21, NX-22).
**Uncertainty:** On-site production of most essential medicines unproven (**SPECULATIVE**).

