# Crisis 16 — Circadian & quiet-hours enforcement when degraded

| Field | Value |
|---|---|
| Volume | [Volume II — Crisis (after cut-off only; standalone)](_index.md) |
| Chapter | Crisis 16 |
| Readiness (latest audit, §10 2026-10-09) | **READY TO DRAFT** — evidence items 7 (STRONG 2 / PARTIAL 5 / SPECULATIVE 0; spec 0%); key rules: uncited 4 |
| Matching chapter(s) | [Prep 11](../01-prep-volume/prep-11-thermal-humidity-noise-lighting-circadian-design.md) |

## Purpose

**Purpose.** Keep Earth 24 h and Quiet Hours alive when power/lighting degrade.

## Sections

- 16.1 Clock discipline under casualty **[E]**
- 16.2 Degraded lighting protocols **[T]**
- 16.3 Quiet Hours 23:00–07:00 enforcement **[E/T]**
- 16.4 Maintenance scheduling outside Quiet Hours **[T]**
- 16.5 Emergency override announcement standard **[E]**

## Current defaults (Key rules)

*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*

- MUST enforce an Earth 24 h calendar and clock (habitat local time).
  - ↳ *register:* none cited · *strength:* mission rule, ungraded
- MUST keep Quiet Hours 23:00–07:00, with loud-and-clear emergency exceptions only.
  - ↳ *register:* none cited · *strength:* mission rule, ungraded
- SHOULD schedule noisy maintenance outside Quiet Hours when possible.
  - ↳ *register:* none cited · *strength:* mission rule, ungraded
- SHOULD preserve dim, warm pre-sleep lighting (21:00–23:00) even on mid-tier power, and avoid bright light in sleep zones.
  - ↳ *register:* none cited · *strength:* mission rule, ungraded
- Enforcement is an emergency exception announced with hazard, start, expected end, and authority; it is not a punishment.
  - ↳ *register:* none cited · *strength:* mission rule, ungraded

## Outline notes

**Analog strength:** STRONG (USN 24 h watch; NPS Crew Endurance; submarine lighting studies).
**Source families:** USNI Sub Force lighting; NPS Crew Endurance Handbook; PMC11543615; WHO night noise.
**Diagrams planned:** Degraded lighting schedule; Quiet Hours door card; override PA script.
**Research Appendix hooks:** Lighting intervention evidence tables.
**Uncertainty:** Shared vs personalized lighting zones engineering tradeoff (**PARTIAL**).

## Research jot notes

*Consolidated verbatim from the phase files (struck text removed → [history](../06-project-log/struck-text-history.md)). Each block keeps a source marker (old file + line) used by the readiness script.*

### From [`phase2-remainder-jot-notes.md`](../06-project-log/research-log/phase2-remainder-jot-notes.md)

<!-- src: phase2-remainder-jot-notes.md L782 | applies: Crisis 16 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l782"></a>

#### Crisis 16 — Circadian & quiet-hours enforcement when degraded

**Purpose one-liner.** Keep Earth 24 h and Quiet Hours alive when power/lighting degrade.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L786 | applies: Crisis 16 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l786"></a>

###### POINTER — do not rewrite Phase 1 quiet-hours / lighting

**Authoritative setpoints, schedules, and degrade-tier lighting live in** [`phase1-quiet-hours-lighting-schedule.md`](../05-tools-templates/quiet-hours-lighting-schedule.md). Prep 11 LS pack already points there.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L790 | applies: Crisis 16 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l790"></a>

###### Bullet jot notes (Crisis enforcement framing only)

- **16.1 Clock discipline under casualty [E]** — Earth calendar + 24 h **MUST** continue even if lighting fails (mechanical clocks / logged watch).
- **16.2 Degraded lighting protocols [T]** — execute Phase 1 degrade tiers; preserve dim/warm pre-sleep on mid-tier power **SHOULD**.
- **16.3 Quiet Hours 23:00–07:00 [E/T]** — **MUST** keep with loud-and-clear emergency exceptions only.
- **16.4 Maintenance scheduling [T]** — noisy work outside Quiet Hours when possible.
- **16.5 Emergency override announcement standard [E]** — PA script: hazard · exception start · expected end · authority ID; log in Crisis 26.
- Watchbill circadian protection already in Crisis 1 jot — cross-link, don’t duplicate.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L799 | applies: Crisis 16 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l799"></a>

