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
| Readiness (latest audit, §12 2026-10-09) | **THIN** — evidence items 11 (STRONG 0 / PARTIAL 11 / SPECULATIVE 0; spec 0%); key rules: outcome 1, uncited 4 |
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

## Outline notes

**Analog strength:** PARTIAL (ISS ECLSS logistics; Antarctic resupply; WHO TESK kit lists).
**Source families:** WHO TESK; NASA ECLSS integration papers; Ready.gov/CDC as open-world baseline only.
**Diagrams planned:** BOM tree; criticality ranking legend; dual-unit example card.
**Research Appendix hooks:** Full expandable BOM worksheets; MTBF-linked spare models.
**Uncertainty:** Exact quantities await habitat-specific engineering (**PARTIAL**).

## Research jot notes

*Consolidated verbatim from the phase files (struck text removed → [history](../06-project-log/struck-text-history.md)). Each block keeps a source marker (old file + line) used by the readiness script.*

### From [`phase2-remainder-jot-notes.md`](../06-project-log/research-log/phase2-remainder-jot-notes.md)

<!-- src: phase2-remainder-jot-notes.md L258 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l258"></a>

#### Prep 5 — Materials & BOM libraries

**Purpose one-liner.** Metric-primary BOMs for critical systems without money figures.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L262 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l262"></a>

###### POINTER — do not rewrite Phase 1 BOM

**Authoritative starter libraries live in** [`phase1-bom-starters.md`](../05-tools-templates/bom-starters.md) (air / water / power / medical / seed-food; E90 / C12 tags; dissimilar redundancy; competence gates).
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L266 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l266"></a>

###### Bullet jot notes (around the pointer — chapter framing only)

- **5.1 BOM structure & revision control [T/S]** — version ID; Revision Board archive of BOM changes; link to Prep 23 stockpile layers and Prep 26 fission split fairness.
- **5.2 Starter libraries [T/S]** — **point to** Phase 1 sections 1–5; local annex completes quantities from measured headcount / volume / MTBF.
- **5.3 Dual listing [E/T]** — SI primary; imperial parentheses where useful.
- **5.4 Spare-parts criticality ranking [S]** — catastrophic-path first (air / lethal thermal / fire path / potable water within survival time); P0-19 dissimilar redundancy themes already in LS pack.
- Materials **only** — no costs/prices (locked).
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L274 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l274"></a>

###### MUST / SHOULD / MAY stubs

- **MUST** list materials only — no costs or prices.
- **MUST** dual-list SI primary with imperial where useful.
- **SHOULD** rank spares by catastrophic-path criticality.
- **MAY** extend libraries locally without breaking core IDs.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L281 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l281"></a>

###### Analog strength + source families

