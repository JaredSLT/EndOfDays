# Prep 5 — Materials & BOM libraries

<a id="prep-5--materials--bom-libraries"></a>
<a id="purpose"></a>
<a id="sections"></a>
<a id="current-defaults-key-rules"></a>
<a id="outline-notes"></a>
<a id="research-jot-notes"></a>
<a id="from-phase2-remainder-jot-notesmd06-project-logresearch-logphase2-remainder-jot-notesmd"></a>
<a id="pointer--do-not-rewrite-phase-1-bom"></a>
<a id="bullet-jot-notes-around-the-pointer--chapter-framing-only"></a>
<a id="must--should--may-stubs"></a>
<a id="analog-strength--source-families"></a>
<a id="diagram-todos"></a>
<a id="research-appendix-hooks"></a>
<a id="uncertainty--flags"></a>
<a id="phase-1--phase-2-cross-links"></a>
<a id="build-before-sealing--life-support-research-p0-31"></a>
<a id="from-life-support-power-2026-10-09md06-project-logresearch-loglife-support-power-2026-10-09md"></a>
<a id="62-spares--materials-list-no-costs-t"></a>
<a id="63-tools-and-test-equipment-no-costs-ts"></a>
<a id="see-also--research-filed-elsewhere-that-also-applies-here"></a>
<a id="open-gaps-and-tiebreaks"></a>
<a id="sources-cited"></a>
<a id="related-chapters"></a>

