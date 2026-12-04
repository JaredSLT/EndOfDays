# Phase 4 — Corpus Consistency & Readiness Audit (jot notes)

*Moved verbatim 2026-10-09 (audit history incl. struck text). Readiness script for the new layout: [tools/readiness.py](../../tools/readiness.py).*


| Field | Value |
|---|---|
| **Date** | 2026-10-09 (EDT) |
| **Mode** | JOT / TABLE ONLY — no prose chapters; evidence only; zero invented citations; prior text struck through (`~~…~~`) with 2026-10-09 notes in each edited file |
| **Scope** | Locked outline · README · every `research/phase*.md` (phase0 frozen → supersession notes only) · appendix starter. Out of scope: four superseded historical outlines; `research/browser-pass/` raw results |
| **Authority** | Locked-outline register (§2) wins unless an ER row exists; ER rows win over the P0 row they revise |
| **Guards kept** | Remains-to-nutrient NON-default · faiths alphabetical, unranked · genetics MUST NOT list unchanged · hard topics = response/process only |

---

## 1. Conflict scan — values/wording that disagreed across files

| # | Default / rule | Disagreement found | Resolved to (source) | Stale copies fixed (2026-10-09, struck + dated) |
|---|---|---|---|---|
| C1 | Med / quarantine drill cadence | "MUST quarterly" (outline Crisis 22 rule 2; pop jot ×2; dayone; life-support; contact; medical; phase0 §20) vs P0-20a ER "MUST ≥2/yr incl. ≥1 full-scale or functional; quarterly = SHOULD". Outline Crisis 22 contradicted itself (rule 2 vs rule 6). Analog line "hospital quarterly fire + annual EP" misquoted 42 CFR 482.15 | **MUST ≥2 exercises/yr incl. ≥1 full-scale or functional; SHOULD quarterly** (P0-20a; 42 CFR 482.15 = DR-02 — STRONG) | Outline Crisis 22; `phase2-population-training-labor` (rules, stubs, analog, P0 map); `phase2-dayone-governance` (cadence lock + analog); `phase2-life-support`; `phase2-contact-quarantine-fission` P0 map; `phase2-medical-mh` Crisis drill; phase0 §20 supersession note |
| C2 | Cache barrier spec | "MIL-PRF-121 class waterproof caches" in register P0-4, outline Prep 21 / Crisis 25 / Vol III / cross-cutting #9, remainder ×6, tear sheet, BOM, dayone, pop, phase0 — but MIL-PRF-121 blocks **liquid** water only (media-radiation-caches §3) | **121 = liquid-water wrap; dry caches add MIL-PRF-131-class vapour barrier + MIL-D-3464 desiccant + humidity indicator; seal life unknown after ≈3 yr** (MR-12, MR-13, PM-03 STRONG spec; ageing file PARTIAL) — **ER added to P0-4** | Outline (P0-4 ER, Prep 21.3 + rule + sources, Crisis 25 sources, Vol III, cross-cutting #9); remainder ×6; tear sheet; BOM; dayone; pop; media-longevity §6; appendix PM-03 note; phase0 §4 supersession note |
| C2b | Cache binding | media-radiation-caches §5 = **MUST**; media-longevity + outline Prep 21 = **SHOULD** | **SHOULD** — caches fall outside outline §1.2 MUST definition (survival / safety / quarantine / force); spec fact stays STRONG | media-radiation-caches §5 row (MUST struck → SHOULD) |
| C3 | ISO 18911 microfilm storage | media-longevity: "values not read … PARTIAL until read" vs ageing file: values read via SI-14 preview | **Read:** polyester B&W max 21 °C, 20–50 % RH; extended-term → up to 500 yr (SI-14) | media-longevity evidence row |
| C4 | ≥1-yr consumable bridge binding | Outline Prep 7 + life-support jot = SHOULD vs register P0-11, Prep 23, Crisis 3, BOM, stockpile-mtbf = MUST | **MUST** (P0-11); the 1-yr figure stays PARTIAL engineering judgment (Uncertainty #3) | Outline Prep 7 rule; `phase2-life-support` rule |
| C5 | Detention review clock | security-force jot: "duration limits + review clock (charter fill-in)" and "detention durations = charter-local" vs P0-5a ER | **Floor: uninvolved review ≤48 h, re-review ≤15 days, no solitary >15 days; charter MAY only be stricter** (ES-03, ES-06 STRONG) | `phase2-security-force` ×2 (dated notes) |
| C6 | Solitary wording | ethics-scenarios: "MUST keep any solitary to ≤22 h/day…" reads as a permitted cap; Mandela Rule 44 uses 22 h as the **definition** of solitary | "use solitary (≥22 h/day without meaningful human contact) only as a last resort…, never >15 consecutive days" (ES-03) | `phase3-ethics-scenarios` §1.2 |
| C7 | MR-09 CDC page status | media-radiation-caches row still said "403 from box, figures via search summary only" beside the 2026-10-07 ER saying it was read | Read 2026-10-07 (ER in same row) | Stale clause struck |
| C8 | Water / ration floor | pop jot "exact calories/water = local measurement" with no pointer to Sphere floors already in P0-25a | Note only: P0-25a cites Sphere 15 L water + 2,100 kcal/person/day (reserve line, outsider aid); local measurement still sets the ration table — no new rule | `phase2-population-training-labor` dated note |
| C9 | Vol III section numbers | Outline: III.2 Worksheets / III.4 Genetics protocols / III.5 Bibliography / III.6 Research logs. Starter: III.2 Bibliography / III.4 Worksheets / III.5 Log pointer / III.6 Citation durability | **Outline numbering governs the drafted Vol III**; dated crosswalk added (no mass renumber). Outline III.4 Genetics protocols has no standalone starter section (content in III.3.6 + [`phase3-gapfill-genetics-policy.md`](../../research-log/phase3-gapfill-genetics-policy.md)) | Crosswalk in outline §6 + appendix III.0 |
| C10 | Day-one order (triage position) | Register P0-12, tear sheet, phase0 = hazard → people → LS → **triage** → quarantine → command; outline Crisis 0 rule 2 + dayone MUST line put triage **with** people (before LS) | **Register order** (P0-12): rule 2 = account for people; new rule 3a = begin triage after LS status; hazard-type shifts recorded per 0.3 | Outline Crisis 0 rules + P0-12 note; `phase2-dayone-governance` ×2; `phase2-medical-mh` tear-sheet step pointer |
| C11 | Competence revalidation | "annual revalidation" only (outline 22.4 subsection, pop jot ×4, dayone, skill matrices ×2, phase0) and pop jot "SHOULD revalidate annually" vs P0-10a ER 3 layers (MUST) | **3 layers: ≤3-month currency for perishable emergency skills · 12-month recurrent (MUST) · full re-gate ≤3–5 yr** (P0-10a; TD-01..TD-12) | Outline 22.4; pop jot ×4 (SHOULD → MUST); dayone; skill matrices ×2; phase0 supersession note |
| C12 | Apprenticeship start age | pop jot band "16–17 → supervised apprenticeship" vs outline Crisis 13.5, phase0 §21, security jot "apprenticeships 14–18" | **14–18 supervised** (outline Crisis 13.5 / P0-21). Exact C138 article for the 14 floor is not quoted in the appendix → PARTIAL | pop jot age-band line |

**Checked — consistent (no change):** population bands MVP 8–16 / Stable 50–150 / overshoot >≈25–40 % · gene-flow deadline ≈2 gen (≈50 y) · Stable horizons ≈3 gen (85 y) / ≈5 gen (135 y) · Quiet Hours 23:00–07:00, NC-50, sleep ≤30 dB(A), events >45 dB(A) · comfort 18–27 °C, RH 25–75 % · paper archive 10–18 °C / 30–50 % RH vs microfilm ≤21 °C / 20–50 % RH (different media, not a conflict) · O₂/CO₂: no universal limits; Bio2 21 → 14 % · radiation CDC vs SI-25/26 ranges cited side by side everywhere · field orders 7 d; Pattern A forced emergency 72 h; privacy-override sunset 7 d · PEP / pregnancy prevention ≤72 h, EC ≤120 h · new members trained ≤2 weeks, drill ≤24 h if >25 % new · ILO C138 floor, hazardous 18+, no minor force roles · quarantine durations = local SOP (only Apollo 21 d quoted as history) · flash 1 yr / LE-500 / CCI media lives.

**Flagged, not changed (needs a user decision or research):**
- **G3:** governance size thresholds leave 13–29 unassigned: Pattern C "MVP ≤≈12" (phase0, dayone) vs Pattern B "≥≈30", against the 8–16 MVP band. No source sets the switch point.

---

