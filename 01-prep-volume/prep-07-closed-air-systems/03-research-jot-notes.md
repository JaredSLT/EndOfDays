# Research jot notes

*Consolidated verbatim from the phase files (struck text removed → [history](../../06-project-log/struck-text-history.md)). Each block keeps a source marker (old file + line) used by the readiness script.*

### From [`phase2-life-support-jot-notes.md`](../../06-project-log/research-log/phase2-life-support-jot-notes.md)

<!-- src: phase2-life-support-jot-notes.md L89 | applies: Prep 7 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l89"></a>

#### Prep 7 — Closed air systems

**Purpose one-liner.** Design/certify closed air loops with buffers, monitoring, and dissimilar backup; external intake = extreme caution.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L93 | applies: Prep 7 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l93"></a>

###### Bullet jot notes

- **Closed-air doctrine (L16):** Default closed loops. External intake = extreme caution + quarantine posture (link Prep 25 / Crisis 6 / 19).
- **Monitor stack:** O₂; CO₂; differential pressure; trace contaminants; handheld multi-gas (calibrated) as dissimilar readout — do not depend on one powered display.
- **Control stack:** Scrubbing (CO₂ removal string A + dissimilar string B); O₂ supply/generation; filtration (particle + trace); fans/ducts/dampers; seal integrity interface (Prep 4).
- **Buffer sizing:** Size to measured cabin volume × leak rate × crew metabolism × headcount — **not** civic go-bag math. Bio2 O₂ crash = cautionary case (biology not silent guarantee).
- **Single-failure tolerance:** Loss of one scrubber chemistry / one fan string / one sensor display must not make atmosphere unbreathable within repair time.
- **Abort criteria stubs (principle-based, not class-labeled):** rising CO₂ beyond local SOP; falling O₂; toxic alarm; smoke; uncontrolled pressure loss → Mission Command (Pattern A) + Crisis 2 cards.
- **Fire / toxic interface:** Dissimilar fire-suppression path; isolation dampers; PPE (SCBA/escape hoods as trained); do not vent externally as default “fix.”
- **Plant photosynthesis:** **MAY** as supplement only — **MUST NOT** treat as sole O₂ plan (**PARTIAL**; Bio2).
- **Consumable bridge:** ≥1-year filters/reagents/media where applicable (C12); E90 for total-loss repair window — see BOM air list.
- **Competence:** [E] read board / report alarms; [T] swap pre-filter / isolate damper; [S] recharge scrubber / calibrate / abort-atmosphere authority; external intake = [S] + CMD + quarantine.
- **Cross-link:** BOM §1 AIR; day-one step 1+3; skill matrix AIR primary/secondary/trainee.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L107 | applies: Prep 7 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l107"></a>

###### MUST / SHOULD / MAY stubs

- **MUST** default to closed air; external intake = extreme caution + quarantine posture.
- **MUST** achieve single-failure tolerance for breathable atmosphere.
- **MUST** keep ≥2 CO₂ control methods that do not share one failure mode (chemistry, power, or duct).
- **MUST** include monitoring that survives single powered-display failure (analog/handheld).
- **MUST** maintain ≥1-year consumable bridge for filters/reagents/media *(binding aligned to P0-11 / Prep 23 / BOM 2026-10-09, phase4 audit C4; 1-yr figure PARTIAL — Uncertainty #3)*.
- **SHOULD** keep O₂ source independent of primary power string.
- **MAY** use approved scrubber chemistry technique menus.
- **MAY** count plants as O₂ **supplement** only with measured buffers.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L118 | applies: Prep 7 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l118"></a>

###### Analog strength + durable sources

- **STRONG** ECLSS practice; **PARTIAL** multi-generation closed ecology (Bio2 O₂ crash caution).
- Sources: **NASA-STD-3001**; ISS ECLSS (NTRS integration papers); Biosphere 2 / Nelson et al.; ESA **MELiSSA**.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L123 | applies: Prep 7 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l123"></a>

###### Diagram TODOs

- [ ] Closed-air loop schematic (monitor → scrub → O₂ → filter → fans; dual string).
- [ ] Abort criteria poster (principle thresholds as local-SOP blanks — no fake universal ppm gospel without annex).
- [ ] Monitoring board layout (ops commons).
- [ ] Fire–atmosphere interface swimlane.
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L130 | applies: Prep 7 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l130"></a>

###### Research Appendix hooks

- Gas-balance worksheets (volume × metabolism × leak).
- Bio2 O₂ case study (cautionary).
- MELiSSA loop lessons (PARTIAL ecology scale).
- Trace-contaminant species sheets (expand later — do not invent species lists here).
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L137 | applies: Prep 7 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l137"></a>

###### Uncertainty / flags

- Buffer failures can be unpredictable — **PARTIAL** (Uncertainty #1; Bio2).
- Exact abort numeric thresholds = local SOP blanks — do not publish universal magic numbers without measurement — **PARTIAL**.
- Multi-decade closed ecology at Stable band — **no full analog** (Uncertainty #1).
<!-- /src -->

<!-- src: phase2-life-support-jot-notes.md L143 | applies: Prep 7 | skip: 0 -->
<a id="src-phase2-life-support-jot-notes-l143"></a>

###### Phase 1 cross-links

- [`phase1-bom-starters.md`](../../05-tools-templates/bom-starters.md) §1 AIR.
- [`phase1-day-one-tear-sheet.md`](../../05-tools-templates/day-one-tear-sheet.md) steps 1, 3, 4 (seal/quarantine).
- [`phase1-skill-redundancy-matrices.md`](../../05-tools-templates/skill-redundancy-matrices.md) — AIR critical function ≥2 deep (MVP).

---
<!-- /src -->