- [Prep 5 — Materials & BOM libraries](prep-05-materials-and-bom-libraries.md#prep-5--materials--bom-libraries)
- [Prep 5 — Materials & BOM libraries (2)](prep-05-materials-and-bom-libraries.md#prep-5--materials--bom-libraries-2)

# Prep 5 — Materials & BOM libraries

| Field | Value |
|---|---|
| Volume | [Volume I — Prep (before cut-off only)](_index.md) |
| Chapter | Prep 5 |
| Readiness (`readiness.py`) | **THIN** — evidence items 11 (STRONG 0 / PARTIAL 11 / SPECULATIVE 0; spec 0%); key rules: outcome 1, uncited 4 |
| Matching chapter(s) | [Crisis 3](../02-crisis-volume/crisis-03-life-support-casualty-procedures.md) |

## Purpose

**Purpose.** Build metric-primary bills of materials for critical systems without money figures.

## Sections

- 5.1 BOM structure and revision control **[T/S]**
- 5.2 Air / water / power / medical / seed / seals / filters starter libraries **[T/S]**
  - + Power spares, tools and test-equipment lists; air / water / waste / food / medicine BUILD lists linked (life-support research) (P0-31)
- 5.3 Metric + imperial dual listing convention **[E/T]**
- 5.4 Spare-parts criticality ranking **[S]**
  - + Power spares criticality: inverter boards, controllers, fans, contactors, LED drivers first (P0-31)

## Current defaults (Key rules)

*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*

- MUST list materials only — no costs or prices.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MUST dual-list SI primary with imperial parentheses where useful.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- SHOULD rank spares by catastrophic-path criticality.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- MAY extend libraries locally without breaking core IDs.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- Lines without quantities are not a build quantity. Do not invent counts. Spare percentages are speculative until a named failure and a count exist. No brand name is a requirement: use one DC connector family.
  - ↳ *register:* none cited · *strength:* not labelled in outline
- **SHOULD** keep power spares first for the parts that fail most: inverter boards, controllers, fans, contactors and LED drivers (LP-05, LP-03 — PARTIAL) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-6-2)).
  - ↳ *register:* [P0-31](../04-decisions/register.md#p0-31) · *strength:* PARTIAL


<!-- src: phase2-remainder-jot-notes.md L258 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l258"></a>
<!-- /src -->
<!-- src: phase2-remainder-jot-notes.md L262 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l262"></a>
<!-- /src -->
<!-- src: phase2-remainder-jot-notes.md L266 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l266"></a>
<!-- /src -->
<!-- src: phase2-remainder-jot-notes.md L274 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l274"></a>
<!-- /src -->
<!-- src: phase2-remainder-jot-notes.md L281 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l281"></a>
<!-- /src -->
<!-- src: phase2-remainder-jot-notes.md L286 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l286"></a>
<!-- /src -->
<!-- src: phase2-remainder-jot-notes.md L292 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l292"></a>
<!-- /src -->
<!-- src: phase2-remainder-jot-notes.md L296 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l296"></a>
<!-- /src -->
<!-- src: phase2-remainder-jot-notes.md L300 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l300"></a>
<!-- /src -->
<!-- src: life-support-power-2026-10-09.md L427 | applies: Prep 6; Prep 5 | skip: 0 -->
<a id="src-lp-6-2"></a>
<!-- /src -->
<!-- src: life-support-power-2026-10-09.md L453 | applies: Prep 6; Prep 5 | skip: 0 -->
<a id="src-lp-6-3"></a>
<!-- /src -->
## Outline notes

**Analog strength:** PARTIAL (ISS ECLSS logistics; Antarctic resupply; WHO TESK kit lists).
**Source families:** WHO TESK; NASA ECLSS integration papers; Ready.gov/CDC as open-world baseline only.
**Diagrams planned:** BOM tree; criticality ranking legend; dual-unit example card.
**Research Appendix hooks:** Full expandable BOM worksheets; MTBF-linked spare models.
**Uncertainty:** Exact quantities await habitat-specific engineering (**PARTIAL**).

## Research logs

The copied research sections are not the procedure. The logs keep the evidence:

- [phase2-remainder-jot-notes.md](../06-project-log/research-log/phase2-remainder-jot-notes.md)
- [phase2-population-training-labor-jot-notes.md](../06-project-log/research-log/phase2-population-training-labor-jot-notes.md)
- [phase2-life-support-jot-notes.md](../06-project-log/research-log/phase2-life-support-jot-notes.md)
- [life-support-power-2026-10-09.md](../06-project-log/research-log/life-support-power-2026-10-09.md)

# Prep 5 — Materials & BOM libraries (2)
## See also — research filed elsewhere that also applies here

- [phase2-contact-quarantine-fission-jot-notes.md L752: Prep remainder candidates](../06-project-log/research-log/phase2-contact-quarantine-fission-jot-notes.md#src-phase2-contact-quarantine-fission-jot-notes-l752)
- [phase2-contact-quarantine-fission-jot-notes.md L785: Recommended next](../06-project-log/research-log/phase2-contact-quarantine-fission-jot-notes.md#src-phase2-contact-quarantine-fission-jot-notes-l785)
- [phase2-remainder-jot-notes.md L1: Phase 2 — Remainder Pack RESEARCH JOT NOTES (Queue #7)](../06-project-log/research-log/phase2-remainder-jot-notes.md#src-phase2-remainder-jot-notes-l1)
- [phase2-remainder-jot-notes.md L1129: Honest remaining research holes (uncertainty register — still open)](../06-project-log/research-log/phase2-remainder-jot-notes.md#src-phase2-remainder-jot-notes-l1129)
- [phase2-remainder-jot-notes.md L1152: Pack #7 completion checklist](../06-project-log/research-log/phase2-remainder-jot-notes.md#src-phase2-remainder-jot-notes-l1152)
- [life-support-water-air-waste-2026-10-09-water.md — Water BUILD list: materials, spares, test kits](../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-build) (P0-31)
- [life-support-water-air-waste-2026-10-09-air.md — Air BUILD list: stacks, sensors, sorbents, LiOH, candles](../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-build) (P0-31)
- [life-support-water-air-waste-2026-10-09-waste.md — Waste BUILD list](../06-project-log/research-log/life-support-water-air-waste-2026-10-09-waste.md#src-lsxw-build) (P0-31)
- [life-support-food-medicine-2026-10-09-food.md — Food BUILD list](../06-project-log/research-log/life-support-food-medicine-2026-10-09-food.md#src-lsfm-food-build) (P0-31)
- [life-support-food-medicine-2026-10-09-medicine.md — Medicine BUILD list](../06-project-log/research-log/life-support-food-medicine-2026-10-09-medicine.md#src-lsfm-med-build) (P0-31)

## Open gaps and tiebreaks

- **Mission tiebreaks in current defaults:** 0 (listed in [tiebreaks](../04-decisions/tiebreaks.md#prep-5))
- **Uncertainty:** Exact quantities await habitat-specific engineering (**PARTIAL**).
- Open research items and blocked sources: [open gaps](../04-decisions/open-gaps.md) (rows naming Prep 5 are listed there).

## Sources cited

*20 appendix IDs cited in this file (outline + jot notes), linked to their bibliography rows.*

- **LP:** [LP-03](../03-research-appendix/bibliography.md#lp-03) · [LP-05](../03-research-appendix/bibliography.md#lp-05) · [LP-06](../03-research-appendix/bibliography.md#lp-06) · [LP-08](../03-research-appendix/bibliography.md#lp-08) · [LP-10](../03-research-appendix/bibliography.md#lp-10) · [LP-12](../03-research-appendix/bibliography.md#lp-12) · [LP-13](../03-research-appendix/bibliography.md#lp-13) · [LP-20](../03-research-appendix/bibliography.md#lp-20) · [LP-24](../03-research-appendix/bibliography.md#lp-24) · [LP-29](../03-research-appendix/bibliography.md#lp-29) · [LP-30](../03-research-appendix/bibliography.md#lp-30) · [LP-31](../03-research-appendix/bibliography.md#lp-31) · [LP-33](../03-research-appendix/bibliography.md#lp-33) · [LP-34](../03-research-appendix/bibliography.md#lp-34) · [LP-36](../03-research-appendix/bibliography.md#lp-36) · [LP-39](../03-research-appendix/bibliography.md#lp-39) · [LP-41](../03-research-appendix/bibliography.md#lp-41) · [LP-44](../03-research-appendix/bibliography.md#lp-44) · [LP-53](../03-research-appendix/bibliography.md#lp-53)
- **NX:** [NX-14](../03-research-appendix/bibliography.md#nx-14)

## Related chapters

- **Matching chapter(s):** [Crisis 3](../02-crisis-volume/crisis-03-life-support-casualty-procedures.md)
- **Referenced in this chapter's outline text:** —
- **Tools / templates:** [bom-starters.md](../05-tools-templates/bom-starters.md)
- **Volume index:** [Prep volume](_index.md) · [Home](../Home.md)
