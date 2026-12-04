# Research jot notes (3)
### From [`phase3-gapfill-custody-training-rebuild.md`](../../06-project-log/research-log/phase3-gapfill-custody-training-rebuild.md)

<!-- src: phase3-gapfill-custody-training-rebuild.md L177 | applies: Prep 25; Crisis 20 | skip: 0 -->
<a id="src-phase3-gapfill-custody-training-rebuild-l177"></a>

##### 5. Worksheet: "serious danger" (rescue) and "substantial cost" (accommodation) [T/S] — *chapters (2026-10-09):* Prep 25, Crisis 20
<!-- /src -->

<!-- src: phase3-gapfill-custody-training-rebuild.md L179 | applies: Prep 25; Crisis 20 | skip: 0 -->
<a id="src-phase3-gapfill-custody-training-rebuild-l179"></a>

###### 5.1 What the sources give (tests, not numbers)

| Element | Source text | Source | Strength |
|---|---|---|---|
| Rescue limit | Assist "in so far as he can do so **without serious danger** to the ship, the crew or the passengers" | UNCLOS 98 (ES-13); 46 USC 2304 (ES-14) | **STRONG** |
| Place of safety | Provide a place of safety "within a reasonable time". The assisting ship is only a **temporary** place of safety, to be relieved "as soon as alternative arrangements can be made" (6.13–6.14). Ships should not face "undue delay, financial burden" (6.3). Help is given **regardless of nationality or status** | IMO MSC.167(78) Guidelines on the treatment of persons rescued at sea (CU-27) | **STRONG** |
| Accommodation (US) | Refusal needs "substantial increased costs in relation to the conduct of its particular business" | *Groff* (ES-24) | **STRONG** |
| Accommodation (Ontario) | Only **3 factors**: cost, outside funding, health and safety. Evidence must be "**objective, real, direct** and, in the case of cost, **quantifiable**". Cost must "alter the essential nature of the enterprise, or … substantially affect its viability". **Morale and inconvenience are not valid** factors in Ontario. Safety = the **significant risk remaining after mitigation** | OHRC policy §9 (CU-28) | **STRONG** (Ontario) |
| Accommodation (Canada, other) | *Central Alberta Dairy Pool* (1990) allowed further factors (e.g., morale, collective agreement) under Alberta law; *Meiorin* (1999) para 63: the factors are "not entrenched, except … by statute" | via OHRC (CU-28); SCC docket 26274 (CU-29: appeal allowed, reinstatement restored); decision text not extracted (CU-30, CU-31) | see ER rows below |
| *Dairy Pool* [1990] 2 SCR 489 (**ER 2026-10-07, primary read**) | Wilson J. lists factors "that may be relevant": "financial cost, disruption of a collective agreement, **problems of morale of other employees**, interchangeability of work force and facilities"; size of operation matters; "Where safety is at issue both the magnitude of the risk and the identity of those who bear it are relevant considerations"; list "not intended to be exhaustive". → **Morale of others IS a listed Canadian (SCC) factor** | CU-31 (corrected locator item/641; READ browser 2026-10-07) | **STRONG** |
| *Meiorin* [1999] 3 SCR 3, para 54 (**ER 2026-10-07, primary read**) | Three-step test: standard (1) "rationally connected to the performance of the job"; (2) adopted "in an honest and good faith belief" it was necessary; (3) "reasonably necessary" — i.e., "it is impossible to accommodate individual employees sharing the characteristics of the claimant **without imposing undue hardship**" (repeated para 72) | CU-30 (READ browser 2026-10-07) | **STRONG** |
| *Groff v DeJoy* (US 2023), syllabus (**ER 2026-10-07, text re-read**) | "Impacts on coworkers are relevant only to the extent those impacts go on to affect the conduct of the business"; "a hardship that is attributable to employee **animosity** to a particular religion … cannot be considered 'undue.' Bias or hostility to a religious practice or accommodation cannot supply a defense" | ES-24 | **STRONG** (US) |
| Life-support reserve | ISS plans a "**skip cycle**": it carries ~**4–6 months** of critical consumables so it survives a missed resupply. Real losses: Progress 59P (2,400 kg), SpaceX CRS-7 (1,900 kg) | NASA NTRS 20170009401 (CU-32) | **STRONG** (ISS practice) |
| Floors | Sphere minimums, e.g., 15 L (≈4 US gal) water and 2,100 kcal per person per day | ES-17 (P0-25a) | **STRONG** |
<!-- /src -->