- **PARTIAL** — ISS ECLSS logistics; Antarctic resupply; WHO TESK kit lists.
- Stockpile floors **PARTIAL** (Uncertainty #3) — see population/stockpile jots.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L286 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l286"></a>

###### Diagram TODOs

- [ ] BOM tree (core ID → local annex)
- [ ] Criticality ranking legend
- [ ] Dual-unit example card
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L292 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l292"></a>

###### Research Appendix hooks

- III.2 full expandable BOM worksheets; MTBF-linked spare models.
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L296 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l296"></a>

###### Uncertainty / flags

- Exact quantities = habitat-specific engineering (**PARTIAL** / Uncertainty #3).
<!-- /src -->

<!-- src: phase2-remainder-jot-notes.md L300 | applies: Prep 5 | skip: 0 -->
<a id="src-phase2-remainder-jot-notes-l300"></a>

###### Phase 1 / Phase 2 cross-links

- **Primary:** [`phase1-bom-starters.md`](../05-tools-templates/bom-starters.md) (do not duplicate lists).
- Stockpile: [`phase2-population-training-labor-jot-notes.md`](../06-project-log/research-log/phase2-population-training-labor-jot-notes.md) Prep 23.
- LS redundancy: [`phase2-life-support-jot-notes.md`](../06-project-log/research-log/phase2-life-support-jot-notes.md) P0-19 themes.
- Fission split fairness: [`phase1-fission-charter-template.md`](../05-tools-templates/fission-charter-template.md) + contact pack Prep 26.

---
<!-- /src -->

### Build before sealing — life-support research (P0-31)

#### From [`life-support-power-2026-10-09.md`](../06-project-log/research-log/life-support-power-2026-10-09.md)

<!-- src: life-support-power-2026-10-09.md L427 | applies: Prep 6; Prep 5 | skip: 0 -->
<a id="src-lp-6-2"></a>

##### 6.2 Spares — materials list (no costs) [T]
| Item | Basis | Speculative until a named failure and a count exist (not a build quantity) |
|---|---|---|
| Complete spare inverter per inverter type | LP-05 | ≥1 per type; ≥2 if a single type serves the critical bus |
| Inverter control boards, power boards, cooling fans, contactors | LP-05 ("control software", "various PCBs") | 2 sets per type |
| Charge controllers (MPPT) | LP-05 | 1 per 4 in service, minimum 1 |
| PV modules | LP-06 | ≥5% of installed |
| One DC connector family + crimp dies | LP-08 | speculative until a named failure and a count exist |
| DC/AC fuses, breakers, isolators of each rating | LP-41 | ≥2 of each rating, ≥10% of installed |
| LED drivers (grow and room lights) | LP-03 | ≥20% of installed drivers |
| LED boards/fixtures | LP-03 (L70 50,000 h ≈ 5.7 yr continuous) | Stock for one full relamp by age over the mission |
| Battery cells/modules (LFP) | LP-13, LP-12 | One string's worth, stored part-charged and cool (NX-14/15) |
| Lead-acid or NiFe | LP-20 | Lead-acid replacement set every ~5 yr |
| Wind: blade set, bearings, yaw/brake parts, slip rings | LP-24, LP-29 | 1 set per turbine |
| Micro-hydro: bearings, belts, runner, capacitors (induction generator), controller | LP-31, LP-33 | 2 sets |
| Genset: filters, belts, injectors, starter, alternator brushes, coolant hoses | LP-39 | Maker schedule × mission length |
| Fuel: biocide, water-absorbing filters, sample jars | LP-39 | Per tank |
| Biogas: mixer, main valve, gas pipe, H₂S scrubber media | LP-34 | 2 sets |
| Gas sensors (H₂, CO, HF, H₂S, CH₄) + calibration gas | LP-10, LP-36, LP-53 | Spare head per sensor; calibration gas for the mission |
| Motor rewinding: magnet wire (several gauges), slot insulation, varnish, bearings | LP-30 | For the 3 most critical motor sizes |
| Cable: each size used, plus lugs and heat-shrink | LP-44 | ≥10% of installed length |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L453 | applies: Prep 6; Prep 5 | skip: 0 -->
<a id="src-lp-6-3"></a>

##### 6.3 Tools and test equipment (no costs) [T]/[S]
- **[E]:**
  - non-contact voltage indicator (backup only);
  - torch;
  - insulated screwdrivers.
- **[T]:**
  - CAT III/IV true-RMS multimeter (×3);
  - DC clamp meter (×2);
  - voltage tester with proving unit, for test-before-touch;
  - insulation-resistance tester;
  - thermal imaging camera;
  - battery analyser / impedance tester;
  - hydrometer (lead-acid);
  - torque wrenches;
  - crimp tools with matched dies;
  - lockout kit (locks, hasps, tags) per person.
- **[S]:**
  - isolated oscilloscope;
  - PV I-V curve tracer;
  - power-quality logger;
  - earth/isolation tester;
  - coil-winding jig;
  - growler / surge tester for motors;
  - bearing pullers;
  - soldering/rework station;
  - spare laptop with inverter/BMS software and cables (inverter faults often sit in "the control software", LP-05).
- Gas: portable 4-gas meter plus HF tubes or sensor.
- Arc-flash PPE and insulating gloves (with glove tester), sized per maintainer.
<!-- /src -->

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