###### MUST / SHOULD / MAY stubs

- **MUST** enforce Earth 24 h calendar/clock.
- **MUST** keep Quiet Hours 23:00–07:00 with loud-and-clear emergency exceptions.
- **SHOULD** schedule noisy maintenance outside Quiet Hours when possible.
- **SHOULD** preserve dim/warm pre-sleep lighting even on mid-tier power.
- **MAY** use red/night-safe only in berths during Quiet Hours.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L807 | applies: Crisis 16 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l807"></a>

###### Analog strength + source families

- **STRONG** — USN 24 h watch; NPS Crew Endurance; submarine lighting studies; WHO night noise family.
- Shared vs personalized lighting zones = engineering tradeoff (**PARTIAL**).
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L812 | applies: Crisis 16 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l812"></a>

###### Diagram TODOs

- Phase 1 already plans degraded schedule / door card / override PA — version-stamp into Crisis 25.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L816 | applies: Crisis 16 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l816"></a>

###### Research Appendix hooks

- III.1 lighting intervention evidence tables.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L820 | applies: Crisis 16 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l820"></a>

###### Uncertainty / flags

- Shared vs personalized lighting zones (**PARTIAL**).
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L824 | applies: Crisis 16 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l824"></a>

###### Phase 1 / Phase 2 cross-links

- **Primary:** [`phase1-quiet-hours-lighting-schedule.md`](../05-tools-templates/quiet-hours-lighting-schedule.md)
- Prep 11 pointer: [`phase2-life-support-jot-notes.md`](../06-project-log/research-log/phase2-life-support-jot-notes.md)
- Crisis 1 watches: [`phase2-dayone-governance-jot-notes.md`](../06-project-log/research-log/phase2-dayone-governance-jot-notes.md)
- Power degrade: LS pack Prep 6

---
<!-- /src -->

## See also — research filed elsewhere that also applies here

- [phase2-contact-quarantine-fission-jot-notes.md L768: Crisis remainder candidates](../06-project-log/research-log/phase2-contact-quarantine-fission-jot-notes.md#src-phase2-contact-quarantine-fission-jot-notes-l768)
- [phase2-contact-quarantine-fission-jot-notes.md L785: Recommended next](../06-project-log/research-log/phase2-contact-quarantine-fission-jot-notes.md#src-phase2-contact-quarantine-fission-jot-notes-l785)
- [phase2-remainder-jot-notes.md L1: Phase 2 — Remainder Pack RESEARCH JOT NOTES (Queue #7)](../06-project-log/research-log/phase2-remainder-jot-notes.md#src-phase2-remainder-jot-notes-l1)
- [phase2-remainder-jot-notes.md L1152: Pack #7 completion checklist](../06-project-log/research-log/phase2-remainder-jot-notes.md#src-phase2-remainder-jot-notes-l1152)

## Open gaps and tiebreaks

- **Mission tiebreaks in current defaults:** 0 (listed in [tiebreaks](../04-decisions/tiebreaks.md#crisis-16))
- **Uncertainty:** Shared vs personalized lighting zones engineering tradeoff (**PARTIAL**).
- Open research items and blocked sources: [open gaps](../04-decisions/open-gaps.md) (rows naming Crisis 16 are listed there).

## Sources cited

*0 appendix IDs cited in this file (outline + jot notes), linked to their bibliography rows.*


## Related chapters

- **Matching chapter(s):** [Prep 11](../01-prep-volume/prep-11-thermal-humidity-noise-lighting-circadian-design.md)
- **Referenced in this chapter's outline text:** —
- **Tools / templates:** —
- **Volume index:** [Crisis volume](_index.md) · [Home](../Home.md)