<!-- src: phase3-gapfill-custody-training-rebuild.md L194 | applies: Prep 25; Crisis 20 | skip: 0 -->
<a id="src-phase3-gapfill-custody-training-rebuild-l194"></a>

###### 5.2 Default

- **[T/S] MUST** decide "serious danger" and "substantial cost" with the worksheet below, **in writing**, using **measured** habitat values (OHRC "objective, quantifiable" standard; **STRONG** norm / **PARTIAL** transfer).
- **ER 2026-10-07 (evidence-based revision):**
  - **[T] MUST NOT** count members' **hostility, bias or dislike** of the person, faith or accommodation as a cost (*Groff*: animosity "cannot be considered 'undue'"; **STRONG** US; consistent with Ontario's 3-factor list, CU-28).
  - **Other morale effects are jurisdiction-split, not settled:** Canada's SCC lists "problems of morale of other employees" as a relevant factor (*Dairy Pool*, CU-31; **STRONG**); Ontario's Code allows only cost, outside funding, health and safety, so morale is not valid there (CU-28; **STRONG** Ontario); US counts co-worker impacts only where they affect the conduct of the business (*Groff*). → **[T] MUST** state in the charter, **in advance**, whether non-hostile morale/disruption effects count. If they count, they **MUST** be shown with objective, measured evidence of effect on habitat operation (OHRC evidence standard; *Groff* "affect the conduct of the business"), never on anticipated dislike. **PARTIAL** (method; jurisdictions differ).
- **[T] MUST** treat a rescued outsider as owed a place of safety. The habitat is only a **temporary** place of safety while onward transfer is sought (MSC.167 6.13–6.14). **STRONG** norm / **PARTIAL** transfer.
<!-- /src -->

<!-- src: phase3-gapfill-custody-training-rebuild.md L203 | applies: Prep 25; Crisis 20 | skip: 0 -->
<a id="src-phase3-gapfill-custody-training-rebuild-l203"></a>

###### 5.3 Worksheet (method; every number is the habitat's own measurement)

| Step | Do | Evidence basis |
|---|---|---|
| 1 | For each **critical consumable** (O₂, water, food kcal, power, critical spares, medicines), record stock **S** and net daily use **U**. Reserve days **R = S ÷ U** | NASA consumables practice (CU-32) |
| 2 | Set the **floor F** in days. F = time to recover from the **largest credible single loss** (failed harvest, failed recycler, lost stores), taken from the habitat's own records/drills. The ISS analog is the 4–6-month skip cycle. **Do not copy 4–6 months**; it assumes resupply | CU-32 (method), **PARTIAL** |
| 3 | Price the request: ΔU (extra daily use) × duration, plus one-off stock use. E.g., rescue of *n* people = *n* × per-person use (at Sphere floors at minimum) × expected days until onward transfer | ES-17, CU-27 |
| 4 | Apply **mitigations** first: rationing that still meets Sphere floors, deferring non-critical uses, aid in place instead of admission, partial accommodation. Recompute | OHRC "after mitigation" (CU-28); P0-25a aid-in-place |
| 5 | **Serious danger (rescue):** after mitigation, does the request push **R below F** for any critical consumable, or break quarantine integrity or the P0-1 capacity band? Yes → serious danger shown; **refuse admission but aid in place** as far as R ≥ F allows. No → MUST rescue | UNCLOS 98; P0-1; P0-25a |
| 6 | **Substantial cost (accommodation):** after mitigation, does the cost push R below F, breach a MUST floor (Sphere/ration floor), or change an essential life-support function ("alter the essential nature … or substantially affect viability")? Yes → substantial; refuse **that** form and offer the next-best alternative. No → MUST accommodate | Groff; OHRC (CU-28); *ER 2026-10-07:* hostility/animus never counts (Groff); non-hostile morale only if the charter says so in advance and it is measured (Dairy Pool vs Ontario split) |
| 7 | **Safety risk** (either case): name the specific risk remaining after mitigation, with its likelihood and severity from habitat data | OHRC safety factor (CU-28) |
| 8 | Record inputs, calculation and decision; an uninvolved reviewer checks it; re-run when R changes | P0-5a review pattern; GC35 |

- **Strength of the worksheet:** **PARTIAL**. Each step comes from a source, but no source joins them for a sealed habitat.
- **Not settled:** the value of F. It is habitat-specific. No published number fits a closed, unresupplied system.

---
<!-- /src -->

