# Research log — Emergencies track C · Part 2: human / organizational emergencies · case studies · recovery

| Field | Value |
|---|---|
| **Date** | 2026-10-09 (America/Toronto) |
| **Part of** | [Part 1](../emergencies-C-framework-human-2026-10-09.md) (key, framework, cascades, card) · [Part 3](../emergencies-C-framework-human-2026-10-09-sources.md) (roll-up, placement, bibliography, gaps, quote check) |
| **Scope rule** | Hard topics at **process level only**: who decides, who is told, how people are kept safe, how the habitat recovers. No weapons use, tactics, entry methods or interrogation. Use of force, detention and justice stay in Crisis 8/9 and Prep 16/24. |
| **Reading key** | Part 1 §0 (MUST/SHOULD/MAY · STRONG/PARTIAL/SPECULATIVE · [E]/[T]/[S] · MISSION TIEBREAK) |

Per-item frame: **What happens → Immediate [E]/[T]/[S] → Contain + people safety → Fix + recover → Prevent + drill → Case evidence → Defaults.**

---

## 5. Human and organizational emergencies

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L19 | applies: Crisis 9; Prep 16 | skip: 0 -->
<a id="src-ec-5-1"></a>

##### 5.1 Sabotage and insider threat
**What happens.**
- US Secret Service / CERT Insider Threat Study, 49 sabotage cases (EC-42):
  - "In 92% of the cases a specific event or a series of events triggered the insiders' actions" — mostly work-related (termination, dispute, demotion or transfer). (EC-42)
  - "Eighty-five percent of the insiders held a grievance prior to the incident". (EC-42)
  - "Eighty-four percent of the incidents were motivated at least in part by a desire to seek revenge". (EC-42)
  - "Eighty percent of the insiders came to the attention of someone for behavior of concern or behavior that was inappropriate prior to the incidents". (EC-42)
  - "In 37% of the cases the insider's planning activity was noticeable". (EC-42)
  - Access after leaving: "had been terminated or had resigned but their access was not disabled 27%". (EC-42)
  - Single custodian: an administrator "centralized the software… on a single server and then intimidated a coworker into giving him the only backup tapes"; another "made sure that he possessed the only copy of the source code". (EC-42)
  - Study conclusion: "Backup and recovery procedures must be followed and periodically tested". (EC-42)
- Label: **PARTIAL** (IT sabotage in US organisations, 49 cases; mechanism transfers to any role holding critical controls).

**Immediate actions.**
- [E] Report anything that looks deliberate to the incident lead; do not confront.
- [T] Treat the failure first as a technical emergency (Part 1 card): protect breath, isolate, switch to backup.
- [T] Lead restricts access to the affected system to a named pair; preserve logs and physical evidence (Crisis 26).
- [S] Process-level review of who had access; Crisis 9 fair-process rules apply to any suspect (no punishment before review).

**Contain + people safety.** Assume a second action is possible until access is reviewed (MISSION TIEBREAK); two-person presence at critical controls during the event; keep the suspected person safe and supervised under Crisis 9 rules, not isolated without review.

**Fix + recover.** Restore from tested backups held by more than one custodian; re-verify every barrier the person could touch; after-action review that looks at grievance handling, not only security.

**Prevent + drill.**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-1 | **MUST** run a fair, prompt grievance channel with a written response time, because insider attacks follow work-related grievances and triggering events | EC-42 (92% triggered; 85% grievance; 84% revenge) | PARTIAL |
| C-HO-2 | **MUST** treat reported concerning behaviour as a welfare matter first (offer support, review workload/role) with a confidential route to the welfare lead | EC-42 (80% noticed beforehand) | PARTIAL |
| C-HO-3 | **MUST** change access (codes, keys, accounts, tool-store rights) the same day a person's role ends or changes | EC-42 (27% kept access after leaving) | PARTIAL |
| C-HO-4 | **MUST NOT** let any one person be the only holder of a backup, a master code, a source file or the only know-how for a life-support control; ≥2 custodians in different households | EC-42; Fogbank (§5.8, EC-52) | PARTIAL |
| C-HO-5 | **MUST** test restore-from-backup on a schedule (records, control software, seed bank, spare-parts list) | EC-42 | PARTIAL |
| C-HO-6 | **SHOULD** require two people for actions that can disable a life-support loop (shutting a main valve, changing setpoints beyond limits, venting) except when one person must act alone to save life | EC-42; SUBSAFE discipline EC-10 | MISSION TIEBREAK |
| C-HO-7 | **SHOULD** make health self-reporting for safety-critical roles non-punitive with income/role protection and peer support | EC-43 | PARTIAL |

**Case: Germanwings 9525 (BEA, EC-43).**
- Contributing factors listed by BEA:
  - "the co-pilot's probable fear of losing his right to fly as a professional pilot if he had reported his decrease in medical fitness"; (EC-43)
  - the "lack of specific insurance covering the risks of loss of income"; (EC-43)
  - "the lack of clear guidelines… on when a threat to public safety outweighs the requirements of medical confidentiality". (EC-43)
- BEA describes peer-support programmes offering "peer support and advice in a 'safe zone'… in a non-punitive fashion". (EC-43)
- → For a sealed habitat: protect the income/role of anyone who reports their own unfitness; write the confidentiality-vs-safety threshold **before** it is needed (link Prep 16, Crisis 9). PARTIAL.
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L65 | applies: Crisis 8 | skip: 0 -->
<a id="src-ec-5-2"></a>

##### 5.2 Violent incident in progress (process only; link Crisis 8 and 9)
**What happens.** Short, chaotic minutes; the main risks are injury, bleeding, people trapped with the threat, and an over-reaction afterwards.
- No habitat or closed-community outcome study was found. Hostage/barricade data (§5.3) and de-escalation evidence (EB-07, existing) are the closest analogs → most of this section = MISSION TIEBREAK.
- Bleeding control: civilian tourniquet use "has occurred without a large amount or high quality of data" (EC-65) — PARTIAL; skills already in Crisis 5 / Prep 22.

**Process (jot).**
- [E] Move away from the threat, warn others (universal card steps 1–2), close doors behind you, gather at a refuge away from the threat, be counted.
- [E] Do not crowd the scene; care for the injured once safe.
- [T] Incident lead names: who handles the person (Crisis 8 trained team only), who runs first aid, who keeps the log, who speaks to the community.
- [T] Life-support watch continues (somebody must still watch air/power — distractions cause the second emergency).
- [S] Use of force, restraint and detention: **Crisis 8 / 9 rules only** (central locked store NR-10; review within 24 h / 72 h; 14-day cap).
- After: evidence preserved (Crisis 26), fair hearing (Crisis 9; procedural justice GO-18..20), support for everyone (§7), threat review by welfare + safety, not by one person.

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-8 | **MUST** keep one person on life-support watch throughout any violent incident | Part 1 §3.8 (cascades); EC-11 (command lost) | MISSION TIEBREAK |
| C-HO-9 | **MUST** give everyone [E] the same first moves as any emergency (warn, move away, close doors, be counted) — no separate violence script for [E] | Part 1 §4; EC-29 (fewer memory items under stress) | MISSION TIEBREAK |
| C-HO-10 | **MUST** route every violent incident to a recorded after-action and a Crisis 9 fair process | EB-07, GO-18..20 (existing); EC-42 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L88 | applies: Crisis 8; Crisis 9 | skip: 0 -->
<a id="src-ec-5-3"></a>

